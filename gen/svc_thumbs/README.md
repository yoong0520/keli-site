# 서비스 상세 대표 그림 (2026. 12. 29.)
content/files/svc-thumb/<slug>.jpg (1280×880). 분야 색 바탕, 분야·운영 상태, 서비스 이름, 한 줄 설명, 핵심 기능 3가지, 체험판(mocks.py) 화면.
만드는 순서(/tmp/tb 사본에서, http.server 8765):
1. dump.py: 서비스 목록과 체험판 화면을 /tmp/svc.json, /tmp/mocks.json으로 뽑음
2. s1.py x + s1.js: pick.json의 단계 화면을 /tmp/th/<slug>.png로 찍음(HAI-Coder는 체험판이 없어 코드 풀이 화면을 따로 그림)
3. card.py + card.js: 대표 그림을 /tmp/th/out/에 만듦. 기능 문구는 한 줄(400px 안)에 들어가게 씀
