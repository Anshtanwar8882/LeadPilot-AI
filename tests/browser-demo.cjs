const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const files = ["sample", "icons", "app"].map(name => fs.readFileSync("web/"+name+".js","utf8"));
files.push(`
assert.equal(leads.length, 48);
for(role=0;role<4;role++){
 for(const i of rights[role]){
  go(i);
  assert.ok(app.innerHTML.length>400);
  if(role===3)assert.ok(!app.innerHTML.includes("@example.com"));
 }
}
role=0;
for(const lead of leads)openLead(lead.id);
const test={p:{evidence:{}},logs:[]};
qualify(test,examples[1]);assert.equal(test.score,40);
qualify(test,"INR 60000 in 10 days");assert.equal(test.score,85);
qualify(test,examples[4]);assert.equal(test.status,out);
qualify(test,examples[0]);assert.equal(test.status,out);
console.log("Browser demo checks passed");
`);
vm.runInNewContext(files.join("\n"), {
 document:{documentElement:{},querySelector:()=>({})},
 window:{scrollTo:()=>{}},matchMedia:()=>({matches:false}),structuredClone,assert,console
});
