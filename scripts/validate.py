#!/usr/bin/env python3
"""Check the vault before you commit. Run: python3 -I scripts/validate.py  (from the vault folder)"""
import json,re,sys,os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=json.load(open(os.path.join(root,"prompts.json")))
errs=[]
ids=set()
secret=re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_\w+|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|KAGGLE_KEY\s*[=:]\s*\S{8,})")
for p in d["prompts"]:
    i=p.get("id","?")
    if i in ids: errs.append(f"{i}: duplicate id")
    ids.add(i)
    for k in ("name","template","status","version","origin","verification"):
        if k not in p: errs.append(f"{i}: missing {k}")
    if p.get("status")=="archived" and not p.get("archive_reason"): errs.append(f"{i}: archived without archive_reason")
    o=p.get("origin",{})
    if o.get("type") not in ("user","external"): errs.append(f"{i}: origin.type must be user or external")
    if o.get("type")=="external":
        if not o.get("sources"): errs.append(f"{i}: external prompt needs a source")
        for s in o.get("sources",[]):
            if not str(s.get("url","")).startswith("https://"): errs.append(f"{i}: source needs an https url")
            if s.get("kind")=="repo" and not (s.get("repo") and s.get("path") and s.get("ref")): errs.append(f"{i}: repo source needs repo, path and ref")
    v=p.get("verification",{})
    if v.get("status") not in ("unverified","verified","outdated"): errs.append(f"{i}: bad verification.status")
    if v.get("status")=="verified" and not v.get("last_verified"): errs.append(f"{i}: verified needs last_verified date")
    if secret.search(json.dumps(p)): errs.append(f"{i}: looks like it contains a secret")
for f in ("projects.json","repos.json"):
    json.load(open(os.path.join(root,f)))
r=json.load(open(os.path.join(root,"reminders.json")))
seen=set()
for it in r["items"]:
    k=it.get("id","?")
    if k in seen: errs.append(f"{k}: duplicate reminder id")
    seen.add(k)
    for f in ("title","type","urgency","status"):
        if f not in it: errs.append(f"{k}: reminder missing {f}")
    if it.get("urgency") not in ("urgent","high","normal","low"): errs.append(f"{k}: bad urgency")
    if it.get("status") not in ("Backlog","To Do","In Progress","Blocked","Done","Archived"): errs.append(f"{k}: bad status")
    if it.get("status")=="Done" and not it.get("done_date"): errs.append(f"{k}: done needs done_date")
    if secret.search(json.dumps(it)): errs.append(f"{k}: looks like it contains a secret")
c=json.load(open(os.path.join(root,"codes.json")))
cids=set()
for x in c["codes"]:
    k=x.get("id","?")
    if not re.fullmatch(r"alpha\d+[a-z]?",k): errs.append(f"{k}: bad code format")
    if k in cids: errs.append(f"{k}: duplicate code")
    cids.add(k)
    if x.get("status") not in ("active","archived","deprecated"): errs.append(f"{k}: bad status")
    if x.get("status")=="archived" and not x.get("archive_reason"): errs.append(f"{k}: archived without archive_reason")
    if secret.search(json.dumps(x)): errs.append(f"{k}: looks like it contains a secret")
for f in ("sessions.json","chat_only_handoffs.json"):
    json.load(open(os.path.join(root,f)))
print("\n".join(errs) if errs else f"OK: {len(ids)} prompts, {len(seen)} reminders and {len(cids)} codes valid")
sys.exit(1 if errs else 0)
