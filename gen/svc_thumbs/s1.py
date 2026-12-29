import json,sys
m=json.load(open('/tmp/mocks.json'))
pick=json.load(open('/tmp/th/pick.json')) if len(sys.argv)>1 else {}
for k,steps in m.items():
    if k in ('hai-gpt','lxp'): continue
    i=pick.get(k)
    if i is None:
        i=max(range(1,len(steps)),key=lambda j:len(steps[j].get('ui') or ''))
    v=steps[i]['ui']
    open(f'/tmp/tb/_mk_{k}.html','w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><link rel="stylesheet" href="assets/fonts/pretendard/pretendardvariable-dynamic-subset.css"><link rel="stylesheet" href="assets/site.css">
<style>body{{margin:0;background:#fff}} #cap{{width:880px;height:600px;display:flex}} #cap .walk-ui{{display:flex;flex:1}} #cap .mk{{min-height:600px!important;height:600px;box-shadow:none;border-radius:0}} #cap .mk-main{{max-height:600px}}</style></head>
<body><div id="cap" class="walk-shot ui" style="padding:0"><div class="walk-ui">{v}</div></div></body></html>''')
    print(k,i,len(steps))
