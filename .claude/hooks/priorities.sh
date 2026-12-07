#!/bin/bash
# Show John's open priorities (screen-safe labels only) at session start.
F=/home/user/Jworcode/cuan/priorities.md
[ -f "$F" ] || exit 0
python3 - "$F" <<'PY'
import sys,re,json
open_items=[];done=0
for line in open(sys.argv[1],encoding='utf-8'):
    m=re.match(r'\s*(\d+)\.\s*\[( |x)\]\s*(.*?)\s*\|',line)
    if not m: continue
    if m.group(2)=='x': done+=1; continue
    open_items.append((m.group(1),m.group(3)))
if not open_items: sys.exit(0)
top=open_items[:8]
msg="CUAN PRIORITIES, open: %d (done: %d)\n"%(len(open_items),done)+"\n".join("  %s. %s"%(n,l) for n,l in top)
if len(open_items)>len(top): msg+="\n  ... and %d more (say 'priorities' in private mode)"%(len(open_items)-len(top))
print(json.dumps({"systemMessage":msg,"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":msg+"\nFull detail: cuan/priorities.md (private mode only). Tick items when John says done or Gmail shows done."}}))
PY
