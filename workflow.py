import json,re,time,uuid
from datetime import timedelta
from pathlib import Path
from crm import db,now,rows,get,match,Event,datetime,timezone
from agent import settings,screen,extract

Q="Qualifying"
H="Handed Over"
O="Opted-out"
P="Consultation Pending"
B="Consultation Booked"
F="Follow-up Sent"
A="Awaiting Clarification"
states={"New":[Q],Q:["Scored"],"Scored":[P,F,A,"Parked"],P:[B,Q],B:[],A:[Q],F:[Q],"Parked":[Q],H:["Closed"],"Closed":[],O:[]}
def allowed(old):
 return sorted(set(states[old]+([H,O,"Closed"] if old not in (O,H,"Closed") else [O] if old!=O else [])))
def move(c,i,new,event):
 old=get(c,i)["status"]
 if new not in allowed(old):raise ValueError(f"Invalid transition {old} to {new}")
 c.execute("update leads set status=?,updated=? where id=?",(new,now(),i))
 audit(c,i,event,"status",old+" → "+new)

def mask(x):
 return re.sub(r"[\w.+-]+@[\w.-]+|(?:\+?\d[ ()-]*){9,}|@[\w.]+","[masked]",x)
def audit(c,i,event,stage,detail):
 c.execute("insert into history values(null,?,?,?,?,?)",(i,mask(event),now(),stage,mask(json.dumps(detail,ensure_ascii=False) if isinstance(detail,dict) else detail)))
def failure(c,i,e,stage,reason,target=None):
 c.execute("insert into errors values(null,?,?,?,?,?,?,0,?)",(i,e.event_id,stage,reason,2,now(),json.dumps([e.model_dump(),target],default=str)))

questions={"service":"What would you like us to build?","budget":"What approximate budget have you approved?","timeline":"When do you need it?","decision":"Will you approve the project?"}
def score(p,s,risk=None,failed=False):
 missing=[k for k in questions if p.get(k)==None or k=="budget" and not p.get("confirmed")]
 contact=any(p.get(k) for k in ("email","phone","username"))
 eligible=bool(p.get("requirement")) and p.get("intent")!="excluded"
 signals=dict(need=30 if eligible else 0,budget=25 if p.get("confirmed") and p.get("currency")=="INR" and p.get("budget",0)>=s.minimum else 0,timing=20 if p.get("urgent") else 0,authority=15 if p.get("decision") else 0,contact=10 if contact else 0)
 if not eligible:signals=dict.fromkeys(signals,0)
 total=sum(signals.values())
 label="Hot" if total>=s.hot else "Warm" if total>=s.warm else "Cold"
 confidence=.98 if p.get("intent")=="excluded" else round(.96-.09*len(missing),2) if eligible and contact else .35
 if failed:confidence=min(.4,confidence)
 action="opt_out" if risk=="opt-out" else "review" if risk or confidence<s.threshold or not contact else {"Hot":"consultation","Warm":"followup","Cold":"park"}[label]
 reason=", ".join(f"{k} +{v}" for k,v in signals.items() if v) or "No verified eligible requirement"
 return dict(score=total,label=label,signals=signals,confidence=confidence,missing=missing,action=action,reason=reason,risk=risk,rubric="1",policy=s.model_dump())

def deliver(body,simulate):
 if simulate:raise TimeoutError()
def send(c,i,e,kind,body,s,simulate=False,reply=True):
 key=e.event_id+"."+kind
 if c.execute("select 1 from actions where id=?",(key,)).fetchone():return False
 if get(c,i)["status"] in (H,O,"Closed",B):return False
 def count(k,hours):
  since=(datetime.now(timezone.utc)-timedelta(hours=hours)).isoformat()
  return c.execute("select count(*) from actions where lead=? and kind like ? and at>=?",(i,k,since)).fetchone()[0]
 if (not reply and count("%",s.hours)) or (kind=="followup" and count(kind,168)>=s.followups) or (kind=="clarify" and count(kind,99999)>=s.clarifications) or (kind=="consultation" and count(kind,99999)):
  audit(c,i,e.event_id,"blocked","Message limit")
  return False
 for n in range(2):
  try:deliver(body,simulate);break
  except (TimeoutError,ConnectionError) as ex:
   if n:failure(c,i,e,"delivery",type(ex).__name__);return False
   time.sleep(.1)
 c.execute("insert into actions values(?,?,?,?,?)",(key,i,kind,body,now()))
 audit(c,i,e.event_id,"simulated "+kind,body)
 return True

def process(c,e,s,target,simulate,retry=False):
 event=e.event_id
 prior=c.execute("select lead from events where id=?",(event,)).fetchone()
 if prior and not retry:return dict(get(c,prior[0]),replay=True)
 i=prior[0] if prior else match(c,e,target)
 d=get(c,i)
 p=d["profile"]
 def log(stage,x):audit(c,i,event,stage,x)
 log("input",dict(source=e.source,message=e.message,provider=s.provider,model=s.model,prompt=s.prompt))
 risk=screen(e.message)
 if d["status"]==O:return get(c,i)
 if d["status"] in (H,B,"Closed") and not risk:return get(c,i)
 if d["status"]=="Closed" and risk!="opt-out":return get(c,i)
 if d["status"]==H and risk!="opt-out":return get(c,i)
 provider="screened"
 if not risk:
  move(c,i,Q,event)
  data,provider=extract(e.message,s,log,lambda stage,x:failure(c,i,e,stage,x))
  for k,v in data.items():
   if k=="evidence":p[k]={**p.get(k,{}),**{a:b for a,b in v.items() if b}}
   elif k=="confirmed" and not data["budget"]:continue
   elif v!=None and v!="unknown":p[k]=v
  if data["timeline"] is None and p.get("timeline"):p["urgent"]=p.get("urgent")
  move(c,i,"Scored",event)
 p.update(e.model_dump(exclude_none=True,exclude={"event_id","message","timestamp","source"}))
 p["sources"]=sorted(set(p.get("sources",[])+[e.source]))
 r=score(p,s,risk,provider=="fallback" and s.provider!="fallback")
 r.update(provider=provider,model=s.model,prompt=s.prompt)
 c.execute("update leads set profile=?,result=?,updated=? where id=?",(json.dumps(p),json.dumps(r),now(),i))
 log("qualification",{"evidence":p.get("evidence"),"provider":provider})
 log("decision",r)
 a=r["action"]
 if a=="opt_out":
  move(c,i,O,event)
  c.execute("update reviews set resolution='Opted out' where lead=?",(i,))
 elif a=="review":
  move(c,i,H,event)
  c.execute("insert or replace into reviews values(?,?,null)",(i,risk or "Low confidence or missing contact"))
 elif a=="park":move(c,i,"Parked",event)
 else:
  if a=="consultation":body="What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review."
  else:
   body=f"Thanks for your {p['service']} enquiry. "
   asked=c.execute("select count(*) from actions where lead=? and kind='followup'",(i,)).fetchone()[0]
   body+=" ".join(questions[k] for k in r["missing"][:2]) if r["missing"] and asked<s.clarifications else "Would you like to discuss next steps?"
  ok=send(c,i,e,a,body,s,simulate)
  move(c,i,(P if a=="consultation" else A if "?" in body and r["missing"] and asked<s.clarifications else F) if ok else P if a=="consultation" and d["status"]==P else "Parked",event)
 return get(c,i)

def ingest(e,path=None,s=None,target=None,simulate=False):
 for n in range(2):
  try:
   c=db(path)
   try:
    with c:
     c.execute("begin immediate")
     return process(c,e,s or settings(),target,simulate)
   finally:c.close()
  except __import__("sqlite3").OperationalError:
   if n:
    with Path("failed.queue").open("a",encoding="utf8") as f:f.write(json.dumps([e.model_dump(mode="json"),target])+"\n")
    raise
   time.sleep(.15)

def retry_error(c,key,s=None):
 with c:
  c.execute("begin immediate")
  row=c.execute("select * from errors where id=? and resolved=0",(key,)).fetchone()
  if not row:return
  payload,target=json.loads(row["payload"])
  i=row["lead"]
  last=c.execute("select id from events where lead=? order by rowid desc",(i,)).fetchone()
  if i and last[0]!=row["event"]:raise ValueError("A newer event supersedes this failure")
  if i and get(c,i)["status"]==H and row["stage"]=="model":
   # Keep review locked; retry extraction for the operator only.
   def log(k,x):audit(c,i,row["event"],k,x)
   cfg=s or settings()
   log("retry",cfg.model_dump())
   _,provider=extract(payload["message"],cfg,log,lambda *a:None)
   if provider=="fallback":raise ValueError("Model still unavailable")
  else:process(c,Event(**payload),s or settings(),target,False,True)
  c.execute("update errors set resolved=1 where id=?",(key,))

def operate(c,i,owner,status,note="",booking=None):
 with c:
  c.execute("begin immediate")
  d=get(c,i)
  if status!=d["status"]:
   if status not in ("Closed",H,O,B):raise ValueError("Workflow-only state")
   if status==B:
    if not booking or booking[0] not in ("Teams","Google Meet") or not booking[1].strip():raise ValueError("Provide platform and proposed time")
    c.execute("insert into bookings values(?,?,?,?)",(i,*booking,now()))
   move(c,i,status,"operator")
   if status==H:c.execute("insert or replace into reviews values(?,'Manual escalation',null)",(i,))
   if d["status"]==H:c.execute("update reviews set resolution=? where lead=?",(note or status,i))
  c.execute("update leads set owner=?,updated=? where id=?",(owner,now(),i))
  audit(c,i,"operator","operator",owner+" "+note)

