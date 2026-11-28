#!/usr/bin/env python3
"""Rebuild public/data.json. Usage: python3 scripts/refresh.py
Inputs: src/tasks.json (user's open todos, curated), src/auto.json (automations),
        projects from the public, already-filtered worklog JSON."""
import json, urllib.request, datetime, re, sys, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URLS=["https://cones-worklog.pages.dev/data/worklog.json","https://work-journal.hijun67.workers.dev/data/worklog.json"]
BAD=re.compile(r"(token|password|비밀번호|토큰|api[_ -]?key|secret|sk-|ghp_|@gmail|@naver)",re.I)
def get():
    for u in URLS:
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20))
        except Exception as e: print("fail",u,e,file=sys.stderr)
    sys.exit("no worklog source reachable; keep old data.json")
w=get()
ps=[{k:p.get(k,'') for k in('id','name','emoji','status','progress','endDate','liveUrl')} for p in w['projects']]
tasks=json.load(open(f"{ROOT}/src/tasks.json"))["todo"]
auto=json.load(open(f"{ROOT}/src/auto.json"))["auto"]
out={"updated":datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M KST"),"todo":tasks,"auto":auto,"projects":ps}
s=json.dumps(out,ensure_ascii=False,indent=1)
if BAD.search(s): sys.exit("privacy filter hit; not writing: "+BAD.search(s).group(0))
if len(ps)<5: sys.exit("too few projects; not writing")
open(f"{ROOT}/public/data.json","w").write(s); print("ok",len(ps),"projects",len(tasks),"todos")
