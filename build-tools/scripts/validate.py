import json,re
S='/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
P=json.load(open(S+'/questions.json'))
bad=0
for p in P:
    for q in p['questions']:
        parts=[int(x) for x in re.findall(r'\[(\d{1,2})\]',q['text'])]
        if (parts and sum(parts)!=q['marks']) or not q['segs']:
            bad+=1; print(p['session'],p['level'],'P'+p['paper'],p['tz'],'Q',q['q'],q['marks'],parts)
print('bad',bad)
