import json,sys
# usage: extract.py transcript.jsonl out.md  -> compact trace: user msgs, tool calls, final texts (no metadata)
src,out=sys.argv[1:3]
L=[]
for line in open(src):
    try:e=json.loads(line)
    except: continue
    m=e.get('message') or {}
    c=m.get('content')
    t=e.get('type')
    if t=='user':
        if isinstance(c,str): L.append(f"[USER] {c[:3000]}")
        elif isinstance(c,list):
            for b in c:
                if b.get('type')=='text': L.append(f"[USER] {b['text'][:3000]}")
                elif b.get('type')=='tool_result':
                    x=b.get('content'); x=x if isinstance(x,str) else ' '.join(i.get('text','') for i in x if isinstance(i,dict))
                    L.append(f"  [TOOL_RESULT] {x[:300].replace(chr(10),' ')}")
    elif t=='assistant' and isinstance(c,list):
        for b in c:
            if b.get('type')=='text': L.append(f"[ASSISTANT] {b['text']}")
            elif b.get('type')=='tool_use':
                if b['name']=='SubagentHandback': L.append(f"  [FINAL_REPLY]\n{b['input'].get('message','')}\n  [/FINAL_REPLY]")
                else: L.append(f"  [TOOL_USE] {b['name']} {json.dumps(b['input'])[:2500]}")
open(out,'w').write('\n'.join(L)+'\n')
