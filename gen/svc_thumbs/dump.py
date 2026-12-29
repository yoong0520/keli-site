import sys,os,json,io,contextlib
sys.path.insert(0,'gen'); sys.argv=['gen2.py']
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import gen2 as g
out=[]
for s in g.SERVICES:
    c=g.SVC_CONTENTS.get(s['slug'],{})
    out.append(dict(slug=s['slug'],name=s['name'],area=s['area'],area_name=g.AREA_LABEL.get(s['area']),color=g.area_color(s['area']),tag=g.walk_tag(s['name']) or s.get('one',''),one=s.get('one',''),features=s.get('features') or [],contents=c.get('contents',[]),status=s.get('status'),icon=s.get('icon',''),img=s.get('img',''),mock=s['slug'] in g.MOCKS))
json.dump(out,open('/tmp/svc.json','w'),ensure_ascii=False,indent=1)
open('/tmp/mocks.json','w').write(json.dumps({k:v for k,v in g.MOCKS.items()},ensure_ascii=False))
print(len(out))
