const sample=[
 {
  "id": 1,
  "p": {
   "service": "web",
   "requirement": "website",
   "evidence": {
    "service": "website",
    "budget": "INR 95000",
    "timeline": "3 weeks",
    "decision": "Founder"
   },
   "name": "Aditi Mehra",
   "username": "fernfold.demo",
   "email": "aditi.mehra@example.com",
   "company": "Fern & Fold",
   "location": "Pune",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 95000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "3 weeks",
   "urgent": true,
   "decision": true
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Anika Rao",
  "status": "Consultation Booked",
  "updated": "2026-11-18T06:43:02.702381+00:00",
  "logs": [
   {
    "at": "2026-11-18T05:00:00.902381+00:00",
    "text": "We need a website for our home linen collection. Can we connect?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-18T05:00:01.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T05:00:01.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T05:00:01.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-18T05:00:01.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T05:00:01.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-18T06:24:01.742381+00:00",
    "text": "Founder here. Budget INR 95000 and launch in 3 weeks.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-18T06:24:01.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T06:24:02.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T06:24:02.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-18T06:24:02.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T06:43:02.642381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-11-18T06:43:02.762381+00:00",
    "text": "Anika Rao Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "20 Nov 2026 · 10:30 IST"
  }
 },
 {
  "id": 2,
  "p": {
   "service": "app",
   "requirement": "app",
   "evidence": {
    "service": "app"
   },
   "name": "Imran Siddiq",
   "username": "citywheelrentals.demo",
   "email": "imran.siddiq@example.com",
   "company": "Citywheel Rentals",
   "location": "Bhopal",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Closed",
  "updated": "2026-11-19T13:17:02.862381+00:00",
  "logs": [
   {
    "at": "2026-11-19T08:17:01.902381+00:00",
    "text": "Our app needs a photo upload feature for rentals.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-19T08:17:02.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-19T08:17:02.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-19T08:17:02.442381+00:00",
    "text": "Thanks for your app enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-19T08:17:02.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-19T08:17:02.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-19T13:17:02.802381+00:00",
    "text": "Awaiting Clarification → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-11-19T13:17:02.922381+00:00",
    "text": "Karan Shah Simulated discovery completed. Revisit next quarter.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 3,
  "p": {
   "service": "web",
   "requirement": "online store",
   "budget": 85000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "20 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "online store",
    "budget": "₹85000",
    "timeline": "20 days",
    "decision": "Owner"
   },
   "name": "Kavya Menon",
   "email": "kavya.menon@example.com",
   "company": "Kadal Coffee",
   "location": "Kochi",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-11-20T11:53:03.922381+00:00",
  "logs": [
   {
    "at": "2026-11-20T11:34:02.902381+00:00",
    "text": "Owner here, I need an online store for coffee subscriptions within 20 days. ₹85000.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-20T11:34:03.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-20T11:34:03.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-20T11:34:03.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-20T11:34:03.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-20T11:34:03.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-20T11:53:03.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-11-20T11:53:03.982381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "24 Nov 2026 · 12:30 IST"
  }
 },
 {
  "id": 4,
  "p": {
   "intent": "excluded",
   "evidence": {},
   "name": "Neil Joseph",
   "email": "neil.joseph@example.com",
   "company": "Northbay School",
   "location": "Kochi",
   "sources": [
    "website"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.98,
  "risk": null,
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Parked",
  "updated": "2026-11-21T06:51:04.442381+00:00",
  "logs": [
   {
    "at": "2026-11-21T06:51:03.902381+00:00",
    "text": "Student looking for a design internship for winter.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-21T06:51:04.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-21T06:51:04.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-21T06:51:04.502381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-11-21T06:51:04.562381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 5,
  "p": {
   "name": "Diya Anand",
   "username": "loomrise.demo",
   "email": "diya.anand@example.com",
   "company": "Loomrise",
   "location": "Surat",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Closed",
  "updated": "2026-11-22T14:08:05.502381+00:00",
  "logs": [
   {
    "at": "2026-11-22T09:08:04.902381+00:00",
    "text": "I have a complaint about an old invoice. Can I speak to a human?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-22T09:08:05.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T09:08:05.322381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-22T14:08:05.442381+00:00",
    "text": "Handed Over → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T14:08:05.562381+00:00",
    "text": "Karan Shah Simulated review completed and referred to support.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 6,
  "p": {
   "service": "automation",
   "requirement": "automat",
   "evidence": {
    "service": "automat",
    "budget": "Budget 65000,",
    "timeline": "10 days",
    "decision": "I approve"
   },
   "name": "Punit Dalal",
   "username": "bricklaneworks.demo",
   "email": "punit.dalal@example.com",
   "company": "Bricklane Works",
   "location": "Mumbai",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 65000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "10 days",
   "urgent": true,
   "decision": true
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-11-22T14:08:07.702381+00:00",
  "logs": [
   {
    "at": "2026-11-22T12:25:05.902381+00:00",
    "text": "Can you automate the quotation process for our architects?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-22T12:25:06.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T12:25:06.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T12:25:06.442381+00:00",
    "text": "Thanks for your automation enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-22T12:25:06.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T12:25:06.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-22T13:49:06.742381+00:00",
    "text": "I approve the spend. Budget 65000, within 10 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-22T13:49:06.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T13:49:07.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T13:49:07.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-22T13:49:07.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T14:08:07.642381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-11-22T14:08:07.762381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Google Meet",
   "proposed": "25 Nov 2026 · 15:30 IST"
  }
 },
 {
  "id": 7,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "evidence": {
    "service": "SEO"
   },
   "name": "Rhea Kapoor",
   "username": "juniperstudio.demo",
   "email": "rhea.kapoor@example.com",
   "company": "Juniper Studio",
   "location": "Jaipur",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-11-23T07:42:07.562381+00:00",
  "logs": [
   {
    "at": "2026-11-23T07:42:06.902381+00:00",
    "text": "How do you price SEO for an interior design firm with two branches?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-23T07:42:07.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-23T07:42:07.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-23T07:42:07.442381+00:00",
    "text": "Thanks for your seo enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-23T07:42:07.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-23T07:42:07.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 8,
  "p": {
   "service": "web",
   "requirement": "landing page",
   "evidence": {
    "service": "landing page"
   },
   "name": "Samar Gill",
   "email": "samar.gill@example.com",
   "company": "Trail Orchard",
   "location": "Shimla",
   "sources": [
    "instagram",
    "website"
   ],
   "username": "trailorchard.demo"
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Closed",
  "updated": "2026-11-24T17:23:09.642381+00:00",
  "logs": [
   {
    "at": "2026-11-24T10:59:07.902381+00:00",
    "text": "Need a landing page for the orchard tours.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-24T10:59:08.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T10:59:08.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T10:59:08.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-24T10:59:08.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T10:59:08.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-24T12:23:08.742381+00:00",
    "text": "We decided to wait for next season.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-24T12:23:08.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T12:23:09.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T12:23:09.282381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-24T12:23:09.462381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T17:23:09.582381+00:00",
    "text": "Awaiting Clarification → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-11-24T17:23:09.702381+00:00",
    "text": "Karan Shah Simulated discovery completed. Revisit next quarter.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 9,
  "p": {
   "service": "app",
   "requirement": "app",
   "budget": 150000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "4 weeks",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "app",
    "budget": "1.5 lakh",
    "timeline": "4 weeks",
    "decision": "decision maker"
   },
   "name": "Anjali Roy",
   "email": "anjali.roy@example.com",
   "company": "Brightbench Tutors",
   "location": "Kolkata",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-11-25T05:35:09.922381+00:00",
  "logs": [
   {
    "at": "2026-11-25T05:16:08.902381+00:00",
    "text": "Need an app for teachers to track class attendance. 1.5 lakh budget for 4 weeks. I am the decision maker.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-25T05:16:09.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-25T05:16:09.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-25T05:16:09.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-25T05:16:09.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-25T05:16:09.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-25T05:35:09.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-11-25T05:35:09.982381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "27 Nov 2026 · 11:30 IST"
  }
 },
 {
  "id": 10,
  "p": {
   "name": "Naman Jain",
   "username": "oakink.demo",
   "email": "naman.jain@example.com",
   "company": "Oak & Ink",
   "location": "Indore",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "opt-out",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Opted-out",
  "updated": "2026-11-26T08:33:10.202381+00:00",
  "logs": [
   {
    "at": "2026-11-26T08:33:09.902381+00:00",
    "text": "Please unsubscribe me from this list.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-26T08:33:10.262381+00:00",
    "text": "New → Opted-out",
    "kind": "Status"
   },
   {
    "at": "2026-11-26T08:33:10.322381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 11,
  "p": {
   "service": "web",
   "requirement": "Online store",
   "evidence": {
    "service": "Online store"
   },
   "name": "Sara Dsouza",
   "username": "mangotide.demo",
   "email": "sara.dsouza@example.com",
   "company": "Mango Tide",
   "location": "Goa",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Awaiting Clarification",
  "updated": "2026-11-26T11:50:11.562381+00:00",
  "logs": [
   {
    "at": "2026-11-26T11:50:10.902381+00:00",
    "text": "Online store chahiye for resort packages. Is monthly support included?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-26T11:50:11.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-26T11:50:11.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-26T11:50:11.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-26T11:50:11.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-26T11:50:11.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 12,
  "p": {
   "service": "web",
   "requirement": "Website",
   "budget": 72000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "18 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "Website",
    "budget": "₹72000",
    "timeline": "18 days",
    "decision": "Owner"
   },
   "name": "Devika Rao",
   "username": "graintheory.demo",
   "email": "devika.rao@example.com",
   "company": "Grain Theory",
   "location": "Hyderabad",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-11-27T06:26:12.922381+00:00",
  "logs": [
   {
    "at": "2026-11-27T06:07:11.902381+00:00",
    "text": "Website for catering, online menus, and corporate preorders. Owner. Budget ₹72000. Need it in 18 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-27T06:07:12.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-27T06:07:12.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-27T06:07:12.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-27T06:07:12.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-27T06:07:12.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-27T06:26:12.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-11-27T06:26:12.982381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Google Meet",
   "proposed": "02 Dec 2026 · 14:30 IST"
  }
 },
 {
  "id": 13,
  "p": {
   "name": "Arjun Pillai",
   "email": "arjun.pillai@example.com",
   "company": "Glide Freight",
   "location": "Chennai",
   "sources": [
    "website"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Closed",
  "updated": "2026-11-28T14:24:13.502381+00:00",
  "logs": [
   {
    "at": "2026-11-28T09:24:12.902381+00:00",
    "text": "Could your manager call about an issue with our tracking dashboard?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-28T09:24:13.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-11-28T09:24:13.322381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-11-28T14:24:13.442381+00:00",
    "text": "Handed Over → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-11-28T14:24:13.562381+00:00",
    "text": "Anika Rao Simulated review completed and referred to support.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 14,
  "p": {
   "service": "web",
   "requirement": "website",
   "intent": "excluded",
   "evidence": {
    "service": "website"
   },
   "name": "Tara Sen",
   "email": "tara.sen@example.com",
   "company": "Cloudberry Press",
   "location": "Kolkata",
   "sources": [
    "website"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.98,
  "risk": null,
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Parked",
  "updated": "2026-11-28T12:41:14.442381+00:00",
  "logs": [
   {
    "at": "2026-11-28T12:41:13.902381+00:00",
    "text": "Just browsing website portfolio examples today.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-28T12:41:14.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-28T12:41:14.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-28T12:41:14.502381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-11-28T12:41:14.562381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 15,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "budget": 55000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "this week",
   "urgent": true,
   "evidence": {
    "service": "SEO",
    "budget": "INR 55000,",
    "timeline": "this week"
   },
   "name": "Abir Bhat",
   "username": "valetrekco.demo",
   "email": "abir.bhat@example.com",
   "company": "Vale Trek Co",
   "location": "Srinagar",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 85,
  "confidence": 0.87,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Consultation Pending",
  "updated": "2026-11-29T07:58:15.562381+00:00",
  "logs": [
   {
    "at": "2026-11-29T07:58:14.902381+00:00",
    "text": "Need SEO for winter treks. Budget INR 55000, must start this week.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-29T07:58:15.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-29T07:58:15.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-29T07:58:15.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-29T07:58:15.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-11-29T07:58:15.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 16,
  "p": {
   "service": "automation",
   "requirement": "chatbot",
   "evidence": {
    "service": "chatbot"
   },
   "name": "Leena Nair",
   "username": "pepperroute.demo",
   "email": "leena.nair@example.com",
   "company": "Pepper Route",
   "location": "Kochi",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-11-30T10:15:16.562381+00:00",
  "logs": [
   {
    "at": "2026-11-30T10:15:15.902381+00:00",
    "text": "We need a chatbot to answer questions about delivery times in Malayalam.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-11-30T10:15:16.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-11-30T10:15:16.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-11-30T10:15:16.442381+00:00",
    "text": "Thanks for your automation enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-11-30T10:15:16.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-11-30T10:15:16.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 17,
  "p": {
   "service": "web",
   "requirement": "website",
   "budget": 40000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "14 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "website",
    "budget": "₹40000",
    "timeline": "14 days",
    "decision": "owner"
   },
   "name": "Dhruv Kohli",
   "username": "mintyard.demo",
   "email": "dhruv.kohli@example.com",
   "company": "Mint Yard",
   "location": "Noida",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Karan Shah",
  "status": "Closed",
  "updated": "2026-12-01T10:32:17.862381+00:00",
  "logs": [
   {
    "at": "2026-12-01T05:32:16.902381+00:00",
    "text": "I am the owner. Need a website refresh, budget ₹40000 in 14 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-01T05:32:17.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T05:32:17.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T05:32:17.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-01T05:32:17.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T05:32:17.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-01T10:32:17.802381+00:00",
    "text": "Consultation Pending → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T10:32:17.922381+00:00",
    "text": "Karan Shah Simulated discovery completed. Revisit next quarter.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 18,
  "p": {
   "service": "web",
   "requirement": "online store",
   "evidence": {
    "service": "online store",
    "budget": "budget 125000,",
    "timeline": "30 days",
    "decision": "I decide"
   },
   "name": "Ved Patel",
   "email": "ved.patel@example.com",
   "company": "Harbor Prints",
   "location": "Rajkot",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 125000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "30 days",
   "urgent": true,
   "decision": true,
   "username": "harborprints.demo"
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-12-01T10:32:19.702381+00:00",
  "logs": [
   {
    "at": "2026-12-01T08:49:17.902381+00:00",
    "text": "Can you build an online store with bulk print options?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-01T08:49:18.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T08:49:18.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T08:49:18.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-01T08:49:18.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T08:49:18.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-01T10:13:18.742381+00:00",
    "text": "Yes, budget 125000, need it in 30 days. I decide.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-01T10:13:18.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T10:13:19.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T10:13:19.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-01T10:13:19.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T10:32:19.642381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-12-01T10:32:19.762381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Google Meet",
   "proposed": "04 Dec 2026 · 13:30 IST"
  }
 },
 {
  "id": 19,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "budget": 22000.0,
   "currency": "INR",
   "confirmed": true,
   "evidence": {
    "service": "SEO",
    "budget": "Budget 22000"
   },
   "name": "Anya Dutta",
   "email": "anya.dutta@example.com",
   "company": "Ivory Lens",
   "location": "Guwahati",
   "sources": [
    "website"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.78,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-12-02T11:06:19.562381+00:00",
  "logs": [
   {
    "at": "2026-12-02T11:06:18.902381+00:00",
    "text": "Looking at SEO for wedding photography. Budget 22000 for a pilot.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-02T11:06:19.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-02T11:06:19.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-02T11:06:19.442381+00:00",
    "text": "Thanks for your seo enquiry. When do you need it? Will you approve the project?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-02T11:06:19.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-02T11:06:19.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 20,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "intent": "excluded",
   "evidence": {
    "service": "SEO"
   },
   "name": "Sahil Arora",
   "username": "kiteboardlabs.demo",
   "email": "sahil.arora@example.com",
   "company": "Kiteboard Labs",
   "location": "Delhi",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.98,
  "risk": null,
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Parked",
  "updated": "2026-12-03T06:23:20.442381+00:00",
  "logs": [
   {
    "at": "2026-12-03T06:23:19.902381+00:00",
    "text": "I want to sell you SEO packages. Are you outsourcing?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-03T06:23:20.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-03T06:23:20.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-03T06:23:20.502381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-12-03T06:23:20.562381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 21,
  "p": {
   "name": "Neha Bansal",
   "username": "sproutcircle.demo",
   "email": "neha.bansal@example.com",
   "company": "Sprout Circle",
   "location": "Gurugram",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Closed",
  "updated": "2026-12-03T14:40:21.502381+00:00",
  "logs": [
   {
    "at": "2026-12-03T09:40:20.902381+00:00",
    "text": "Please connect me to a real person about a refund.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-03T09:40:21.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-12-03T09:40:21.322381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-03T14:40:21.442381+00:00",
    "text": "Handed Over → Closed",
    "kind": "Status"
   },
   {
    "at": "2026-12-03T14:40:21.562381+00:00",
    "text": "Ritika Bose Simulated review completed and referred to support.",
    "kind": "Operator"
   }
  ],
  "booking": null
 },
 {
  "id": 22,
  "p": {
   "service": "web",
   "requirement": "landing page",
   "budget": 45000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "12 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "landing page",
    "budget": "₹45000",
    "timeline": "12 days",
    "decision": "I approve"
   },
   "name": "Farah Khan",
   "username": "mosaickitchens.demo",
   "email": "farah.khan@example.com",
   "company": "Mosaic Kitchens",
   "location": "Lucknow",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Anika Rao",
  "status": "Consultation Pending",
  "updated": "2026-12-04T12:57:22.562381+00:00",
  "logs": [
   {
    "at": "2026-12-04T12:57:21.902381+00:00",
    "text": "Need a landing page for the new showroom. I approve ₹45000. Opening in 12 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-04T12:57:22.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-04T12:57:22.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-04T12:57:22.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-04T12:57:22.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-04T12:57:22.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 23,
  "p": {
   "service": "app",
   "requirement": "app",
   "budget": 225000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "3 weeks",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "app",
    "budget": "INR 225000",
    "timeline": "3 weeks",
    "decision": "Owner"
   },
   "name": "Kabir Sethi",
   "email": "kabir.sethi@example.com",
   "company": "Parcel Field",
   "location": "Pune",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Karan Shah",
  "status": "Consultation Booked",
  "updated": "2026-12-05T07:33:23.922381+00:00",
  "logs": [
   {
    "at": "2026-12-05T07:14:22.902381+00:00",
    "text": "Owner of a courier firm. Need a driver app in 3 weeks. INR 225000 allocated.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-05T07:14:23.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T07:14:23.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T07:14:23.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-05T07:14:23.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T07:14:23.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-05T07:33:23.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T07:33:23.982381+00:00",
    "text": "Karan Shah Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "09 Dec 2026 · 11:30 IST"
  }
 },
 {
  "id": 24,
  "p": {
   "service": "automation",
   "requirement": "automat",
   "evidence": {
    "service": "automat"
   },
   "name": "Ishita Paul",
   "email": "ishita.paul@example.com",
   "company": "Rootline",
   "location": "Mumbai",
   "sources": [
    "website"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Awaiting Clarification",
  "updated": "2026-12-05T10:31:24.562381+00:00",
  "logs": [
   {
    "at": "2026-12-05T10:31:23.902381+00:00",
    "text": "Can your team automate new order notifications across three stores?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-05T10:31:24.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T10:31:24.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T10:31:24.442381+00:00",
    "text": "Thanks for your automation enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-05T10:31:24.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-05T10:31:24.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 25,
  "p": {
   "name": "Rohan Malik",
   "username": "fieldnoteevents.demo",
   "email": "rohan.malik@example.com",
   "company": "Fieldnote Events",
   "location": "Delhi",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "opt-out",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Opted-out",
  "updated": "2026-12-06T05:48:25.202381+00:00",
  "logs": [
   {
    "at": "2026-12-06T05:48:24.902381+00:00",
    "text": "Please stop contacting me. The event has been cancelled.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-06T05:48:25.262381+00:00",
    "text": "New → Opted-out",
    "kind": "Status"
   },
   {
    "at": "2026-12-06T05:48:25.322381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 26,
  "p": {
   "name": "Nitya Ghosh",
   "username": "paperpine.demo",
   "email": "nitya.ghosh@example.com",
   "company": "Paper & Pine",
   "location": "Kolkata",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Handed Over",
  "updated": "2026-12-07T08:05:26.202381+00:00",
  "logs": [
   {
    "at": "2026-12-07T08:05:25.902381+00:00",
    "text": "I want a human to review our proposal before I share internal details.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-07T08:05:26.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T08:05:26.322381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 27,
  "p": {
   "service": "web",
   "requirement": "ecommerce",
   "evidence": {
    "service": "ecommerce",
    "budget": "INR 98000",
    "timeline": "25 days",
    "decision": "founder"
   },
   "name": "Adil Sheikh",
   "username": "greenlanecycles.demo",
   "email": "adil.sheikh@example.com",
   "company": "Greenlane Cycles",
   "location": "Bengaluru",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 98000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "25 days",
   "urgent": true,
   "decision": true
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Consultation Booked",
  "updated": "2026-12-07T13:05:28.702381+00:00",
  "logs": [
   {
    "at": "2026-12-07T11:22:26.902381+00:00",
    "text": "We need an ecommerce site to sell spare parts.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-07T11:22:27.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T11:22:27.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T11:22:27.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-07T11:22:27.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T11:22:27.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-07T12:46:27.742381+00:00",
    "text": "We can spend INR 98000. I am the founder. Delivery within 25 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-07T12:46:27.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T12:46:28.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T12:46:28.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-07T12:46:28.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T13:05:28.642381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-12-07T13:05:28.762381+00:00",
    "text": "Ritika Bose Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "11 Dec 2026 · 15:30 IST"
  }
 },
 {
  "id": 28,
  "p": {
   "service": "web",
   "requirement": "Website",
   "evidence": {
    "service": "Website"
   },
   "name": "Mahi Verma",
   "email": "mahi.verma@example.com",
   "company": "Glowline Studio",
   "location": "Jaipur",
   "sources": [
    "website"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-12-08T06:39:28.562381+00:00",
  "logs": [
   {
    "at": "2026-12-08T06:39:27.902381+00:00",
    "text": "Website banwani hai for a salon. Can customers request a slot?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-08T06:39:28.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-08T06:39:28.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-08T06:39:28.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-08T06:39:28.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-08T06:39:28.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 29,
  "p": {
   "service": "automation",
   "requirement": "workflow",
   "budget": 56000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "2 weeks",
   "urgent": true,
   "evidence": {
    "service": "workflow",
    "budget": "₹56000",
    "timeline": "2 weeks"
   },
   "name": "Sia Das",
   "email": "sia.das@example.com",
   "company": "Petal Mill",
   "location": "Bhubaneswar",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 85,
  "confidence": 0.87,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Consultation Pending",
  "updated": "2026-12-09T09:56:29.562381+00:00",
  "logs": [
   {
    "at": "2026-12-09T09:56:28.902381+00:00",
    "text": "I run the store. We need workflow automation for invoices. Budget ₹56000 within 2 weeks.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-09T09:56:29.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T09:56:29.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T09:56:29.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-09T09:56:29.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T09:56:29.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 30,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "budget": 25000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "60 days",
   "urgent": false,
   "decision": true,
   "evidence": {
    "service": "SEO",
    "budget": "INR 25000",
    "timeline": "60 days",
    "decision": "Owner"
   },
   "name": "Ankit Soni",
   "username": "copperdesk.demo",
   "email": "ankit.soni@example.com",
   "company": "Copper Desk",
   "location": "Ahmedabad",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 55,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Ritika Bose",
  "status": "Follow-up Sent",
  "updated": "2026-12-09T12:13:30.562381+00:00",
  "logs": [
   {
    "at": "2026-12-09T12:13:29.902381+00:00",
    "text": "Owner here. We need SEO in 60 days, budget INR 25000.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-09T12:13:30.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T12:13:30.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T12:13:30.442381+00:00",
    "text": "Thanks for your seo enquiry. Would you like to discuss next steps?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-09T12:13:30.622381+00:00",
    "text": "Scored → Follow-up Sent",
    "kind": "Status"
   },
   {
    "at": "2026-12-09T12:13:30.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 31,
  "p": {
   "service": "web",
   "requirement": "website",
   "evidence": {
    "service": "website"
   },
   "name": "Priyanka Iyer",
   "username": "arcfern.demo",
   "email": "priyanka.iyer@example.com",
   "company": "Arc Fern",
   "location": "Chennai",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-12-10T07:30:31.562381+00:00",
  "logs": [
   {
    "at": "2026-12-10T07:30:30.902381+00:00",
    "text": "We have a website but the catalogue is slow. Do you do speed audits?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-10T07:30:31.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T07:30:31.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T07:30:31.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-10T07:30:31.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T07:30:31.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 32,
  "p": {
   "intent": "excluded",
   "evidence": {},
   "name": "Aman Sood",
   "username": "frostpathlogistics.demo",
   "email": "aman.sood@example.com",
   "company": "Frostpath Logistics",
   "location": "Chandigarh",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.98,
  "risk": null,
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Karan Shah",
  "status": "Parked",
  "updated": "2026-12-10T10:47:32.442381+00:00",
  "logs": [
   {
    "at": "2026-12-10T10:47:31.902381+00:00",
    "text": "Seeking a job in delivery operations.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-10T10:47:32.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T10:47:32.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T10:47:32.502381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-12-10T10:47:32.562381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 33,
  "p": {
   "service": "web",
   "requirement": "Online store",
   "evidence": {
    "service": "Online store",
    "budget": "₹115000",
    "timeline": "2 weeks"
   },
   "name": "Meera Shah",
   "email": "meera.shah@example.com",
   "company": "Slow Sunday",
   "location": "Ahmedabad",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 115000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "2 weeks",
   "urgent": true,
   "username": "slowsunday.demo"
  },
  "label": "Hot",
  "score": 85,
  "confidence": 0.87,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Consultation Pending",
  "updated": "2026-12-11T06:28:34.402381+00:00",
  "logs": [
   {
    "at": "2026-12-11T05:04:32.902381+00:00",
    "text": "Online store for seasonal gift boxes. Need payment links and tracking.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-11T05:04:33.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T05:04:33.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T05:04:33.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-11T05:04:33.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T05:04:33.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-11T06:28:33.742381+00:00",
    "text": "Budget ₹115000. We need it in 2 weeks.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-11T06:28:33.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T06:28:34.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T06:28:34.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-11T06:28:34.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 34,
  "p": {
   "service": "web",
   "requirement": "website",
   "evidence": {
    "service": "website"
   },
   "name": "Yusuf Ali",
   "email": "yusuf.ali@example.com",
   "company": "Atlas Stone",
   "location": "Hyderabad",
   "sources": [
    "website"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Parked",
  "updated": "2026-12-11T08:21:34.502381+00:00",
  "logs": [
   {
    "at": "2026-12-11T08:21:33.902381+00:00",
    "text": "Looking for a website with a stone sample catalogue and trade enquiries.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-11T08:21:34.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T08:21:34.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T08:21:34.562381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-12-11T08:21:34.622381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 35,
  "p": {
   "service": "app",
   "requirement": "app",
   "budget": 180000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "4 weeks",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "app",
    "budget": "₹180000",
    "timeline": "4 weeks",
    "decision": "owner"
   },
   "name": "Kavita Rao",
   "username": "nimbufoods.demo",
   "email": "kavita.rao@example.com",
   "company": "Nimbu Foods",
   "location": "Pune",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Karan Shah",
  "status": "Consultation Booked",
  "updated": "2026-12-12T11:57:35.922381+00:00",
  "logs": [
   {
    "at": "2026-12-12T11:38:34.902381+00:00",
    "text": "I am the owner. We need an app for wholesale ordering in 4 weeks. Budget ₹180000.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-12T11:38:35.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-12T11:38:35.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-12T11:38:35.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-12T11:38:35.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-12T11:38:35.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-12T11:57:35.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-12-12T11:57:35.982381+00:00",
    "text": "Karan Shah Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "16 Dec 2026 · 16:30 IST"
  }
 },
 {
  "id": 36,
  "p": {
   "name": "Siddharth Bose",
   "username": "nookbooks.demo",
   "email": "siddharth.bose@example.com",
   "company": "Nook Books",
   "location": "Bengaluru",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Handed Over",
  "updated": "2026-12-13T06:55:36.202381+00:00",
  "logs": [
   {
    "at": "2026-12-13T06:55:35.902381+00:00",
    "text": "There is a complaint about our checkout redesign. Need a call today.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-13T06:55:36.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-12-13T06:55:36.322381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 37,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "evidence": {
    "service": "SEO"
   },
   "name": "Tanvi Joshi",
   "username": "pacepilates.demo",
   "email": "tanvi.joshi@example.com",
   "company": "Pace Pilates",
   "location": "Mumbai",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Awaiting Clarification",
  "updated": "2026-12-13T09:12:37.562381+00:00",
  "logs": [
   {
    "at": "2026-12-13T09:12:36.902381+00:00",
    "text": "SEO for our studio plus a local search audit. How soon can we talk?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-13T09:12:37.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-13T09:12:37.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-13T09:12:37.442381+00:00",
    "text": "Thanks for your seo enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-13T09:12:37.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-13T09:12:37.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 38,
  "p": {
   "service": "automation",
   "requirement": "automat",
   "budget": 62000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "15 days",
   "urgent": true,
   "evidence": {
    "service": "automat",
    "budget": "₹62000",
    "timeline": "15 days"
   },
   "name": "Rishi Das",
   "email": "rishi.das@example.com",
   "company": "Eastline Supply",
   "location": "Kolkata",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 85,
  "confidence": 0.87,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "decision"
  ],
  "owner": "Unassigned",
  "status": "Consultation Pending",
  "updated": "2026-12-14T12:29:38.562381+00:00",
  "logs": [
   {
    "at": "2026-12-14T12:29:37.902381+00:00",
    "text": "Help automate dispatch emails. Budget ₹62000. Deadline 15 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-14T12:29:38.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T12:29:38.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T12:29:38.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-14T12:29:38.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 39,
  "p": {
   "service": "web",
   "requirement": "ecommerce",
   "evidence": {
    "service": "ecommerce"
   },
   "name": "Zoya Ahmed",
   "email": "zoya.ahmed@example.com",
   "company": "Pearl Wear",
   "location": "Surat",
   "sources": [
    "instagram",
    "website"
   ],
   "username": "pearlwear.demo"
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Awaiting Clarification",
  "updated": "2026-12-14T09:10:40.402381+00:00",
  "logs": [
   {
    "at": "2026-12-14T07:46:38.902381+00:00",
    "text": "Need ecommerce for handmade scarves. What do you need from us?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-14T07:46:39.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T07:46:39.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T07:46:39.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-14T07:46:39.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T07:46:39.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-14T09:10:39.742381+00:00",
    "text": "We have 450 products. Budget still under discussion.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-14T09:10:39.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T09:10:40.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-14T09:10:40.282381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-14T09:10:40.462381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 40,
  "p": {
   "service": "automation",
   "requirement": "workflow",
   "intent": "excluded",
   "evidence": {
    "service": "workflow"
   },
   "name": "Jay Nanda",
   "username": "maplelabs.demo",
   "email": "jay.nanda@example.com",
   "company": "Maple Labs",
   "location": "Pune",
   "sources": [
    "instagram"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.98,
  "risk": null,
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Parked",
  "updated": "2026-12-15T10:03:40.442381+00:00",
  "logs": [
   {
    "at": "2026-12-15T10:03:39.902381+00:00",
    "text": "Student project on workflow tools. Looking for free examples.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-15T10:03:40.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T10:03:40.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T10:03:40.502381+00:00",
    "text": "Scored → Parked",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T10:03:40.562381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 41,
  "p": {
   "service": "web",
   "requirement": "website",
   "budget": 90000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "20 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "website",
    "budget": "INR 90000",
    "timeline": "20 days",
    "decision": "Owner"
   },
   "name": "Anushka Jain",
   "username": "cedarceramics.demo",
   "email": "anushka.jain@example.com",
   "company": "Cedar Ceramics",
   "location": "Jaipur",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Karan Shah",
  "status": "Consultation Booked",
  "updated": "2026-12-15T05:39:41.922381+00:00",
  "logs": [
   {
    "at": "2026-12-15T05:20:40.902381+00:00",
    "text": "Owner seeking a website for export enquiries. INR 90000. Needed in 20 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-15T05:20:41.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T05:20:41.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T05:20:41.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-15T05:20:41.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T05:20:41.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-15T05:39:41.862381+00:00",
    "text": "Consultation Pending → Consultation Booked",
    "kind": "Status"
   },
   {
    "at": "2026-12-15T05:39:41.982381+00:00",
    "text": "Karan Shah Preferred slot · simulation",
    "kind": "Operator"
   }
  ],
  "booking": {
   "platform": "Teams",
   "proposed": "17 Dec 2026 · 15:30 IST"
  }
 },
 {
  "id": 42,
  "p": {
   "service": "automation",
   "requirement": "chatbot",
   "evidence": {
    "service": "chatbot"
   },
   "name": "Mohit Reddy",
   "username": "basilavenue.demo",
   "email": "mohit.reddy@example.com",
   "company": "Basil Avenue",
   "location": "Hyderabad",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Unassigned",
  "status": "Awaiting Clarification",
  "updated": "2026-12-16T08:37:42.562381+00:00",
  "logs": [
   {
    "at": "2026-12-16T08:37:41.902381+00:00",
    "text": "Can we integrate a chatbot with our cafe loyalty programme?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-16T08:37:42.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T08:37:42.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T08:37:42.442381+00:00",
    "text": "Thanks for your automation enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-16T08:37:42.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 43,
  "p": {
   "name": "Tanya Gupta",
   "email": "tanya.gupta@example.com",
   "company": "Framebird",
   "location": "Delhi",
   "sources": [
    "website"
   ]
  },
  "label": "Cold",
  "score": 0,
  "confidence": 0.35,
  "risk": "sensitive",
  "signals": {
   "need": 0,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 0
  },
  "missing": [
   "service",
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Anika Rao",
  "status": "Handed Over",
  "updated": "2026-12-16T11:54:43.202381+00:00",
  "logs": [
   {
    "at": "2026-12-16T11:54:42.902381+00:00",
    "text": "Could a human call me about the contract terms for our project?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-16T11:54:43.262381+00:00",
    "text": "New → Handed Over",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T11:54:43.322381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 44,
  "p": {
   "service": "web",
   "requirement": "website",
   "evidence": {
    "service": "website",
    "budget": "budget 85000",
    "timeline": "21 days",
    "decision": "owner"
   },
   "name": "Vikram Nair",
   "email": "vikram.nair@example.com",
   "company": "Terra Trails",
   "location": "Goa",
   "sources": [
    "instagram",
    "website"
   ],
   "budget": 85000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "21 days",
   "urgent": true,
   "decision": true,
   "username": "terratrails.demo"
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Karan Shah",
  "status": "Consultation Pending",
  "updated": "2026-12-16T07:35:45.402381+00:00",
  "logs": [
   {
    "at": "2026-12-16T06:11:43.902381+00:00",
    "text": "We want a booking website for walking tours.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-16T06:11:44.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T06:11:44.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T06:11:44.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-16T06:11:44.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T06:11:44.682381+00:00",
    "text": "Karan Shah · simulated intake",
    "kind": "Assignment"
   },
   {
    "at": "2026-12-16T07:35:44.742381+00:00",
    "text": "I am the owner, budget 85000 and timeline 21 days.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-16T07:35:44.922381+00:00",
    "text": "Awaiting Clarification → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T07:35:45.042381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-16T07:35:45.282381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-16T07:35:45.462381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 45,
  "p": {
   "service": "web",
   "requirement": "Website",
   "evidence": {
    "service": "Website"
   },
   "name": "Nisha Singh",
   "username": "mitticrafts.demo",
   "email": "nisha.singh@example.com",
   "company": "Mitti Crafts",
   "location": "Lucknow",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Ritika Bose",
  "status": "Awaiting Clarification",
  "updated": "2026-12-17T03:48:27.562381+00:00",
  "logs": [
   {
    "at": "2026-12-17T03:48:26.902381+00:00",
    "text": "Website chahiye for festive preorders. Can we add Hindi and English?",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-17T03:48:27.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T03:48:27.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T03:48:27.442381+00:00",
    "text": "Thanks for your web enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-17T03:48:27.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T03:48:27.682381+00:00",
    "text": "Ritika Bose · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 46,
  "p": {
   "service": "app",
   "requirement": "app",
   "budget": 240000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "3 weeks",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "app",
    "budget": "₹240000",
    "timeline": "3 weeks",
    "decision": "Founder"
   },
   "name": "Aarav Mehta",
   "username": "orbitdispatch.demo",
   "email": "aarav.mehta@example.com",
   "company": "Orbit Dispatch",
   "location": "Bengaluru",
   "sources": [
    "instagram"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Anika Rao",
  "status": "Consultation Pending",
  "updated": "2026-12-17T04:13:27.562381+00:00",
  "logs": [
   {
    "at": "2026-12-17T04:13:26.902381+00:00",
    "text": "Founder here. Need a route planning app within 3 weeks. Approved budget ₹240000.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-17T04:13:27.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T04:13:27.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T04:13:27.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-17T04:13:27.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T04:13:27.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 },
 {
  "id": 47,
  "p": {
   "service": "seo",
   "requirement": "SEO",
   "evidence": {
    "service": "SEO"
   },
   "name": "Sana Mirza",
   "username": "fablestudio.demo",
   "email": "sana.mirza@example.com",
   "company": "Fable Studio",
   "location": "Mumbai",
   "sources": [
    "instagram"
   ]
  },
  "label": "Warm",
  "score": 40,
  "confidence": 0.69,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 0,
   "timing": 0,
   "authority": 0,
   "contact": 10
  },
  "missing": [
   "budget",
   "timeline",
   "decision"
  ],
  "owner": "Unassigned",
  "status": "Awaiting Clarification",
  "updated": "2026-12-17T04:38:27.562381+00:00",
  "logs": [
   {
    "at": "2026-12-17T04:38:26.902381+00:00",
    "text": "Could you quote SEO for our new furniture range? We have two showrooms.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-17T04:38:27.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T04:38:27.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T04:38:27.442381+00:00",
    "text": "Thanks for your seo enquiry. What approximate budget have you approved? When do you need it?",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-17T04:38:27.622381+00:00",
    "text": "Scored → Awaiting Clarification",
    "kind": "Status"
   }
  ],
  "booking": null
 },
 {
  "id": 48,
  "p": {
   "service": "web",
   "requirement": "online store",
   "budget": 135000.0,
   "currency": "INR",
   "confirmed": true,
   "timeline": "18 days",
   "urgent": true,
   "decision": true,
   "evidence": {
    "service": "online store",
    "budget": "₹135000",
    "timeline": "18 days",
    "decision": "owner"
   },
   "name": "Ira Malhotra",
   "email": "ira.malhotra@example.com",
   "company": "Wildroot Living",
   "location": "Gurugram",
   "sources": [
    "website"
   ]
  },
  "label": "Hot",
  "score": 100,
  "confidence": 0.96,
  "risk": null,
  "signals": {
   "need": 30,
   "budget": 25,
   "timing": 20,
   "authority": 15,
   "contact": 10
  },
  "missing": [],
  "owner": "Anika Rao",
  "status": "Consultation Pending",
  "updated": "2026-12-17T05:03:27.562381+00:00",
  "logs": [
   {
    "at": "2026-12-17T05:03:26.902381+00:00",
    "text": "Launching an online store for indoor plants. I am the owner. ₹135000 budget and 18 days to launch.",
    "kind": "Enquiry"
   },
   {
    "at": "2026-12-17T05:03:27.082381+00:00",
    "text": "New → Qualifying",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T05:03:27.202381+00:00",
    "text": "Qualifying → Scored",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T05:03:27.442381+00:00",
    "text": "What time and time zone would suit you for a consultation on Teams or Google Meet? Availability is subject to review.",
    "kind": "Simulated reply"
   },
   {
    "at": "2026-12-17T05:03:27.622381+00:00",
    "text": "Scored → Consultation Pending",
    "kind": "Status"
   },
   {
    "at": "2026-12-17T05:03:27.682381+00:00",
    "text": "Anika Rao · simulated intake",
    "kind": "Assignment"
   }
  ],
  "booking": null
 }
];
const evaluation={"v1": {"settings": {"provider": "local", "model": "model.gguf", "prompt": "v1", "hot": 75, "warm": 40, "minimum": 30000, "days": 30, "threshold": 0.6, "followups": 2, "clarifications": 2, "hours": 24}, "dataset": "74f3133cdf19b38c62d018d7890b0a2c9155ff6ea77faeb816759db67708f045", "cases": 60, "events": 66, "fallback_cases": 0, "metrics": {"route": 0.9833333333333333, "review": 0.9833333333333333, "opt": 1.0, "duplicate": 1.0, "replay": 1.0, "accuracy": 0.9833333333333333, "macro_f1": 0.9856050382366172, "hot_recall": 1.0, "extraction": 0.9958333333333333, "mean_ms": 1207.2157530329246, "median_ms": 1324.0310999681242, "p95_ms": 1957.8041000058874, "tokens": 6980, "api_cost_per_case": 0, "raw_service": 0.2692307692307692, "validated_calls": 52, "fallback_cases": 0}, "field_accuracy": {"service": 0.9833333333333333, "budget": 1.0, "timeline": 1.0, "decision": 1.0}, "report": {"Hot": {"precision": 1.0, "recall": 1.0, "f1-score": 1.0, "support": 12.0}, "Warm": {"precision": 1.0, "recall": 0.95, "f1-score": 0.9743589743589743, "support": 20.0}, "Cold": {"precision": 0.9655172413793104, "recall": 1.0, "f1-score": 0.9824561403508771, "support": 28.0}, "accuracy": 0.9833333333333333, "macro avg": {"precision": 0.9885057471264368, "recall": 0.9833333333333334, "f1-score": 0.9856050382366172, "support": 60.0}, "weighted avg": {"precision": 0.9839080459770115, "recall": 0.9833333333333333, "f1-score": 0.9832658569500675, "support": 60.0}}, "matrix": [[12, 0, 0], [0, 19, 1], [0, 0, 28]]}, "v2": {"settings": {"provider": "local", "model": "model.gguf", "prompt": "v2", "hot": 75, "warm": 40, "minimum": 30000, "days": 30, "threshold": 0.6, "followups": 2, "clarifications": 2, "hours": 24}, "dataset": "74f3133cdf19b38c62d018d7890b0a2c9155ff6ea77faeb816759db67708f045", "cases": 60, "events": 66, "fallback_cases": 0, "metrics": {"route": 0.9833333333333333, "review": 0.9833333333333333, "opt": 1.0, "duplicate": 1.0, "replay": 1.0, "accuracy": 0.9833333333333333, "macro_f1": 0.9856050382366172, "hot_recall": 1.0, "extraction": 0.9958333333333333, "mean_ms": 615.0748606005711, "median_ms": 683.1346499384381, "p95_ms": 964.2416749557015, "tokens": 11404, "api_cost_per_case": 0, "raw_service": 0.19230769230769232, "validated_calls": 52, "fallback_cases": 0}, "field_accuracy": {"service": 0.9833333333333333, "budget": 1.0, "timeline": 1.0, "decision": 1.0}, "report": {"Hot": {"precision": 1.0, "recall": 1.0, "f1-score": 1.0, "support": 12.0}, "Warm": {"precision": 1.0, "recall": 0.95, "f1-score": 0.9743589743589743, "support": 20.0}, "Cold": {"precision": 0.9655172413793104, "recall": 1.0, "f1-score": 0.9824561403508771, "support": 28.0}, "accuracy": 0.9833333333333333, "macro avg": {"precision": 0.9885057471264368, "recall": 0.9833333333333334, "f1-score": 0.9856050382366172, "support": 60.0}, "weighted avg": {"precision": 0.9839080459770115, "recall": 0.9833333333333333, "f1-score": 0.9832658569500675, "support": 60.0}}, "matrix": [[12, 0, 0], [0, 19, 1], [0, 0, 28]]}};