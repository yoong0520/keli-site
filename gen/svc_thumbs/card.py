import json,html
S=json.load(open('/tmp/svc.json'))
OV={'hai-sync':['출처가 붙는 AI 요약 노트','회차별 퀴즈와 학습 게임','강의 근거로 답하는 AI 튜터'],
'hai-tutor':['교재 근거 24시간 AI 튜터','주차별 예습·복습 문제','문제은행·시험지·AI 채점'],
'hai-bdpi':['학번으로 로그인해 바로 응시','한국형 다차원 성격검사','검사 결과 보고서 조회'],
'hai-llm':['AI 모델 약 90종 골라 쓰기','올린 문서 근거·출처 답변','HWP 공문·발표 자료 작성'],
'hai-epilearn':['팟캐스트·강의록·퀴즈 생성','실제 수치 역학 시뮬레이션','TBL 임상 사례·토론'],
'hai-tag':['태그 한 줄로 이용 로그 수집','이용 규모와 이탈 지점 분석','코호트별 재방문 분석'],
'hai-mate':['강의자료 기반 예습·복습','퀴즈 배포와 결과 확인','학생용 AI 챗봇'],
'hai-forum':['투표·퀴즈·분반토론 화상강의','서술형·코드 자동 채점','조기 경보와 학습 분석'],
'hai-fist':['교재 기반 강의계획·요약','판례 기반 모의범죄 시나리오','퀴즈와 학습 분석'],'hai-lens':['오프라인 강의 자산화','음성·자료·영상·반응 분석','AI 리포트와 코칭']}
TAG={'hai-llm':'대학을 위한 생성형 AI 챗봇','hai-tag':'KELI 서비스 이용 분석'}
ST={'live':'운영 중','soon':'오픈 예정'}
for s in S:
    f=(OV.get(s['slug']) or s['features'])[:3]
    tag=TAG.get(s['slug'],s['tag'])
    shot=s['slug'] if s['slug']!='hai-medlearn-x' else 'hai-medlearn-x'
    lis=''.join(f'<li><span class="ck"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>{html.escape(x)}</li>' for x in f)
    open(f'/tmp/tb/_cv_{s["slug"]}.html','w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><link rel="stylesheet" href="assets/fonts/pretendard/pretendardvariable-dynamic-subset.css"><style>
*{{box-sizing:border-box}} body{{margin:0}}
#c{{--ac:{s["color"]};width:1280px;height:880px;position:relative;overflow:hidden;font-family:"Pretendard Variable",Pretendard,sans-serif;color:#fff;word-break:keep-all;
background:radial-gradient(circle at 1px 1px,rgba(255,255,255,.13) 1.2px,transparent 1.8px) 0 0/22px 22px,linear-gradient(135deg,var(--ac),color-mix(in srgb,var(--ac) 58%,#0a1f66));padding:64px}}
.top{{display:flex;gap:10px;margin-bottom:26px}} .chip{{font-size:20px;font-weight:700;padding:7px 16px;border-radius:999px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.28)}}
.chip.st{{background:#fff;color:var(--ac);border-color:#fff}}
h1{{margin:0;font-size:84px;font-weight:800;letter-spacing:-.02em;line-height:1.05}} .tg{{margin-top:14px;font-size:34px;font-weight:600;opacity:.94}}
.low{{position:absolute;left:64px;right:64px;bottom:64px;display:flex;gap:40px;align-items:flex-end}}
ul{{list-style:none;margin:0;padding:0;width:400px;flex:none;display:flex;flex-direction:column;gap:22px}}
li{{display:flex;gap:14px;align-items:flex-start;font-size:25px;font-weight:600;line-height:1.35;white-space:nowrap}}
.ck{{flex:none;width:34px;height:34px;border-radius:50%;background:#fff;color:var(--ac);display:flex;align-items:center;justify-content:center;margin-top:1px}}
.win{{flex:1;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 24px 60px rgba(4,12,40,.35)}}
.bar{{height:36px;background:#eef1f6;display:flex;align-items:center;gap:8px;padding:0 16px}} .bar i{{width:12px;height:12px;border-radius:50%;background:#cbd2dd}}
.bar span{{margin-left:12px;font-size:15px;color:#64748b;font-weight:600}}
.win img{{display:block;width:100%;height:460px;object-fit:cover;object-position:top left}}
.ft{{position:absolute;right:64px;top:70px;font-size:18px;font-weight:700;opacity:.8;letter-spacing:.04em}}
</style></head><body><div id="c"><div class="ft">HAI ECOSYSTEMS</div>
<div class="top"><span class="chip">{html.escape(s["area_name"] or "")}</span><span class="chip st">{ST.get(s["status"],"")}</span></div>
<h1>{html.escape(s["name"])}</h1><div class="tg">{html.escape(tag)}</div>
<div class="low"><ul>{lis}</ul><div class="win"><div class="bar"><i></i><i></i><i></i><span>{html.escape(s["name"])}</span></div><img src="_shot_{shot}.png"></div></div>
</div></body></html>''')
print(len(S))
