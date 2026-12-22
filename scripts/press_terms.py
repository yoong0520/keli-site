"""보도자료·언론 기사 수집 공통 검색어와 관련성 판정 (2026-12-23 유은님 지시: 모든 출처에 같은 검색어 적용)

- 검색어: 「한림대 KELI」·「한림대 켈리」, 「KELI」·「켈리」, 「KELI Alliance」·「켈리 얼라이언스」, 「HAI Ecosystems」·「HAI 에코시스템」·「HAI 서비스」, 「한림대 HAI-」(HAI-서비스명)
- 검색은 본문까지 찾아 주므로, 제목·요약(또는 본문)에 아래 중 하나가 실제로 있는 글만 남긴다.
  KELI / AI·교육·대학 맥락의 켈리('로버트 켈리' 같은 사람 이름 제외) / HAI Ecosystems·HAI 에코시스템·HAI 서비스 / 한림과 함께 나오는 HAI-서비스명(HAI-MathTutor 등)
"""
import re

TERMS = ['한림대 KELI', '한림대 켈리', 'KELI', '켈리', 'KELI Alliance', '켈리 얼라이언스', 'HAI Ecosystems', 'HAI 에코시스템', 'HAI 서비스', '한림대 HAI-']

_PERSON = re.compile(r'(로버트|그레이스|진|짐|켈리\s*클락슨|R\.?)\s*켈리|켈리\s*(클락슨|브룩|오브라이언)', re.I)
_KELI = re.compile(r'(?<![A-Za-z])KELI(?![A-Za-z])', re.I)
_KELLY = re.compile(r'(?<![가-힣])켈리.{0,40}(한림|AI|교육|대학|플랫폼|얼라이언스|협의체|에듀테크)|(한림|AI|교육|대학|플랫폼|얼라이언스|협의체|에듀테크).{0,40}(?<![가-힣])켈리', re.S)
_HAI = re.compile(r'HAI\s*[- ]?\s*(Ecosystems?|에코\s*시스템|서비스)', re.I)
_HAI_SVC = re.compile(r'HAI-(Tutor|MathTutor|Math|Mate|Fist|FIST|Security|Coder|Sync|Forum|BDPI|Check|Lens|LENS|PBL|Research|Way|GPT|LRS|LLM|EpiLearn|MedLearn-?X|Docs|Tag|Korean|AI)\b', re.I)

_KELLY_STRONG = re.compile(r'(?<![가-힣])켈리\s*(얼라이언스|협의체|플랫폼)|[‘\'"]켈리[’\'"]')
MIN_DATE = '2025'   # KELI 관련 기사는 2025년부터(그 전 기사는 '켈리 경영대학원' 같은 다른 뜻이라 뺀다)

def in_period(date):
    return not date or str(date) >= MIN_DATE

def relevant(text, need_hallym_for_svc=True):
    t = _PERSON.sub(' ', text or '')
    if _KELI.search(t) or _HAI.search(t) or _KELLY_STRONG.search(t):
        return True
    if _KELLY.search(t) and '한림' in t:   # 그냥 '켈리'는 한림과 함께 나올 때만
        return True
    return bool(_HAI_SVC.search(t)) and ('한림' in t or not need_hallym_for_svc)
