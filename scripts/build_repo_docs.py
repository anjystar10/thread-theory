"""Renders the private ledger export into readable Markdown for the public repository, and scrubs account details."""
import json,re,os,glob
R='/home/claude/tt_repo/'; X=R+'audit/ledger_json/'
def scrub(s):
    s=re.sub(r" \(a\w+star\)","",s)
    s=s.replace(' (no Pro, no credits)','').replace('the monthly spend limit','a usage limit')
    return s
for f in glob.glob(X+'*.json'):
    t=scrub(open(f).read()); open(f,'w').write(t)
I=sorted(json.load(open(X+'issues.json')),key=lambda x:x.get('order',0)); A=sorted(json.load(open(X+'amendments.json')),key=lambda x:x.get('order',0))
L=sorted(json.load(open(X+'log.json')),key=lambda x:x['date']); M=sorted(json.load(open(X+'meta.json')),key=lambda x:x.get('order',0))
esc=lambda s:str(s).replace('|','\\|').replace('\n',' ')
o=['# Issue register','',f'{len(I)} issues found in Thread Theory and in the tools built to test it, logged between 4 November and 23 December 2026. Each was found by audit or by a test. "Fixed (proposed)" means a fix was written, not that it was shown to work.','','| ID | Severity | Status | Title |','|---|---|---|---|']
o+=[f"| [{i['id']}](#{i['id'].lower()}) | {i['severity']} | {i['status']} | {esc(i['title'])} |" for i in I]
for i in I:
    o+=['',f"## {i['id']}",f"**{i['title']}**",'',f"- Severity: {i['severity']} · Status: {i['status']} · Area: {i.get('area','')} · Opened: {i.get('opened','')} · Amendment: {i.get('amendment','—')}",'',f"**What:** {i.get('what','')}",'',f"**Why it matters:** {i.get('why','')}",'',f"**Root cause:** {i.get('root_cause','')}",'',f"**Fix:** {i.get('fix','')}"]
    if i.get('verification'): o+=['',f"**Verification:** {i['verification']}"]
    if i.get('finding_count',0)>1: o+=['',f"({i['finding_count']} underlying audit findings; see `ledger_json/issues.json`.)"]
open(R+'audit/ISSUES.md','w').write('\n'.join(o)+'\n')
o=['# Amendments','',f'{len(A)} amendments written to repair the theory or its scoring rules. They were drafted by Claude models, not by the author, so the amended theory is partly a reconstruction. None was validated against outcomes.','']
for a in A: o+=[f"## {a['id']} — {a['title']}",f"Status: {a['status']} · Date: {a.get('date','')} · Resolves: {', '.join(a.get('resolves',[])) or '—'}",'',a.get('text',''),'']
open(R+'audit/AMENDMENTS.md','w').write('\n'.join(o))
o=['# Work log','','Day-by-day record of the audit and testing work, written by the AI as it went. "I" is the Claude model doing the work; "the author" is the theory\'s author. Times are the author\'s local time.','']
for l in L: o+=[f"## {l['date']}",'']+[f"- {it}" for it in l['items']]+['']
open(R+'audit/LOG.md','w').write('\n'.join(o))
o=['# Rater-agreement tests','','Every rater in every test was a Claude model. Agreement therefore shows only that one model family read the rules the same way. It is not independent reliability and says nothing about whether the theory is true. Test #1 (29 October 2026) is recorded in Part VI of the Predictions Register.','']
for m in M:
    o+=[f"## {m['title']}",'',m.get('summary',''),'','| '+' | '.join(m['columns'])+' |','|'+'---|'*len(m['columns'])]+['| '+' | '.join(esc(c) for c in r)+' |' for r in m['rows']]+['',f"*Caveats:* {m.get('caveats','')}",'']
open(R+'tests/RESULTS.md','w').write('\n'.join(o))
import collections
print(collections.Counter(i['severity'] for i in I), len(A))
