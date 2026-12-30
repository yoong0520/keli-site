# -*- coding: utf-8 -*-
"""KELI 플랫폼 v2 사이트 생성기 — 리플렛 기준 · 메뉴 5 · 페이지 12 · 게시판 6 · Apple/Samsung 톤"""
import hashlib, os, html, json, re, shutil, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # 저장소 루트(gen/의 상위)
OUT = BASE
CONTENT = os.path.join(BASE, 'content')                                  # 관리자가 고치는 글 데이터
IMG_SRC = '/mnt/user-data/outputs/keli-portal-html/assets/img'           # 있을 때만 서비스 화면 이미지를 복사
REPO = 'yoong0520/keli-site'
SITE_URL = 'https://keli-aied.org/'

def _load_json(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception:
        return default
E = html.escape
SITE = 'KELI'
EMAIL = 'contact@keliedu.org'
INSTA = 'https://www.instagram.com/hallym_keli/'
YOUTUBE_KELI = 'https://www.youtube.com/@KELI_official-h8v'   # KELI 사무국 유튜브 채널
PHONE = '+82 033-248-3246, 3242, 3044'
STAFF = '전형준'

# ------------------------------------------------------------------ 데이터
AREAS_FIXED = [   # 포털 피드가 없을 때만 쓰는 예비 분류
    ('platform', '통합 플랫폼', 'Platforms'),
    ('career', '진로·연구', 'Career'),
    ('courseware', '전공 코스웨어', 'Courseware'),
    ('teaching', '학습·수업 지원', 'Teaching'),
    ('analytics', '분석·데이터', 'Analytics'),
    ('admin', '행정·평가', 'Admin'),
]
AREAS = AREAS_FIXED   # build_services() 뒤에 포털 분류로 바뀐다
AREA_LABEL = {a[0]: a[1] for a in AREAS}
DRIVE = 'https://drive.google.com/file/d/%s/view'
GUIDE = 'https://ai.hallym.ac.kr/media/uploads/guides/%s.pdf'
DEMO_ALL = 'demos.html'   # 옛 포털(keliedu.org/keli/partners/video) 폐쇄 대비 — 새 플랫폼 데모 영상 화면
MANUAL_SITE = 'https://haimanual.csedu4all.com'

# 사무국 보강 정보: 포털 피드(assets/services.live.json)의 서비스와 이름으로 맞춰 화면 그림·머리글·핵심 기능·활용 방식을 덧붙인다.
# 목록 자체(어떤 서비스가 있고, 분류·상태·한 줄 설명·주소·아이콘·영상·매뉴얼이 무엇인지)는 포털이 기준이며 배포 때마다 새로 받는다.
# (slug, name, area, one-liner(리플렛), headline, desc, features, usage, status, url, img, video, manual, stage)
CURATED = [
    dict(slug='keli', name='KELI', area='platform', one='고등교육 AI 공유 플랫폼',
         head='고등교육 AI를 함께 설계·검증·확산하는 공유 플랫폼.',
         desc='대학·기업·기관이 교육 과제와 기술을 연결하고 실제 교육환경에서 적용 가능성을 함께 검증하는 고등교육 특화 협력 플랫폼입니다.',
         features=['대학 수요와 교육 과제 발굴', '기술 파트너 및 솔루션 연결', '실제 수업 기반 PoC 실증'],
         usage='대학별 회원과 권한을 관리하고 자료·서비스·협업 정보를 한 곳에서 공유합니다.',
         status='live', url='https://keli-aied.org/', img='keli-logo.png', video=None, manual=None, stage=[]),
    dict(slug='hai-ai', name='HAI-AI', area='platform', one='AI 서비스 통합 포털',
         head='HAI 교육 서비스와 활용 정보를 연결하는 통합 포털.',
         desc='대학 구성원이 여러 AI 서비스를 한 번에 탐색하고 자신의 역할에 맞는 기능으로 빠르게 연결되도록 설계된 통합 접근 플랫폼입니다.',
         features=['통합 서비스 진입점 제공', '역할 기반 서비스 안내', '플랫폼 간 빠른 이동 지원'],
         usage='교수·학생·직원이 필요한 AI 서비스를 빠르게 선택하고 활용 환경으로 이동합니다.',
         status='live', url='https://ai.hallym.ac.kr/', img='hallym_portal_logo.png', video=None, manual=None, stage=[]),
    dict(slug='hai-way', name='HAI-Way', area='career', one='AI 진로 설계 플랫폼',
         head='진로·수강·채용 정보를 연결하는 커리어 인바디.',
         desc='진로 목표와 수강 이력을 바탕으로 맞춤형 커리큘럼과 직무를 추천하고, 포트폴리오 생성과 채용공고 추천·피드백을 지원합니다.',
         features=['커리큘럼·직무 추천', '포트폴리오 자동 생성', '채용공고 추천·피드백'],
         usage='학생은 수강 이력과 목표를 바탕으로 직무·교과를 추천받고 진로 포트폴리오를 만듭니다.',
         status='live', url='https://cib.k-university.ai', img='hai-way.jpg', video=DRIVE % '1ouC6XEhAb8Rha2LaxgFCv_WspJJdGM7o', manual=GUIDE % 'fcf51da27ef644c39444f158fc0b5119', stage=[]),
    dict(slug='hai-research', name='HAI-Research', area='career', one='AI 연구자 매칭',
         head='산학·교내 공동연구 파트너를 찾는 AI 연구자 매칭.',
         desc='연구자의 전문분야·성과·논문 주제를 분석하여 기업의 산학연구 수요와 교내 공동연구 주제에 적합한 연구자와 연구팀을 추천합니다.',
         features=['전문분야·성과 분석', '연구수요 기반 탐색', '연구팀 시너지 분석'],
         usage='기업의 연구 과제나 교내 공동연구 주제에 적합한 연구자와 팀 구성을 추천받습니다.',
         status='live', url='http://hairesearch.k-university.ai/', img='hai-research.jpg', video=DRIVE % '1L3boYfEaQWnsyFJb1-C8S56U1LYHU6gQ', manual=None, stage=[]),
    dict(slug='hai-mathtutor', name='HAI-MathTutor', area='courseware', one='AI 수학 튜터',
         head='풀이 과정과 오류를 진단하는 초개인화 AI 수학 튜터.',
         desc='수학 온톨로지 기반 문제은행과 교수자 문항 설계를 지원하고, 학습자의 손글씨 풀이 과정과 오류를 진단해 단계별 힌트를 제공하는 선형대수 특화 튜터입니다.',
         features=['수학 온톨로지 문제은행', '손글씨 풀이·오류 진단', '단계별 힌트 제공'],
         usage='학생은 풀이 과정에 맞춘 단계별 힌트를 받고 교수자는 문제은행과 학습 이력을 관리합니다.',
         status='live', url='https://math-ai.k-university.ai/hallym/auth/signin?from=aihub', img='hai-mathtutor.jpg', video=DRIVE % '17dGc2e8crL9khoAhDLZn0buaGU7FicXJ', manual=GUIDE % '901aae536b7a4abea39d7cdff831382d', stage=['practice']),
    dict(slug='hai-fist', name='HAI-FIST', area='courseware', one='과학수사 AI 코스웨어',
         head='융합과학수사 수업을 지원하는 사례·TBL 기반 AI 코스웨어.',
         desc='주교재를 분석해 강의계획·마인드맵·요약 콘텐츠를 생성하고, 판례 기반 모의범죄 시나리오와 퀴즈·학습분석을 제공하는 융합과학수사 전용 코스웨어입니다.',
         features=['교재 기반 강의계획·요약 생성', '판례 기반 모의범죄 시나리오', '퀴즈·학습분석'],
         usage='실제 판례 기반 모의범죄 시나리오로 팀 학습을 수행하고 학습성과를 확인합니다.',
         status='live', url='https://fist.k-university.ai', img='hai-fist.jpg', video=DRIVE % '1qbnn2do2fWm_QpIpJZk62R9jV0Op7m9m', manual=GUIDE % 'b4b55b5cdc494b1eb66eca4237f529fc', stage=['content', 'practice']),
    dict(slug='hai-korean', name='HAI-Korean', area='courseware', one='AI 한국어 코스웨어',
         head='TOPIK 문제·다국어 해설·발음 피드백을 제공하는 코스웨어.',
         desc='한국어 읽기, 쓰기, 표현, 교정 기능을 제공하여 언어 학습과 학문적 표현 역량을 강화하는 AI 기반 학습 서비스입니다.',
         features=['TOPIK 문제 생성', '숙달도별·다국어 해설', '발음·억양 피드백'],
         usage='글쓰기 과제와 한국어 학습 활동에서 표현 개선과 교정을 지원받습니다.',
         status=None, url=None, img=None, video=None, manual=None, stage=['practice']),
    dict(slug='hai-coder', name='HAI-Coder', area='courseware', one='AI 코딩 코스웨어',
         head='학습데이터로 문제·해설·경로를 설계하는 AI 코딩 코스웨어.',
         desc='기출·학습데이터를 기반으로 맞춤형 문제와 해설·학습경로를 제안하고, 오답 노트와 시계열 학습분석 대시보드를 제공하는 코딩 코스웨어입니다.',
         features=['맞춤형 문제·해설', 'AI 학습경로 설계', '취약개념 노트·학습패턴 분석'],
         usage='프로그래밍 수업에서 학생이 코드 오류를 스스로 수정하고 과제를 개선합니다.',
         status='soon', url=None, img='hai-coder.jpg', video=DRIVE % '1RidGGYe28QNLxuNL320GZ-8H5Vu03FNF', manual=GUIDE % '9f1110a24e714f1d8a74f4ed91c3316e', stage=['practice']),
    dict(slug='hai-security', name='HAI-Security', area='courseware', one='네트워크 보안 코스웨어',
         head='실무형 보안도구와 공격 시뮬레이션을 활용하는 코스웨어.',
         desc='학습자 수준별 보안 자료와 트러블슈팅 가이드를 제공하고, SIEM 기반 독립 실습환경과 실제 공격데이터 기반 시나리오를 제공하는 네트워크 보안 코스웨어입니다.',
         features=['수준별 보안 자료·가이드', 'SIEM 기반 독립 실습환경', '공격데이터 기반 시나리오'],
         usage='보안 관련 과목에서 개념 학습과 실습 과제를 연계해 수행합니다.',
         status='soon', url=None, img='hai-security.jpg', video=DRIVE % '1jnvuixsXhdpg6cMFU2a1ojJw9bLudsL9', manual=GUIDE % 'b8a835b53c734079a9a172af4b5bc863', stage=['practice']),
    dict(slug='hai-medlearn-x', name='HAI-MedLearn-X', area='courseware', one='AI 의학교육 플랫폼',
         head='교재 기반 의학교육 콘텐츠를 자동 생성하는 AI 코스웨어.',
         desc='교재 PDF를 OCR·다중 LLM으로 분석해 팟캐스트·퀴즈·임상 증례를 생성하고, 교과 특화 학습 시나리오와 출처 기반 RAG 질의응답을 제공합니다.',
         features=['PDF·다중 LLM 분석', '팟캐스트·퀴즈·증례 생성', '출처 기반 RAG 답변'],
         usage='교수자는 교재로 수업 전후 콘텐츠를 만들고 학생은 출처가 표시된 답변을 확인합니다.',
         status='live', url='https://mlx.k-university.ai/', img='hai-medlearnx.jpg', video=DRIVE % '1igf-qVcJnQdAsUjmMIaTYXvabjp-JcY8', manual='media/manual/hai-medlearn-x_manual_v1.1_20261110.pdf', stage=['content']),
    dict(slug='hai-forum', name='HAI-Forum', area='teaching', one='액티브러닝 플랫폼',
         head='화상수업·AI 채점·학습분석을 결합한 액티브러닝 플랫폼.',
         desc='설치 없는 화상 세미나와 투표·퀴즈·분반토론을 지원하고, 서술형·코드 자동 채점과 발언·학습데이터 분석을 통한 조기 경보를 제공하는 플랫폼입니다.',
         features=['화상강의·투표·퀴즈·분반토론', '서술형·코드 자동채점', '조기 경보·학습분석'],
         usage='화상수업에서 토론과 퀴즈를 운영하고 AI 채점 결과와 학습 위험 신호를 확인합니다.',
         status='live', url='https://haiforum.k-university.ai', img='hai-forum.jpg', video=DRIVE % '1___3MHdpXRZi0DBiP-o1pseNaK2Fx3W8', manual=GUIDE % '1bb328c83e834c39bbc809e1cc7ccd36', stage=['class']),
    dict(slug='hai-pbl', name='HAI-PBL', area='teaching', one='PBL 협업 플랫폼',
         head='화상 협업·활동분석·포트폴리오를 결합한 PBL 시스템.',
         desc='화상수업과 마인드맵·칸반보드를 통합하고, AI로 팀 기여도와 문제해결 과정을 분석해 대시보드와 누적형 직무역량 포트폴리오를 제공합니다.',
         features=['화상협업·마인드맵·칸반보드', '팀 활동 AI 분석', '역량 포트폴리오'],
         usage='팀의 화상 협업 기록과 산출물을 분석해 기여도와 역량을 포트폴리오로 축적합니다.',
         status='soon', url=None, img='hai-pbl.jpg', video=DRIVE % '1oEOAzXWvekrEPQBLw29gtbOD25hr_z_3', manual=GUIDE % '49e68ed9bb79409097f44e3d6adf62b0', stage=['class']),
    dict(slug='hai-ai-prof', name='HAI-AI Prof', area='teaching', one='AI 교수 아바타 강의',
         head='AI 교수 아바타가 강의하는 서비스.',
         desc='AI 교수 아바타가 강의를 진행하는 서비스입니다. 상세 설명과 핵심 기능은 사무국 확정 후 반영됩니다.',
         features=[], usage='', status=None, url=None, img=None, video=None, manual=None, stage=['design']),
    dict(slug='hai-mate', name='HAI-Mate', area='teaching', one='수업 운영 AI 튜터',
         head='예복습·퀴즈·학생용 챗봇을 지원하는 교과목 지원 시스템.',
         desc='교과목 운영을 돕는 지원 시스템으로, 예복습과 퀴즈, 학생용 챗봇 기능을 제공합니다.',
         features=['예습·복습 지원', '퀴즈', '학생용 챗봇'],
         usage='',
         status='live', url='https://haimate.k-university.ai/v2/login', img='hai-mate.jpg', video=DRIVE % '1MytFy-Hq212246VvimqILDVdgKpSWqrn', manual=GUIDE % 'dae85c489b4c4abc893dba8dbae29d64', stage=['design', 'class']),
    dict(slug='hai-sync', name='HAI-Sync', area='teaching', one='AI 학습 파트너',
         head='AI 마이크로러닝 기반 자기주도 학습 플랫폼.',
         desc='AI 마이크로러닝을 기반으로 학습자의 자기주도 학습을 지원하는 플랫폼입니다. 상세 기능은 사무국 확정 후 반영됩니다.',
         features=[], usage='',
         status='soon', url=None, img='hai-sync.jpg', video=DRIVE % '1cnyxtGTVgaDDmCLuLsZPeILUtoN24jki', manual=GUIDE % '1586248eb4c948e0aab306892a7cd09a', stage=['practice']),
    dict(slug='hai-lrs', name='HAI-LRS', area='analytics', one='학습데이터 분석 인프라',
         head='xAPI 기반 학습데이터 통합·분석 인프라.',
         desc='AI와 국제표준 xAPI를 활용해 학습데이터를 통합 수집·저장·분석하고, 맞춤형 이탈 예측·피드백과 타 대학 확장을 지원하는 클라우드 플랫폼입니다.',
         features=['xAPI 학습기록 수집', '데이터 통합·분석', '이탈 예측·맞춤 피드백'],
         usage='여러 시스템의 학습기록을 통합해 이탈 위험을 예측하고 맞춤형 피드백에 활용합니다.',
         status='live', url='http://hailrs.k-university.ai', img='hai-lrs.jpg', video=DRIVE % '17lOBCCpcQluv9_qoNAPbftaRun4qK21w', manual=GUIDE % '3ccfe2b0965547fab06e94fa7c1d0b45', stage=['analysis']),
    dict(slug='hai-lens', name='HAI-Lens', area='analytics', one='AI 강의 분석 시스템',
         head='오프라인 강의를 4채널로 분석하는 AI 통합 시스템.',
         desc='오프라인 강의를 온라인 콘텐츠로 자동 전환하고, 음성·자료·영상·청중 반응을 통합 분석해 집중도와 구체적인 강의 개선 코칭을 제공합니다.',
         features=['오프라인 강의 자산화', '음성·자료·영상·반응 4채널 분석', 'AI 리포트·코칭'],
         usage='강의의 4채널 데이터를 분석해 청중 집중도와 구체적인 개선 제안을 확인합니다.',
         status='soon', url=None, img='hai-lens.jpg', video=DRIVE % '1JYRG0-kqpO6M7Ak4w3JCKBp75b7tuS6I', manual=None, stage=['analysis']),
    dict(slug='hai-check', name='HAI-Check', area='admin', one='AI 적응형 평가 플랫폼',
         head='학생 수준에 맞춰 문항을 조절하는 AI 적응형 진단평가.',
         desc='문해력·영어·SW 기초학력 문항을 구축하고, CAT 방식으로 난이도를 실시간 조절해 학생 수준을 진단하며 결과 조회·관리를 지원합니다.',
         features=['기초학력 문항 구축', '실시간 적응형 CAT', '수준 판별 규준'],
         usage='학생은 수준에 맞는 문항으로 진단받고 대학은 결과를 조회해 지원 계획에 활용합니다.',
         status='live', url='https://haicheck.k-university.ai/admin', img='hai-check.jpg', video=DRIVE % '1QrLzq8VLc3utfuchE8tVpkL85fesOilw', manual=GUIDE % '1527c4a963894138bc8ebbe6c2746184', stage=['assess']),
    dict(slug='hai-docs', name='HAI-Docs', area='admin', one='AI 행정 플랫폼',
         head='근거 답변·HWP 생성·감사 추적을 지원하는 행정 플랫폼.',
         desc='대학 규정·지침 원문에 근거한 답변과 출처를 제공하고, 기존 HWP 서식의 문서 초안과 답변·생성 이력의 감사 추적을 지원하는 AI 행정 플랫폼입니다.',
         features=['규정 기반 RAG 답변·출처', 'HWP 문서 생성', '이력·근거 감사 추적'],
         usage='행정 문서를 빠르게 찾고 핵심 내용을 확인하며 업무에 필요한 근거를 정리합니다.',
         status='soon', url=None, img='hai-docs.jpg', video=DRIVE % '1rmvZILkIQrsGk0oQnxve5mvvy08coRLA', manual=GUIDE % '510f1ce09cf842338ea5b8081d8d2635', stage=['analysis']),
]
STAGES = [('design', '설계'), ('content', '콘텐츠 생성'), ('class', '수업·상호작용'), ('practice', '실습·학습'), ('assess', '평가'), ('analysis', '분석·개선')]
STATUS = {'live': ('운영 중', 'live'), 'soon': ('오픈 예정', 'soon')}
PORTAL_STATUS = {'live': 'live', 'coming_soon': 'soon', 'beta': 'live', 'pilot': 'live'}   # 포털 status → 사이트 status(모르는 값은 '오픈 예정')
PORTAL_AREA_EN = {'AI 학습 지원': 'Learning', 'AI 교수 지원': 'Teaching', 'AI 연구 지원': 'Research', 'AI 진로·취업': 'Career', 'AI 플랫폼': 'Platforms',
                  'AI 의료교육': 'Medical', 'AI 행정 지원': 'Admin', 'AI 운영 지원': 'Operations'}
ROLE_KO = {'student': '학생', 'faculty': '교수', 'staff': '직원', 'all': '전체 구성원'}
PINNED = []   # 2026. 12. 26. 유은님 지시로 KELI · HAI-AI(한림 AI 교육 포털) 카드 삭제. 예전: ['keli', 'hai-ai']   # 포털 목록에 없는 플랫폼 자체(KELI · 통합 포털)는 사무국 보강 정보로 맨 앞에 둔다

def _norm(name):
    n = re.sub(r'\(.*?\)', '', str(name or '')).lower()
    n = re.sub(r'[^a-z0-9가-힣]', '', n)
    return {'haimath': 'haimathtutor', 'haimedlearnx': 'haimedlearnx', 'haiaiprof': 'haiaiprof'}.get(n, n)

def _slug(name):
    base = re.sub(r'\(.*?\)', '', str(name or '')).strip().lower()
    base = re.sub(r'[^a-z0-9]+', '-', base).strip('-')
    return base or 'service'

def _area_key(cat):
    en = PORTAL_AREA_EN.get(cat)
    if en:
        return en.lower()
    return 'c' + hashlib.md5(str(cat).encode('utf-8')).hexdigest()[:6]

# 포털보다 새 판 매뉴얼을 사무국이 받은 경우(사이트에 올린 PDF가 우선)
MANUAL_LATEST = {'hai-medlearn-x': 'media/manual/hai-medlearn-x_manual_v1.1_20261110.pdf'}   # 2026. 11. 10. v1.1(교수용+학생용)

def _portal_to_service(p, cur):
    """포털 서비스 1건 + (있으면) 사무국 보강 정보 → 사이트 서비스 dict"""
    name = re.sub(r'\s*\(.*?\)\s*$', '', p['name']).strip() or p['name']
    note = (re.search(r'\((.*?)\)\s*$', p['name']) or [None, ''])[1] if '(' in p['name'] else ''
    status = PORTAL_STATUS.get(p.get('status') or '', 'soon')
    url = (p.get('url') or '').strip() or (cur or {}).get('url') or None
    summary = (p.get('summary') or '').strip()
    desc = (p.get('description') or '').strip() or summary
    d = dict(slug=(cur or {}).get('slug') or _slug(name), name=name, note=note, area=_area_key(p.get('category') or '기타'), area_name=p.get('category') or '기타',
             one=(cur or {}).get('one') or (summary if len(summary) <= 28 else summary[:27].rstrip(' ,·') + '…'),
             head=(cur or {}).get('head') or (summary if summary.endswith('.') else summary + '.' if summary else ''),
             desc=desc if len(desc) >= len((cur or {}).get('desc') or '') * 0.6 else (cur or {}).get('desc') or desc,
             features=list((cur or {}).get('features') or []), usage=(cur or {}).get('usage') or '',
             status=status, url=url, img=(cur or {}).get('img'), icon=p.get('icon') or '',
             video=p.get('video') or (cur or {}).get('video'), manual=p.get('manual') or (cur or {}).get('manual'),
             roles=[ROLE_KO.get(r, r) for r in (p.get('target_roles') or [])], stage=list((cur or {}).get('stage') or []),
             portal_id=p.get('id'), portal_status=p.get('status') or '', launch_date=p.get('launch_date') or '', curated=bool(cur))
    if d['slug'] in MANUAL_LATEST: d['manual'] = MANUAL_LATEST[d['slug']]
    return d

def build_services():
    """포털 피드가 있으면: 고정 플랫폼 카드(KELI · HAI-AI) + 포털 서비스(숨긴 것 제외). 없으면 사무국 보강 목록 그대로."""
    cur_by = {_norm(c['name']): c for c in CURATED}
    if not (SVC_LIVE and SVC_LIVE.get('items')):
        return [dict(c, note='', icon='', roles=[], portal_id=None, portal_status='', launch_date='', curated=True) for c in CURATED], [(a[0], a[1], a[2]) for a in AREAS_FIXED], False
    live = _not_hidden('services', SVC_LIVE['items'])
    out = [dict(c, note='', icon='', roles=[], portal_id=None, portal_status='', launch_date='', curated=True, area='platform') for c in CURATED if c['slug'] in PINNED]
    seen = set(c['slug'] for c in out)
    for p in live:
        d = _portal_to_service(p, cur_by.get(_norm(p['name'])))
        while d['slug'] in seen:
            d['slug'] += '-2'
        seen.add(d['slug']); out.append(d)
    cats = [c for c in (SVC_LIVE.get('categories') or []) if any(x['area'] == _area_key(c) for x in out)]
    if 'AI 플랫폼' in cats:   # 포털에 "AI 플랫폼" 분류가 있으면 KELI·HAI-AI 도 그 분류로 묶는다(탭 중복 방지)
        for x in out:
            if x['slug'] in PINNED: x['area'] = _area_key('AI 플랫폼'); x['area_name'] = 'AI 플랫폼'
        areas = [(_area_key(c), c, PORTAL_AREA_EN.get(c, c)) for c in cats]
    else:
        areas = [('platform', '통합 플랫폼', 'Platforms')] + [(_area_key(c), c, PORTAL_AREA_EN.get(c, c)) for c in cats]
    return out, areas, True

UNIV = ['건양대학교', '계명대학교', '대전과학기술대학교', '대전대학교', '동서대학교', '동의대학교', '배재대학교', '백석문화대학교', '부산대학교', '서울시립대학교', '서울신학대학교', '아주대학교', '안산대학교', '우송대학교', '원광대학교', '위덕대학교', '인하대학교', '제주대학교', '충남대학교', '포항공과대학교', '한림대학교', '한성대학교', '호서대학교']
CORP = ['HM컴퍼니', '가르침에듀', '나이테듀', '니어네트웍스', '더캣코리아', '데이디', '디큐', '디피니션', '마인드로직', '문제G', '미라크소프트', '소풍앤컴퍼니', '수퍼코딩', '슈퍼러닝', '씨즈소프트', '아이스크림 arts', '아이오테드', '언택트에듀', '엘렉시', '온율티', '유비온', '인텔리시스', '인튜브', '지키다', '청운정보', '캐모릭스', '클라썸', '택스캔바스', '프리윌린', '플랭', '하이브시스템']

CATS_DEFAULT = {
    'notices': [{'key': 'general', 'label': '일반'}, {'key': 'recruit', 'label': '모집'}, {'key': 'press', 'label': '보도'}, {'key': 'event', 'label': '행사 안내'}],
    'archive': [{'key': 'manual', 'label': '매뉴얼·소개자료', 'lead': 'HAI Ecosystems 활용 매뉴얼과 가이드라인, KELI 소개 자료를 모았습니다.'},
                {'key': 'trend', 'label': '기술 동향·연구', 'lead': '월간 에듀테크 솔루션 분석 보고서와 AI 튜터 분석 보고서 등, KELI 연구진이 펴내는 동향·연구 자료입니다.'},
                {'key': 'case', 'label': '실증 사례집', 'lead': '한림대학교 교수진이 실제 수업에 AI를 결합해 설계·운영한 기록입니다. 교과목별 계획서·주차별 세부 계획·결과보고서를 담았습니다.'}],
}
_cats_file = _load_json(os.path.join(CONTENT, 'categories.json'), {})
def _cats(board):
    lst = [c for c in (_cats_file.get(board) or []) if c.get('key') and c.get('label')]
    return lst or CATS_DEFAULT[board]
NOTICE_CATS = [(c['key'], c['label']) for c in _cats('notices')]
_NOTICE_KEY = {c['label']: c['key'] for c in _cats('notices')}
def _load_notices():
    items = _load_json(os.path.join(CONTENT, 'notices.json'), {}).get('items', [])
    items = [n for n in items if n.get('published', True) and n.get('title')]
    items.sort(key=dkey, reverse=True)   # 최신순(날짜 표기가 달라도 바르게)
    # 모든 게시물은 최신 날짜순(고정 글도 날짜 순서대로, 「고정」 표시만 붙인다)
    return items
def dkey(x):
    """게시물 날짜 → 정렬 키. '2026.11.12' · '2026-11-12' · '2026.10' · '2026' 같은 표기를 모두 (연, 월, 일)로 맞춘다."""
    v = (x.get('date') or x.get('start') or x.get('posted') or x.get('period') or '') if isinstance(x, dict) else x
    n = [int(t) for t in re.findall(r'\d+', str(v))[:3]]
    return tuple((n + [0, 0, 0])[:3]) if n and n[0] > 1900 else (0, 0, 0)
NOTICES = _load_notices()
SITE_DEFAULT = {
    'hero': {'eyebrow': '한림대학교 KELI · K-University AI EdTech and Learning Initiative', 'title': '대학이 함께 만드는<br>AI 기반 고등교육 혁신 생태계.',
             'lead': '한림대가 개발하고 수업에서 검증한 AI 교육 서비스를 <br class="d">국내외 대학·기관에 제공하고 함께 확산합니다.',
             'cta1_label': '서비스 둘러보기', 'cta1_href': 'services.html', 'cta2_label': '도입 문의', 'cta2_href': 'join.html#inquiry'},
    'banner': {'on': False, 'text': '', 'link': '', 'until': ''},
    'brand_video': {'on': False, 'eyebrow': 'KELI Alliance 출범 · 브랜딩 영상', 'title': 'AI로 연결되는 새로운 교육.', 'lead': '', 'hd': '', 'sd': '', 'poster': '', 'duration': '', 'notice': '', 'copyright': ''},
}
SITE_CFG = _load_json(os.path.join(CONTENT, 'site.json'), {})
BOT_DEFAULT = {
    'enabled': True,
    'greeting_ko': 'Hi, AI! 안녕하세요, KELI 사무국 마스코트 이음이예요. KELI 서비스, 참여 방법, 행사… 무엇이든 물어보세요.',
    'greeting_en': "Hi, AI! I'm Iru-mi, the KELI mascot. Ask me about KELI services, how to join, events, or anything else.",
    'quick_ko': ['KELI가 뭐예요?', '어떤 서비스가 있나요?', '도입은 어떻게 하나요?', '곧 열리는 행사가 있나요?', '사무국 연락처'],
    'quick_en': ['What is KELI?', 'What services are there?', 'How can we join?', 'Upcoming events?', 'Contact the secretariat'],
    'faq': [
        {'url': 'about.html', 'q_ko': 'KELI가 뭐예요?', 'q_en': 'What is KELI?', 'a_ko': 'KELI(K-University AI EdTech and Learning Initiative)는 한림대학교가 개발하고 수업에서 검증한 AI 교육 서비스 HAI Ecosystems를 국내외 대학·기관·기업에 제공하고, 함께 실증하고 확산하는 고등교육 AI 공유 플랫폼이에요. 주관은 한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터)이에요.', 'a_en': 'KELI (K-University AI EdTech and Learning Initiative) is a higher-education AI sharing platform. Hallym University provides HAI Ecosystems — AI education services it developed and validated in real classes — to universities, institutions and companies in Korea and abroad, and they test and scale them together. It is run by the KELI Secretariat at Hallym University.'},
        {'url': 'services.html', 'q_ko': 'HAI는 무슨 뜻인가요?', 'q_en': 'What does HAI stand for?', 'a_ko': 'HAI는 Higher-education AI, 곧 고등교육을 위한 AI라는 뜻이에요. 대학 수업과 연구·행정을 돕는 AI 교육 서비스 묶음을 HAI Ecosystems라고 불러요. 인사말처럼 \'Hi, AI\'로 읽기도 해요.', 'a_en': 'HAI stands for Higher-education AI — AI for higher education. HAI Ecosystems is the family of AI education services that support university teaching, research and administration. It is also read as a greeting: "Hi, AI".'},
        {'url': 'join.html', 'q_ko': '도입은 어떻게 하나요?', 'q_en': 'How can we adopt a service?', 'a_ko': '네 단계예요. ① 도입 문의 폼이나 이메일(contact@keliedu.org)로 기관명·관심 서비스·적용 교과목을 알려 주세요. ② 사무국이 무상으로 시연하고 적용 방법을 안내해요. ③ 실제 수업에 시범 도입해 효과를 확인해요. ④ 교과목·범위·기간을 정해 정식 도입하고, 이용 조건은 사무국과 협의해요.', 'a_en': 'Four steps. 1) Tell us your institution, the services you are interested in and the course via the inquiry form or contact@keliedu.org. 2) The secretariat gives a free demo and explains how to apply it. 3) Pilot it in a real class and see the effect. 4) Adopt it formally; terms are agreed with the secretariat.'},
        {'url': 'join.html', 'q_ko': '비용이 드나요?', 'q_en': 'Is there a cost?', 'a_ko': '시범 도입은 무상 또는 협의로 진행하고, 정식 도입은 유상이며 기관별로 사무국과 협의해요.', 'a_en': 'Pilots are free or by agreement; formal adoption is paid and negotiated per institution with the secretariat.'},
        {'url': 'join.html#inquiry', 'q_ko': '사무국 연락처', 'q_en': 'Contact the secretariat', 'a_ko': '한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터)은 전화 +82 033-248-3246, 3242, 3044, 이메일 contact@keliedu.org 예요. 주소는 (24252) 강원특별자치도 춘천시 한림대학길 1 한림대학교이고, 인스타그램은 @hallym_keli 예요.', 'a_en': 'KELI Secretariat (Center for AI Education Advancement, Hallym University): phone +82 033-248-3246, 3242, 3044, email contact@keliedu.org, address 1 Hallymdaehak-gil, Chuncheon, Gangwon State 24252, Republic of Korea. Instagram @hallym_keli.'},
    ],
}
BOT = dict(BOT_DEFAULT); BOT.update({k: v for k, v in _load_json(os.path.join(CONTENT, 'chatbot.json'), {}).items() if not k.startswith('_')})
def site_get(section, key):
    v = (SITE_CFG.get(section) or {}).get(key)
    return v if v not in (None, '') else SITE_DEFAULT[section].get(key, '')
def brand_video_html(compact=False):
    """홈·소개 화면의 브랜딩 영상 구역. site.json 의 brand_video 로 켜고 끈다. 영상 파일은 내려받기 단추 없이 재생만."""
    v = SITE_CFG.get('brand_video') or {}
    if not v.get('on') or not (v.get('hd') or v.get('sd')):
        return ''
    g = lambda k: v.get(k) if v.get(k) not in (None, '') else SITE_DEFAULT['brand_video'].get(k, '')
    hd, sd, poster = E(g('hd') or g('sd')), E(g('sd') or g('hd')), E(g('poster'))
    head = '' if compact else f'<div class="head"><span class="eyebrow">{E(g("eyebrow"))}</span><h2>{g("title")}</h2>{("<p class=" + chr(34) + "lead" + chr(34) + ">" + E(g("lead")) + "</p>") if g("lead") else ""}</div>'
    more = f' <a href="{E(g("notice"))}">자세히 보기 ›</a>' if g('notice') else ''
    dur = f'<span>{E(g("duration"))}</span>' if g('duration') else ''
    return f'''<section class="sec bv" id="brand-video"><div class="wrap">
{head}
<div class="bvid" id="bvid"><video id="bv-video" preload="auto" muted autoplay playsinline loop poster="{poster}" data-hd="{hd}" data-sd="{sd}" controlsList="nodownload noremoteplayback" disablepictureinpicture oncontextmenu="return false" title="{E(g("eyebrow"))}"></video>
<button type="button" class="play" aria-label="영상 재생"><span>▶</span><em>{E(g("title"))} <small style="opacity:.75">{dur}</small></em></button><button type="button" class="snd" aria-label="소리 켜고 처음부터 보기">🔇 소리 켜기</button><div class="wm">© Hallym University KELI</div></div>
<div class="cap"><span class="cr"><b>© 한림대학교 KELI 사무국</b> 무단 복제·배포·전송·편집 금지(저작권법 제136조 벌칙){more}</span><span>사용 허가 문의 +82 033-248-3246, 3242, 3044 · contact@keliedu.org</span></div>
</div></section>
<script>(function(){{var w=document.getElementById('bvid');if(!w)return;var v=w.querySelector('video'),b=w.querySelector('.play'),sb=w.querySelector('.snd');function src(){{return (window.innerWidth<820||(navigator.connection&&/2g|3g/.test(navigator.connection.effectiveType||'')))?v.getAttribute('data-sd'):v.getAttribute('data-hd');}}
function beacon(x){{try{{if(window.KELI_API&&navigator.sendBeacon)navigator.sendBeacon(window.KELI_API+'/api/hit',new Blob([JSON.stringify({{t:'click',p:location.pathname,x:x+':'+(v.currentSrc||'').split('/').pop()}})],{{type:'text/plain'}}));}}catch(e){{}}}}
function withSound(){{w.classList.remove('auto');w.classList.add('playing');v.loop=false;v.muted=false;v.controls=true;try{{v.currentTime=0;}}catch(e){{}}v.play().catch(function(){{}});beacon('video');}}
v.src=src();b.addEventListener('click',withSound);sb.addEventListener('click',withSound);
v.addEventListener('ended',function(){{w.classList.remove('playing');v.controls=false;}});
// 무음 자동 재생: 조금이라도 화면에 보이면 재생(벗어나면 멈춤). 데이터 절약 설정이면 자동 재생하지 않음
var calm=navigator.connection&&navigator.connection.saveData;
if(!calm){{v.muted=true;var go=function(){{if(w.classList.contains('playing'))return;v.play().then(function(){{w.classList.add('auto');}}).catch(function(){{w.classList.remove('auto');}});}};
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(w.classList.contains('playing'))return;if(e.isIntersecting)go();else v.pause();}});}},{{threshold:0.05}}).observe(w);}}else go();}}
}})();</script>
'''

def banner_html():
    b = SITE_CFG.get('banner') or {}
    if not b.get('on') or not (b.get('text') or '').strip():
        return ''
    import datetime as _dt
    until = (b.get('until') or '').strip()
    if until:
        try:
            _kst = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).date()   # 날짜는 언제나 한국 시간(KST)으로
            if _kst > _dt.date.fromisoformat(until.replace('.', '-')[:10]):
                return ''
        except Exception:
            pass
    inner = E(b['text'].strip())
    if (b.get('link') or '').strip():
        inner += f' <a href="{E(b["link"].strip())}">자세히 보기 ›</a>'
    return f'<div class="site-banner" role="status"><div class="wrap">{inner}</div></div>'
def _load_archive():
    items = _load_json(os.path.join(CONTENT, 'archive.json'), {}).get('items', [])
    return sorted([a for a in items if a.get('published', True) and a.get('title')], key=dkey, reverse=True)   # 최신순
ARCHIVE = _load_archive()
def _auto_covers():
    """표지가 없고 PDF 첨부가 있으면 첫 장을 표지로 만든다(pdftoppm, 있을 때만)"""
    import subprocess, shutil as _sh
    if not _sh.which('pdftoppm'):
        return
    os.makedirs(os.path.join(BASE, 'media', 'archive'), exist_ok=True)
    for a in ARCHIVE:
        if a.get('cover'):
            continue
        pdfs = [f for f in (a.get('files') or []) if str(f.get('url', '')).lower().endswith('.pdf') and os.path.exists(os.path.join(BASE, f['url']))]
        if not pdfs:
            continue
        out = os.path.join(BASE, 'media', 'archive', 'auto-' + a['id'])
        if not os.path.exists(out + '.jpg'):
            try:
                subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-r', '110', '-jpeg', '-singlefile', os.path.join(BASE, pdfs[0]['url']), out], check=True, capture_output=True, timeout=120)
            except Exception as e:
                print('auto cover failed', a['id'], e); continue
        a['cover'] = f'media/archive/auto-{a["id"]}.jpg'
# _auto_covers()  # 표지 그림 사용 안 함(사무국 결정)
HIDDEN = _load_json(os.path.join(CONTENT, 'hidden.json'), {})
def _not_hidden(kind, items):
    h = set(str(x) for x in HIDDEN.get(kind, []))
    return [it for it in items if str(it.get('id')) not in h]
ARCH_CATS = [(c['key'], c['label']) for c in _cats('archive')]
ARCH_CAT_LEAD = {c['key']: c.get('lead', '') for c in _cats('archive')}

# ------------------------------------------------------------------ CSS
CSS = r"""
/* 레이아웃: 1200px 컨테이너, 섹션 여백으로 구분, 흰 바탕·검정 글·KELI 블루 하나 */
:root {
  --bg: #ffffff; --bg2: #f5f5f7; --fg: #16181d; --muted: #4b5059; --line: #d2d2d7;
  --accent: #1E3F8F; --accent-fg: #ffffff; --pink: #ef8aa5; --ok: #1a6b30; --ok-bg: #e3f3e7; --soon: #7a5200; --soon-bg: #fff1cc;
  --s1: #1E3F8F; --s1-bg: #E8EDF8; --s2: #0e6b55; --s2-bg: #e1f4ee; --s3: #a14a00; --s3-bg: #fff0dc; --s4: #4b2fbf; --s4-bg: #ece8ff; --s5: #b02457; --s5-bg: #fde6ee; --s6: #3b6b10; --s6-bg: #ebf5df;
  --font: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", "Malgun Gothic", sans-serif;
}
/* 기기 다크 모드와 무관하게 항상 흰 바탕(사무국 결정 2026-11-03). 다크는 html[data-theme="dark"]를 직접 넣을 때만 */
:root { color-scheme: light; }
:root[data-theme="dark"] { --bg: #000000; --bg2: #1d1d1f; --fg: #f5f5f7; --muted: #a1a1a6; --line: #424245; --accent: #2997ff; --accent-fg: #ffffff; --ok: #7ad48f; --ok-bg: #0f2a16; --soon: #f5c35a; --soon-bg: #2e2306; --s1: #8fc0ff; --s1-bg: #10264a; --s2: #7fd9bf; --s2-bg: #0d2f27; --s3: #ffb36b; --s3-bg: #3a2208; --s4: #c2b3ff; --s4-bg: #221a4d; --s5: #ff9bbd; --s5-bg: #3d1424; --s6: #b8e08a; --s6-bg: #1e3010; color-scheme: dark; }
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
::selection { background: #d7fd73; color: #111625; } ::-moz-selection { background: #d7fd73; color: #111625; } img::selection { background: rgba(215, 253, 115, .45); }
body { margin: 0; background: var(--bg); color: var(--fg); font-family: var(--font); font-size: 17px; line-height: 1.75; -webkit-font-smoothing: auto; -moz-osx-font-smoothing: auto; text-rendering: optimizeLegibility; font-synthesis: none; word-break: keep-all; overflow-wrap: break-word; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg); }
img { max-width: 100%; height: auto; display: block; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
button, input, select, textarea { font: inherit; color: inherit; }
button { cursor: pointer; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; scroll-behavior: auto !important; } }
.wrap { max-width: 1200px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
.narrow { max-width: 760px; }
h1, h2, h3 { margin: 0; letter-spacing: -0.02em; line-height: 1.25; text-wrap: balance; word-break: keep-all; }
h2 { line-height: 1.3; }
p, li, dd, td, th, label, .lead, .card p, .li .t, .li .m, .svc .body p, .step p, .note, .hint { word-break: keep-all; overflow-wrap: anywhere; text-wrap: pretty; }
.lead { text-wrap: balance; }
a, .chip, .badge, .btn { word-break: keep-all; }
h1 { font-size: clamp(34px, 6vw, 60px); font-weight: 700; }
h2 { font-size: clamp(28px, 4vw, 40px); font-weight: 700; }
h3 { font-size: 20px; font-weight: 600; letter-spacing: -0.01em; line-height: 1.5; }
p { margin: 0; }
.muted { color: var(--muted); }
.small { font-size: 14px; }
.eyebrow { font-size: 15px; font-weight: 600; color: var(--muted); }
.lead { font-size: clamp(17px, 2vw, 21px); line-height: 1.65; color: var(--muted); }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 6px; height: 48px; padding: 0 24px; border-radius: 999px; background: var(--accent); color: var(--accent-fg); font-weight: 600; font-size: 16px; border: 0; white-space: nowrap; }
.btn:hover { text-decoration: none; filter: brightness(.92); }
a.btn, .util a.btn, .mnav a.btn, .ftr a.btn { color: var(--accent-fg); }
a.btn.ghost, .util a.btn.ghost { color: var(--fg); }
[hidden] { display: none !important; }
.btn.sm { height: 36px; padding: 0 16px; font-size: 14px; }
.btn.ghost { background: var(--bg2); color: var(--fg); }
.btn[disabled], .btn.disabled { opacity: .5; cursor: not-allowed; }
.more { font-weight: 500; }
.more::after { content: " ›"; }
.badge { display: inline-flex; align-items: center; height: 24px; padding: 0 10px; border-radius: 999px; font-size: 12px; font-weight: 600; background: var(--bg2); color: var(--muted); }
.badge.live { background: var(--ok-bg); color: var(--ok); }
.badge.soon { background: var(--soon-bg); color: var(--soon); }
.badge.later { margin-left: 6px; padding: 3px 10px; border-radius: 9px; font-size: 13px; font-weight: 800; vertical-align: middle; white-space: nowrap; } h2 .badge.later { font-size: 14px; vertical-align: 4px; }
.badge.pink { background: var(--pink); color: #1d1d1f; }
/* header */
.hdr { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 40; background: color-mix(in srgb, var(--bg) 88%, transparent); backdrop-filter: saturate(180%) blur(20px); -webkit-backdrop-filter: saturate(180%) blur(20px); border-bottom: 1px solid var(--line); }
.hdr .bar { display: flex; align-items: center; justify-content: space-between; gap: 16px; height: 56px; }
.brand { font-weight: 800; font-size: 20px; letter-spacing: .06em; color: var(--fg); }
.brand:hover { text-decoration: none; } .brand img { display: block; height: 28px; width: auto; }
.nav { display: flex; align-items: center; gap: 28px; } .nav.aligned { flex: 1; gap: 0; justify-content: flex-start; } .nav.aligned a { flex: none; }
.nav a { color: var(--fg); font-size: 16px; font-weight: 600; letter-spacing: -.01em; padding: 6px 0; transition: color .15s; }
.nav a.on { color: var(--accent); font-weight: 700; }
.util { display: flex; align-items: center; gap: 14px; }
.util a { color: var(--fg); font-size: 14px; font-weight: 600; }
.util .ico { display: inline-flex; width: 36px; height: 36px; align-items: center; justify-content: center; border-radius: 999px; }
.util .ico:hover { background: var(--bg2); }
.burger { display: none; width: 44px; height: 44px; border: 0; background: transparent; border-radius: 999px; }
.hdr .mnav { display: none; position: absolute; left: 0; right: 0; top: 100%; height: calc(100vh - 56px); height: calc(100dvh - 56px - env(safe-area-inset-top, 0px)); overflow-y: auto; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; background: var(--bg); border-top: 1px solid var(--line); }
.hdr .mnav[data-open="1"] { display: block; }
.burger .b-close { display: none; } .burger[aria-expanded="true"] .b-open { display: none; } .burger[aria-expanded="true"] .b-close { display: block; }
.mnav a { color: var(--fg); text-decoration: none; }
.mnav-in { max-width: 640px; margin: 0 auto; padding: 16px 20px calc(40px + env(safe-area-inset-bottom, 0px)); }
.mq { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 12px; }
.mq a { display: flex; flex-direction: column; gap: 4px; padding: 14px 14px 13px; border-radius: 14px; background: var(--bg2); font-size: 15px; font-weight: 700; line-height: 1.3; }
.mq a small { font-size: 12px; font-weight: 500; color: var(--muted); } .mq a.pri { background: var(--accent); color: var(--accent-fg); } .mq a.pri small { color: inherit; opacity: .85; }
.mnav .mgrp { border-bottom: 1px solid var(--line); }
.mnav .mgrp summary { list-style: none; display: flex; align-items: center; justify-content: space-between; min-height: 56px; padding: 0 4px; font-size: 18px; font-weight: 700; cursor: pointer; -webkit-tap-highlight-color: transparent; }
.mnav .mgrp summary::-webkit-details-marker { display: none; } .mnav .mgrp .chev { color: var(--muted); transition: transform .2s; } .mnav .mgrp[open] .chev { transform: rotate(180deg); color: var(--accent); } .mnav .mgrp[open] summary { color: var(--accent); }
.mnav .msub { display: flex; flex-direction: column; padding: 0 0 12px; }
.mnav .msub > a { display: flex; align-items: center; justify-content: space-between; min-height: 46px; padding: 0 12px; border-radius: 10px; font-size: 16px; }
.mnav .msub > a span { color: var(--muted); font-size: 18px; } .mnav .msub > a:active, .mnav .msub2 a:active { background: var(--bg2); }
.mnav .msub > a.mall { font-size: 14px; font-weight: 600; color: var(--accent); min-height: 40px; } .mnav .msub > a.mall span { color: inherit; }
.mnav .msub a.on { color: var(--accent); font-weight: 700; background: color-mix(in srgb, var(--accent) 8%, transparent); }
.mnav .msub2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 4px 4px 10px; }
.mnav .msub2 a { display: flex; align-items: center; min-height: 44px; padding: 8px 12px; border: 1px solid var(--line); border-radius: 10px; font-size: 14px; line-height: 1.3; }
.mnote { margin: -2px 2px 12px; font-size: 13px; color: var(--muted); }
.mfoot { display: flex; gap: 10px; margin-top: 20px; } .mfoot a { flex: 1; text-align: center; padding: 12px; border: 1px solid var(--line); border-radius: 999px; font-size: 15px; font-weight: 600; }
@media (min-width: 861px) { .hdr .mnav { display: none !important; } }
html.mnav-lock { overflow: hidden; } body.mnav-on .kchat-fab, body.mnav-on .kchat { display: none !important; }

@media (max-width: 860px) { .nav, .util .txt { display: none; } .burger { display: inline-flex; align-items: center; justify-content: center; } }
@media (max-width: 860px) { .util .txt.lang { display: inline-flex; align-items: center; height: 32px; padding: 0 11px; border: 1px solid var(--line, #d9dde5); border-radius: 999px; font-size: 13px; font-weight: 700; letter-spacing: .02em; } }
@media (max-width: 360px) { .util .txt.lang { padding: 0 8px; font-size: 12px; } .util .btn.sm { padding-left: 12px; padding-right: 12px; } }
/* sections */
.sec { padding-block: clamp(64px, 9vw, 120px); }
.sec.alt { background: var(--bg2); }
.sec.glass { background: var(--bg2); }
.sec.glass .tab { background: rgba(255,255,255,.7); border: 1px solid rgba(255,255,255,.9); } .sec.glass .tab[aria-pressed="true"] { background: var(--fg); color: var(--bg); border-color: var(--fg); }
.sec.glass .card { background: rgba(255,255,255,.7); border: 1px solid rgba(255,255,255,.9); }
.sec.dark { background: #1d1d1f; color: #f5f5f7; }
.sec.dark .muted, .sec.dark .lead { color: #a1a1a6; }
.sec.dark .btn.ghost { background: #2c2c2e; color: #f5f5f7; }
.sec.dark .card { background: #2c2c2e; }
.sec.dark .badge { background: #3a3a3c; color: #d2d2d7; }
.head { display: flex; flex-direction: column; gap: 14px; margin-bottom: clamp(32px, 4vw, 56px); }
.head.center { align-items: center; text-align: center; }
.head .lead { max-width: 760px; }
.row { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap; }
.grid { display: grid; gap: 20px; }
.g2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.g3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.g4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
@media (max-width: 1000px) { .g4 { grid-template-columns: repeat(2, minmax(0, 1fr)); } .g3 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 640px) { .g2, .g3, .g4 { grid-template-columns: 1fr; } }
.grid > * { min-width: 0; }
.card { background: var(--bg2); border-radius: 20px; padding: 32px 28px; display: flex; flex-direction: column; gap: 16px; color: inherit; }
.card:hover { text-decoration: none; }
a.card:hover { background: color-mix(in srgb, var(--bg2) 85%, var(--fg) 6%); }
.sec.alt .card { background: var(--bg); }
.card .k { font-size: 13px; font-weight: 600; color: var(--muted); }
.card h3 { font-size: 19px; line-height: 1.55; }
.card > .more { margin-top: auto; }
.card.center { text-align: center; align-items: center; justify-content: center; padding: 36px 28px; }
.card.center h3 { max-width: 16em; }
.tbl td, .tbl th, .step p, .field .hint, .field .msg, .note, .hint, .chk span, details.li .body { line-height: 1.7; }
.stage { line-height: 1.5; }   /* 카드 끝 링크(›)는 카드 하단에 정렬 → 한 줄의 카드끼리 같은 위치 */
.card p { color: var(--muted); font-size: 15px; line-height: 1.75; margin: 0; }
.card .num { font-size: 40px; font-weight: 700; letter-spacing: -0.03em; color: var(--accent); line-height: 1; }
.hero { padding-block: clamp(72px, 10vw, 128px); text-align: center; }
.hero .wrap { display: flex; flex-direction: column; align-items: center; gap: 20px; }
.hero h1 { max-width: 900px; }
.hero h1.en { max-width: 1000px; font-size: clamp(32px, 4.6vw, 52px); }
.hero .lead { max-width: 760px; }
.hero .acts { display: flex; gap: 12px 24px; flex-wrap: wrap; justify-content: center; align-items: center; margin-top: 8px; }
/* 홈 첫 화면: 아래쪽을 흐르는 파란 점 파도(캔버스) */
.hero.home { position: relative; overflow: hidden; isolation: isolate; padding-bottom: clamp(190px, 22vw, 270px); }
.hero.home .wrap { position: relative; z-index: 1; }
.hero-fx { position: absolute; inset: 0; z-index: 0; pointer-events: none; }
.hero-fx canvas { width: 100%; height: 100%; display: block; }
.hero-fx::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, var(--bg) 0%, color-mix(in srgb, var(--bg) 78%, transparent) 36%, transparent 62%), linear-gradient(90deg, var(--bg) 0%, transparent 10%, transparent 90%, var(--bg) 100%); }
@media (max-width: 640px) { .hero.home { padding-bottom: 150px; } }
.crumb { font-size: 13px; color: var(--muted); display: flex; gap: 8px; padding-top: 16px; flex-wrap: wrap; }
.crumb a { color: var(--muted); }
/* tabs */
.tabs { display: flex; gap: 8px; flex-wrap: wrap; }
.tab { height: 40px; padding: 0 18px; border-radius: 999px; border: 0; background: var(--bg2); color: var(--fg); font-size: 14px; font-weight: 500; }
.sec.alt .tab { background: var(--bg); }
.tab[aria-pressed="true"], .sec.alt .tab[aria-pressed="true"] { background: var(--fg); color: var(--bg); }
.tab .tab-n { margin-left: 4px; font-size: 12px; opacity: .6; }
@media (max-width: 640px) { .tabs { flex-wrap: nowrap; overflow-x: auto; padding-bottom: 4px; } .tab { flex: 0 0 auto; } }
/* service cards */
.svc { display: flex; flex-direction: column; border-radius: 22px; background: rgba(255,255,255,.72); -webkit-backdrop-filter: blur(24px) saturate(170%); backdrop-filter: blur(24px) saturate(170%); border: 1px solid rgba(255,255,255,.8); box-shadow: inset 0 1px 0 #fff, 0 8px 28px rgba(20, 40, 80, .06); color: inherit; padding: 10px 10px 0; transition: transform .25s ease, box-shadow .25s ease, background .25s ease; }
.svc:hover { text-decoration: none; transform: translateY(-4px); background: rgba(255,255,255,.95); box-shadow: inset 0 1px 0 #fff, 0 18px 44px rgba(20, 40, 80, .12); }

.svc .thumb { aspect-ratio: 16 / 11; max-width: 100%; background: #f5f6f8; overflow: hidden; display: flex; align-items: center; justify-content: center; border: 1px solid rgba(0,0,0,.05); border-radius: 14px; }
.svc .thumb img { width: 100%; height: 100%; object-fit: cover; object-position: top; }
.svc .thumb.logo img { object-fit: contain; padding: 28px; }
.svc .thumb .word { font-size: 26px; font-weight: 800; color: #b8c0cc; letter-spacing: .02em; }
.svc .thumb.cover { aspect-ratio: auto; min-height: 150px; position: relative; flex-direction: column; align-items: flex-start; justify-content: flex-end; gap: 6px; padding: 18px 22px 20px; border: 0; color: #fff; text-align: left; background: radial-gradient(circle at 1px 1px, rgba(255,255,255,.14) 1px, transparent 1.5px) 0 0 / 14px 14px, linear-gradient(135deg, var(--ac, #0B5CFF), color-mix(in srgb, var(--ac, #0B5CFF) 60%, #0a1f66)); }
.cv-k { position: absolute; left: 20px; top: 18px; padding: 3px 10px; border-radius: 999px; background: #fff; color: var(--ac, #0B5CFF); font-size: 12px; font-weight: 800; }
.cv-name { font-size: 28px; font-weight: 800; line-height: 1.15; letter-spacing: -.01em; word-break: keep-all; }
.cv-tag { font-size: 16px; font-weight: 700; color: rgba(255,255,255,.92); word-break: keep-all; text-wrap: balance; }
.svc[data-key]:has(.thumb.cover) { border-top: 1px solid rgba(255,255,255,.8); } .svc:has(.thumb.cover) .body { padding-top: 4px; } .svc:hover .cv-name { text-decoration: underline; text-underline-offset: 4px; }
@media (max-width: 640px) { .svc .thumb.cover { min-height: 0; aspect-ratio: 1 / 1; padding: 10px 12px 12px; gap: 3px; } .svc .thumb.cover .cv-k { left: 10px; top: 10px; padding: 2px 8px; font-size: 10px; } .cv-name { font-size: 17px; } .cv-tag { font-size: 12px; } .svc .thumb.cover .walk-soon { display: none; } }
.svc .body { padding: 16px 8px 16px; display: flex; flex-direction: column; gap: 6px; flex: 1; }
.svc .meta { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-top: auto; padding-top: 12px; border-top: 1px solid rgba(0,0,0,.07); }
.svc .badge { background: rgba(255,255,255,.7); } .svc .badge.live { background: rgba(224,245,232,.9); }
.svc .body .top { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.svc .body .k { font-size: 12px; font-weight: 700; color: var(--accent); letter-spacing: .02em; }
.svc .body .top { display: none; }
@media (max-width: 640px) { .svc { flex-direction: row; gap: 12px; padding: 10px; } .svc .thumb { width: 116px; aspect-ratio: 1 / 1; flex: 0 0 auto; align-self: flex-start; border-radius: 12px; } .svc .thumb.logo img { padding: 10px; } .svc .body { padding: 2px 0 0; gap: 4px; min-width: 0; } .svc .body strong { font-size: 16px; } .svc .body p { font-size: 13px; } .svc .meta { padding-top: 8px; } .stbar { margin-top: 8px; } }
.svc .body strong { font-size: 18px; font-weight: 700; letter-spacing: -0.01em; }
.svc .body p { font-size: 14px; color: var(--muted); }
/* lists */
.list { display: flex; flex-direction: column; border-top: 1px solid var(--line); }
.li { display: grid; grid-template-columns: 1fr auto; gap: 8px 24px; align-items: center; padding: 20px 4px; border-bottom: 1px solid var(--line); color: inherit; }
.li:hover { text-decoration: none; background: transparent; } .li:hover .t { color: var(--accent); }   /* 모든 게시판: 회색 바탕 대신 제목 색만(2026. 12. 9.) */
.li .t + br + .m, .li .t + br + .m ~ .m { display: inline-block; margin-top: 8px; }
[data-fit] { max-width: none !important; } .hl-split .hl-b { display: block; } .arch-hero > *, .arch-info { min-width: 0; } .arch-info { justify-self: stretch; width: 100%; } .share-row { margin: 14px 0 0; } .share-btn { display: inline-flex; align-items: center; gap: 6px; padding: 7px 14px; border: 1px solid var(--line); border-radius: 999px; background: var(--bg); color: var(--muted); font: inherit; font-size: 13px; font-weight: 600; cursor: pointer; vertical-align: middle; } .share-btn:hover { color: var(--accent); border-color: var(--accent); } .share-btn.done { color: #0a7a3d; border-color: #0a7a3d; } .share-btn.sm { padding: 4px 10px; font-size: 12px; margin-left: 10px; }   /* 제목과 요약 사이 여백 */
.li .t { font-size: 17px; font-weight: 600; line-height: 1.55; }
.li .m { font-size: 14px; color: var(--muted); }
.li .d { font-size: 14px; color: var(--muted); white-space: nowrap; }
@media (max-width: 640px) { .li { grid-template-columns: 1fr; } .li .d { white-space: normal; } }
details.li { display: block; }
details.li summary { display: grid; grid-template-columns: 1fr auto; gap: 8px 24px; align-items: center; cursor: pointer; list-style: none; }
details.li summary::-webkit-details-marker { display: none; }
details.li .body { padding: 14px 0 6px; color: var(--muted); font-size: 15px; max-width: 760px; }
details.li .body p { margin: 0 0 10px; } details.li .body ul, details.li .body ol { margin: 0 0 10px; padding-left: 22px; } details.li .body li { margin: 2px 0; }
details.li .body img, details.li .body iframe { max-width: 100%; border-radius: 12px; } details.li .body table { border-collapse: collapse; } details.li .body td, details.li .body th { border-bottom: 1px solid var(--line); padding: 6px 10px; text-align: left; }
/* steps */
.steps { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
.steps.svd-flow { grid-template-columns: repeat(5, minmax(0, 1fr)); }
.svd-list { margin: 4px 0 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px; color: var(--muted); font-size: 15px; line-height: 1.7; }
.svd-lang dd .chips { margin: 0; }
.step { background: var(--bg2); border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 8px; }
.sec.alt .step { background: var(--bg); }
.step .n { font-size: 14px; font-weight: 700; color: var(--accent); }
.step strong { font-size: 19px; }
.step p { font-size: 15px; color: var(--muted); }
@media (max-width: 1100px) { .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 520px) { .steps { grid-template-columns: minmax(0, 1fr); } .step { overflow-wrap: anywhere; } }
/* tables */
.tbl-wrap { overflow-x: auto; }
table.tbl { width: 100%; border-collapse: collapse; font-size: 15px; }
table.tbl th, table.tbl td { text-align: left; padding: 12px 10px; border-bottom: 1px solid var(--line); vertical-align: top; }
table.tbl th { color: var(--muted); font-weight: 600; font-size: 13px; }
/* forms */
.form { display: flex; flex-direction: column; gap: 18px; background: var(--bg2); border-radius: 24px; padding: clamp(20px, 4vw, 40px); }
.sec.alt .form { background: var(--bg); }
.field { display: flex; flex-direction: column; gap: 8px; min-width: 0; }
.field label { font-size: 14px; font-weight: 600; }
.field .hint { font-size: 13px; color: var(--muted); }
.field input, .field select, .field textarea { width: 100%; max-width: 100%; border: 1px solid var(--line); border-radius: 12px; padding: 13px 14px; background: var(--bg); color: var(--fg); font-size: 16px; }
.field input:focus, .field select:focus, .field textarea:focus { outline: 2px solid var(--accent); border-color: var(--accent); }
.field.err input, .field.err select, .field.err textarea { border-color: #c0392b; }
.field .msg { font-size: 13px; color: #c0392b; display: none; }
.field.err .msg { display: block; }
.chk { display: flex; gap: 10px; align-items: flex-start; font-size: 15px; }
.chk input { width: 18px; height: 18px; margin-top: 4px; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.mem-sub { --mc: #1E3F8F; background: #fff; border: 1px solid var(--line); border-top: 4px solid var(--mc); border-radius: 18px; padding: 22px 24px 24px; margin-bottom: 16px; }
.mem-sub .mem-h { display: flex; align-items: center; gap: 10px; margin: 0 0 16px; font-size: 18px; font-weight: 800; color: var(--mc); }
.mem-sub .mem-h::before { content: ""; width: 10px; height: 10px; border-radius: 50%; background: var(--mc); flex: none; }
.mem-n { padding: 2px 10px; border-radius: 999px; background: color-mix(in srgb, var(--mc) 10%, #fff); color: var(--mc); font-size: 13px; font-weight: 700; }
.mem-sub .chips { gap: 8px; }
.mem-grp .mem-sub .chip { background: color-mix(in srgb, var(--mc) 6%, #fff); border: 1px solid color-mix(in srgb, var(--mc) 20%, #fff); color: #1F2937; font-weight: 500; }
.mem-sub a.chip:hover { border-color: var(--mc); text-decoration: none; }
.mem-grp .mem-sub .mou-tag { background: var(--mc); color: #fff; }
@media (max-width: 640px) { .mem-sub { padding: 18px 16px 18px; } }
.mem-grp { border-top: 2px solid var(--fg); padding-top: 18px; margin-bottom: 40px; } .mem-lab { display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; margin-bottom: 18px; } .mem-lab strong { font-size: 24px; font-weight: 800; } .mem-lab span { color: var(--muted); font-size: 15px; } .mem-h { font-size: 17px; margin: 22px 0 10px; } .mem-lab + .mem-h { margin-top: 0; }
.chip.mou { display: inline-flex; align-items: center; gap: 6px; color: inherit; } a.chip.mou:hover { text-decoration: none; box-shadow: inset 0 0 0 1px var(--accent); } .mou-tag { display: inline-block; padding: 1px 7px; border-radius: 999px; background: #E8F0FF; color: var(--accent); font-size: 11px; font-weight: 700; line-height: 1.6; vertical-align: 1px; }
.nowrap { white-space: nowrap; letter-spacing: -.02em; font-size: .93em; }
html[lang=en] .nowrap { white-space: normal; }
.chipgrps { display: flex; flex-direction: column; gap: 14px; }
.vid { display: flex; flex-direction: column; gap: 12px; }
.vid-play { position: relative; display: block; width: 100%; aspect-ratio: 16 / 9; border: 0; padding: 0; border-radius: 18px; overflow: hidden; background: #000; cursor: pointer; }
.vid-play img { width: 100%; height: 100%; object-fit: cover; display: block; opacity: .92; transition: transform .3s; }
.vid-play:hover img { transform: scale(1.03); }
.vid-play .play { position: absolute; left: 50%; top: 50%; width: 64px; height: 64px; margin: -32px 0 0 -32px; border-radius: 50%; background: rgba(255,255,255,.92); box-shadow: 0 6px 24px rgba(0,0,0,.25); }
.vid-play .play::after { content: ""; position: absolute; left: 26px; top: 20px; border-style: solid; border-width: 12px 0 12px 20px; border-color: transparent transparent transparent var(--accent); }
.vid-play .len { position: absolute; right: 10px; bottom: 10px; padding: 2px 8px; border-radius: 6px; background: rgba(0,0,0,.72); color: #fff; font-size: 12px; font-weight: 600; }
.vid iframe { width: 100%; aspect-ratio: 16 / 9; border: 0; border-radius: 18px; display: block; background: #000; }
.vmodal { position: fixed; inset: 0; z-index: 1000; display: flex; align-items: center; justify-content: center; padding: 16px; } .vmodal[hidden] { display: none; }
.vmodal-bg { position: absolute; inset: 0; background: rgba(0,0,0,.6); }
.vmodal-panel { position: relative; width: min(960px, 100%); background: #fff; border-radius: 16px; box-shadow: 0 20px 60px rgba(0,0,0,.35); overflow: hidden; }
.vmodal-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 14px 12px 22px; border-bottom: 1px solid var(--line); }
.vmodal-title { font-size: 17px; font-weight: 700; color: var(--accent); margin: 0; }
.vmodal-x { width: 40px; height: 40px; border: 0; border-radius: 8px; background: transparent; font-size: 30px; line-height: 1; cursor: pointer; color: var(--ink); } .vmodal-x:hover, .vmodal-x:focus-visible { background: var(--bg2, #f2f2f5); outline: none; }
.vmodal-body { position: relative; aspect-ratio: 16 / 9; background: #000; } .vmodal-body iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.vbtns { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.vid[id^="try-"] { scroll-margin-top: 90px; } .vid[id^="try-"]:target { outline: 3px solid var(--accent); outline-offset: 8px; border-radius: 18px; }
.trial { display: flex; flex-direction: column; gap: 6px; margin: 16px auto 0; max-width: 980px; padding: 14px 16px; border-radius: 14px; border: 1px solid #a7f3d0; background: #ecfdf5; text-align: left; } .trial.compact { margin-top: 12px; padding: 12px 14px; }
.trial-k { font-size: 13px; font-weight: 700; color: #047857; } .trial .btn { align-self: flex-start; margin-top: 4px; }
.trial-acct { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 14px; } .trial-acct code { background: #fff; border: 1px solid #a7f3d0; border-radius: 6px; padding: 1px 6px; margin-left: 4px; }
.trial-copy { margin-left: 6px; border: 0; background: none; color: #047857; font: inherit; font-size: 12px; text-decoration: underline; cursor: pointer; }
.trial-card { display: flex; flex-direction: column; gap: 6px; padding: 20px; border: 1px solid var(--line); border-radius: 18px; background: #fff; } .trial-card .t { font-size: 19px; } .trial-card .trial { margin: 8px 0 0; }
.vid-cover { position: relative; display: block; width: 100%; aspect-ratio: 16 / 9; border-radius: 18px; overflow: hidden; background: #e9edf5; } .vid-cover img { width: 100%; height: 100%; object-fit: cover; display: block; } .vid-soon { position: absolute; left: 50%; bottom: 14px; transform: translateX(-50%); padding: 6px 14px; border-radius: 999px; background: rgba(255,255,255,.92); font-size: 14px; font-weight: 700; color: var(--muted); white-space: nowrap; }
/* 전체 데모 영상 카드: 같은 줄의 카드끼리 제목·설명·단계·단추·문서 높이를 맞춘다(subgrid) */
.vids.fgrid { row-gap: 0; }
.fcard { display: grid; grid-template-rows: subgrid; grid-row: span 8; gap: 0; align-content: start; margin-bottom: 44px; }
.fcard > .vid-body { display: contents; }
.fcard .vid-body > .m { margin-top: 14px; } .fcard .vid-body > .t { margin-top: 6px; } .fcard .vid-body > .small { margin-top: 6px; align-self: start; }
.fcard .vid-body > .try-steps { margin: 12px 0 0; align-self: start; } .fcard .vid-body > .vbtns { margin-top: 14px; align-self: start; align-content: flex-start; } .fcard .vid-body > .vbtns.docs { margin-top: 8px; } .fcard .vid-body > .vbtns:empty { margin: 0; } .fcard .vid-body > .trial { margin: 12px 0 0; align-self: start; }
@supports not (grid-template-rows: subgrid) { .fcard { display: flex; flex-direction: column; } .fcard > .vid-body { display: flex; flex-direction: column; } }
.btn.btn-demo { background: #fff; color: var(--accent); box-shadow: inset 0 0 0 1.5px var(--accent); } .btn.btn-demo:hover { background: var(--accent); color: #fff; }
.finder { border: 1px solid var(--line); border-radius: 22px; background: linear-gradient(160deg, #f5f9ff, #fff 55%); padding: 26px; }
.fd-intro { display: flex; gap: 22px; align-items: center; } .fd-intro h3 { font-size: 22px; margin: 0 0 6px; } .fd-intro .btn { margin-top: 12px; }
.fd-duo { display: flex; flex: none; } .fd-duo img { width: 84px; height: 84px; border-radius: 50%; border: 3px solid #fff; box-shadow: 0 6px 18px rgba(30,63,143,.15); background: #eaf2ff; } .fd-duo img + img { margin-left: -18px; }
.finder.on .fd-intro { display: none; } .fd-bar { display: none; height: 6px; border-radius: 99px; background: #e6edf9; overflow: hidden; margin-bottom: 18px; } .finder.on .fd-bar { display: block; } .fd-bar i { display: block; height: 100%; width: 0; background: var(--accent); transition: width .3s; }
.fd-q { display: flex; gap: 12px; align-items: flex-start; } .fd-av { width: 56px; height: 56px; border-radius: 50%; flex: none; background: #eaf2ff; }
.fd-bubble { background: #fff; border: 1px solid var(--line); border-radius: 4px 18px 18px 18px; padding: 12px 16px; } .fd-bubble p { margin: 2px 0 0; font-size: 17px; font-weight: 600; } .fd-bubble p.small { font-size: 14px; font-weight: 400; color: var(--muted); }
.fd-who { font-size: 12px; color: var(--accent); font-weight: 700; }
.fd-opts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin: 18px 0 0 68px; }
.fd-opt { text-align: left; padding: 14px 16px; border: 1.5px solid var(--line); border-radius: 14px; background: #fff; font: inherit; font-size: 15px; cursor: pointer; transition: border-color .15s, transform .15s; } .fd-opt:hover, .fd-opt:focus-visible { border-color: var(--accent); color: var(--accent); transform: translateY(-1px); outline: none; }
.fd-back { margin: 12px 0 0 68px; border: 0; background: none; color: var(--muted); font: inherit; font-size: 13px; cursor: pointer; }
.fd-picks { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-top: 18px; } .fd-pick { display: flex; flex-direction: column; gap: 6px; padding: 16px; border: 1px solid var(--line); border-radius: 16px; background: #fff; } .fd-pick strong { font-size: 18px; } .fd-pick .vbtns { margin-top: auto; padding-top: 8px; }
.fd-rank { font-size: 12px; font-weight: 700; color: #b45309; } .fd-end { display: flex; gap: 16px; align-items: center; margin-top: 16px; }
@media (max-width: 760px) { .fd-intro { flex-direction: column; text-align: center; } .fd-opts { grid-template-columns: 1fr; margin-left: 0; } .fd-back { margin-left: 0; } .fd-picks { grid-template-columns: 1fr; } }
.walk-grid { gap: 22px; } .walk-card { display: flex; flex-direction: column; border: 1px solid var(--line); border-radius: 18px; background: #fff; overflow: hidden; transition: box-shadow .2s, transform .2s; } .walk-card:hover { box-shadow: 0 10px 28px rgba(15,30,61,.12); transform: translateY(-2px); }
.walk-cover { position: relative; display: flex; flex-direction: column; align-items: flex-start; justify-content: flex-end; gap: 6px; min-height: 150px; padding: 18px 22px 20px; border: 0; text-align: left; color: #fff; cursor: pointer; background: radial-gradient(circle at 1px 1px, rgba(255,255,255,.14) 1px, transparent 1.5px) 0 0 / 14px 14px, linear-gradient(135deg, var(--ac), color-mix(in srgb, var(--ac) 60%, #0a1f66)); font: inherit; }
.walk-n { position: absolute; left: 20px; top: 18px; padding: 3px 10px; border-radius: 999px; background: #fff; color: var(--ac); font-size: 12px; font-weight: 800; }
.walk-soon { position: absolute; right: 18px; top: 18px; padding: 3px 10px; border-radius: 999px; background: #FBBF24; color: #3b2a00; font-size: 12px; font-weight: 800; }
.walk-name { font-size: 28px; font-weight: 800; line-height: 1.15; letter-spacing: -.01em; word-break: keep-all; }
.walk-tag { font-size: 16px; font-weight: 700; color: rgba(255,255,255,.92); word-break: keep-all; }
.walk-cover:hover .walk-name { text-decoration: underline; text-underline-offset: 4px; }
.walk-grp { grid-column: 1 / -1; display: flex; align-items: baseline; gap: 12px; padding: 6px 0 2px; border-bottom: 2px solid var(--fg); margin-top: 18px; } .walk-grp:first-child { margin-top: 0; } .walk-grp strong { font-size: 22px; font-weight: 800; } .walk-grp span { color: var(--muted); font-size: 14px; }
.walk-body { display: flex; flex-direction: column; gap: 10px; padding: 16px 20px 18px; flex: 1; border-top: 4px solid var(--ac); } .walk-lead { font-size: 15px; color: var(--fg); line-height: 1.55; word-break: keep-all; text-wrap: pretty; } .walk-body .vbtns { margin-top: auto; padding-top: 4px; align-items: center; } .walk-body .btn:not(.ghost) { background: var(--ac); border-color: var(--ac); }
.walk-modal { position: fixed; inset: 0; z-index: 1000; display: flex; align-items: center; justify-content: center; padding: 16px; } .walk-modal[hidden] { display: none; }
.walk-panel { position: relative; width: min(1360px, 100%); max-height: calc(100vh - 32px); max-height: calc(100dvh - 32px); display: flex; flex-direction: column; background: #fff; border-radius: 18px; box-shadow: 0 20px 60px rgba(0,0,0,.35); overflow: hidden; }
.walk-sub { font-size: 12px; font-weight: 700; color: var(--accent); }
.walk-main { display: grid; grid-template-columns: minmax(0, 2.4fr) minmax(300px, 1fr); min-height: 0; flex: 1; }
.walk-shotwrap { position: relative; min-height: 0; min-width: 0; display: flex; background: #eef2f8; }
.walk-shot { position: relative; flex: 1; min-width: 0; min-height: 0; display: flex; padding: 14px; overflow: auto; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; }
.walk-shot img { margin: auto; max-width: 100%; max-height: calc(100vh - 150px); object-fit: contain; border-radius: 8px; box-shadow: 0 4px 18px rgba(0,0,0,.12); background: #fff; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; }
.walk-shot.zoom img { max-width: none; max-height: none; width: 180%; } .walk-shot.fin img { opacity: .35; } .walk-shot.play img { cursor: pointer; }
.walk-hot { position: absolute; border: 0; padding: 0; background: transparent; border-radius: 10px; cursor: pointer; -webkit-tap-highlight-color: transparent; } .walk-hot[hidden] { display: none; }
.walk-hot:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.walk-shot:not(.play):not(.solved) .walk-hot { display: none; }
.walk-shot.hinted .walk-hot { background: rgba(30,63,143,.10); box-shadow: 0 0 0 3px var(--accent); animation: walkPulse 1.1s ease-in-out infinite; }
.walk-shot.solved .walk-hot { background: rgba(22,163,74,.10); box-shadow: 0 0 0 3px #16a34a; pointer-events: none; animation: walkPop .45s ease-out; }
.walk-shot.solved .walk-hot::after { content: '✓'; position: absolute; right: -10px; top: -10px; width: 24px; height: 24px; border-radius: 50%; background: #16a34a; color: #fff; font-size: 14px; font-weight: 800; display: flex; align-items: center; justify-content: center; }
@keyframes walkPulse { 0%, 100% { box-shadow: 0 0 0 3px var(--accent), 0 0 0 4px rgba(30,63,143,.35); } 50% { box-shadow: 0 0 0 3px var(--accent), 0 0 0 16px rgba(30,63,143,0); } }
@keyframes walkPop { 0% { transform: scale(.85); } 60% { transform: scale(1.08); } 100% { transform: scale(1); } }
.walk-miss { position: absolute; width: 34px; height: 34px; margin: -17px 0 0 -17px; border-radius: 50%; background: rgba(220,38,38,.92); color: #fff; font-weight: 800; display: flex; align-items: center; justify-content: center; pointer-events: none; animation: walkMiss .8s ease-out forwards; } .walk-miss[hidden] { display: none; }
@keyframes walkMiss { 0% { transform: scale(.4); opacity: 0; } 25% { transform: scale(1.1); opacity: 1; } 70% { opacity: 1; } 100% { transform: scale(1); opacity: 0; } }
.walk-type { position: absolute; z-index: 2; min-height: 36px; padding: 6px 12px; background: #fff; border: 2px solid var(--accent); border-radius: 10px; font-size: 14px; line-height: 1.5; color: #111; pointer-events: none; box-shadow: 0 6px 18px rgba(0,0,0,.18); } .walk-type[hidden] { display: none; }
.walk-type::after { content: ''; display: inline-block; vertical-align: -2px; width: 2px; height: 1.1em; background: var(--accent); margin-left: 2px; animation: walkBlink 1s steps(1) infinite; } @keyframes walkBlink { 50% { opacity: 0; } }
.walk-tools { position: absolute; right: 14px; bottom: 14px; display: flex; gap: 6px; z-index: 3; } .walk-tools[hidden] { display: none; }
.walk-tools > [hidden] { display: none; }
.walk-tools > * { padding: 5px 12px; border: 0; border-radius: 999px; background: rgba(15,23,42,.74); color: #fff; font: inherit; font-size: 12px; font-weight: 700; text-decoration: none; cursor: pointer; }
.walk-side { display: flex; flex-direction: column; gap: 14px; padding: 18px 20px; overflow-y: auto; } .walk-side .fd-bubble p.walk-h { font-size: 17px; } .walk-side .fd-bubble p.walk-t { white-space: pre-line; line-height: 1.7; color: var(--ink); }
.walk-side .fd-bubble.shake { animation: walkShake .35s; } @keyframes walkShake { 20% { transform: translateX(-6px); } 50% { transform: translateX(6px); } 80% { transform: translateX(-3px); } }
.walk-hint { margin-top: 10px; padding: 6px 12px; border: 1px solid var(--line); border-radius: 999px; background: #fff; font: inherit; font-size: 13px; font-weight: 700; color: var(--accent); cursor: pointer; } .walk-hint[hidden] { display: none; }
.walk-opts { display: flex; flex-direction: column; gap: 8px; margin-top: 10px; } .walk-opts[hidden] { display: none; } .walk-opts .btn { justify-content: flex-start; text-align: left; white-space: normal; height: auto; padding: 9px 14px; line-height: 1.4; } .walk-opts .btn.no { opacity: .45; text-decoration: line-through; }
.walk-dots { display: flex; gap: 6px; align-items: center; } .walk-dots button { width: 26px; height: 8px; border: 0; border-radius: 99px; background: #dbe3f0; cursor: pointer; padding: 0; } .walk-dots button.ok { background: #86d0a3; } .walk-dots button.star { background: #f5b301; } .walk-dots button.on { outline: 2px solid var(--accent); outline-offset: 2px; } .walk-dots span { opacity: .3; font-size: 14px; } .walk-dots span.on { opacity: 1; }
.walk-end { display: flex; flex-wrap: wrap; gap: 8px; } .walk-end[hidden] { display: none; } .walk-nav { display: flex; justify-content: space-between; margin-top: auto; } .walk-nav button[disabled] { opacity: .35; cursor: default; }
.walk-orig { color: var(--accent); white-space: nowrap; } .walk-orig[hidden] { display: none; }
@media (max-width: 860px) { .walk-side { padding-bottom: 0 !important; } .walk-side .try-foot { display: none; } .walk-side .walk-nav { position: sticky; bottom: 0; z-index: 1; margin: auto -16px 0; padding: 8px 16px calc(10px + env(safe-area-inset-bottom, 0px)); background: #fff; box-shadow: 0 -8px 12px #fff; }
  .walk-modal { padding: 0; } .walk-panel { max-height: 100vh; max-height: 100dvh; height: 100vh; height: 100dvh; border-radius: 0; } .walk-main { grid-template-columns: 1fr; grid-template-rows: minmax(0, 46%) minmax(0, 1fr); } .walk-shot { padding: 8px; } .walk-shot img { max-height: 100%; } .walk-shot.zoom img { width: 230%; } .walk-side { padding: 14px 16px calc(14px + env(safe-area-inset-bottom, 0px)); gap: 10px; } .walk-tools { right: 8px; bottom: 8px; } }
.try-grid { gap: 20px; } .try-card { display: flex; flex-direction: column; gap: 10px; padding: 22px; border: 1px solid var(--line); border-radius: 18px; background: #fff; }
.try-top { display: flex; gap: 14px; align-items: center; } .try-ic { font-size: 30px; width: 52px; height: 52px; display: grid; place-items: center; border-radius: 14px; background: color-mix(in srgb, var(--accent, #1E3F8F) 8%, #fff); flex: none; }
.try-top .m { display: block; font-size: 13px; color: var(--muted); } .try-top .t { font-size: 20px; font-weight: 700; }
.try-steps { margin: 4px 0 0; padding-left: 20px; font-size: 14px; line-height: 1.7; color: var(--ink); } .vid-body .try-steps { margin-top: 6px; font-size: 13px; color: var(--muted); }
.try-modal { position: fixed; inset: 0; z-index: 1000; display: flex; align-items: center; justify-content: center; padding: 16px; } .try-modal[hidden] { display: none; }
.try-bg { position: absolute; inset: 0; background: rgba(0,0,0,.55); }
.try-panel { position: relative; width: min(720px, 100%); max-height: calc(100vh - 32px); display: flex; flex-direction: column; background: #fff; border-radius: 18px; box-shadow: 0 20px 60px rgba(0,0,0,.35); overflow: hidden; }
.try-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; padding: 16px 14px 12px 22px; border-bottom: 1px solid var(--line); }
.try-head h2 { font-size: 20px; margin: 2px 0 0; color: var(--accent); } .try-sub { font-size: 12px; font-weight: 600; color: #b45309; background: #fef3c7; padding: 2px 8px; border-radius: 999px; }
.try-log { flex: 1; min-height: 240px; overflow-y: auto; padding: 18px 22px; display: flex; flex-direction: column; gap: 10px; background: var(--bg2, #f7f8fa); }
.try-msg { max-width: 88%; padding: 10px 14px; border-radius: 14px; font-size: 15px; line-height: 1.65; word-break: keep-all; overflow-wrap: anywhere; }
.try-msg.bot { align-self: flex-start; background: #fff; border: 1px solid var(--line); } .try-msg.me { align-self: flex-end; background: var(--accent, #1E3F8F); color: #fff; }
.try-msg pre { margin: 8px 0; padding: 10px 12px; border-radius: 10px; background: #0f172a; color: #e2e8f0; overflow-x: auto; font-size: 13px; line-height: 1.5; white-space: pre; } .try-msg code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: .92em; }
.try-msg.me code { color: #fff; } .dots i { display: inline-block; width: 7px; height: 7px; margin: 0 2px; border-radius: 50%; background: var(--muted); animation: trydot 1s infinite ease-in-out; } .dots i:nth-child(2) { animation-delay: .15s; } .dots i:nth-child(3) { animation-delay: .3s; }
@keyframes trydot { 0%, 80%, 100% { opacity: .25; } 40% { opacity: 1; } }
.try-samples { display: flex; flex-wrap: wrap; gap: 8px; padding: 12px 22px 0; } .try-samples .chip { border: 1px solid var(--line); background: #fff; border-radius: 999px; padding: 6px 12px; font: inherit; font-size: 13px; cursor: pointer; } .try-samples .chip:hover { border-color: var(--accent); color: var(--accent); }
.try-form { display: flex; gap: 10px; padding: 12px 22px 6px; align-items: flex-end; } .try-form textarea { flex: 1; resize: none; border: 1px solid var(--line); border-radius: 12px; padding: 10px 12px; font: inherit; font-size: 15px; } .try-form textarea:focus { outline: 2px solid var(--accent); border-color: transparent; }
.try-foot { margin: 0; padding: 0 22px 14px; font-size: 12px; color: var(--muted); }
@media (max-width: 600px) { .try-modal { padding: 0; } .try-panel { max-height: 100vh; height: 100vh; border-radius: 0; } .try-msg { max-width: 94%; } } button.more.vlink { background: none; border: 0; padding: 0; font: inherit; cursor: pointer; }
@media (max-width: 600px) { .vmodal { padding: 8px; } .vmodal-panel { border-radius: 12px; } }
.vid-body { display: flex; flex-direction: column; gap: 6px; } .vid-body .m { font-size: 13px; color: var(--muted); } .vid-body .t { font-size: 17px; font-weight: 600; line-height: 1.5; } .vid-body .more { font-size: 14px; }
.vids { gap: 28px 24px; }
.vid-ph { display: flex; align-items: center; justify-content: center; width: 100%; height: 100%; background: linear-gradient(135deg, #1E3F8F, #3A5BA8 60%, #8AA4E3); color: #fff; font-weight: 700; font-size: 22px; letter-spacing: .02em; }
.g3.vids .vid-play .play { width: 52px; height: 52px; margin: -26px 0 0 -26px; } .g3.vids .vid-play .play::after { left: 20px; top: 15px; border-width: 11px 0 11px 18px; }
.arch-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 28px 24px; }
@media (max-width: 1199px) { .arch-grid { grid-template-columns: repeat(3, 1fr); } } @media (max-width: 899px) { .arch-grid { grid-template-columns: repeat(2, 1fr); gap: 20px 14px; } }
@media (max-width: 480px) { .arch-grid { grid-template-columns: 1fr; gap: 14px; } .acard { flex-direction: row; align-items: flex-start; gap: 14px; } .acard .acover { width: 96px; flex: 0 0 auto; } .acard .abody { padding-top: 4px; } }
.acard { display: flex; flex-direction: column; gap: 12px; color: inherit; } .acard:hover { text-decoration: none; } .acard:hover .acover { transform: translateY(-4px); box-shadow: 0 16px 36px rgba(0,0,0,.18); }
.acover { display: block; aspect-ratio: 3 / 4; border-radius: 14px; overflow: hidden; background: var(--bg2); box-shadow: 0 6px 20px rgba(0,0,0,.10); transition: transform .25s, box-shadow .25s; border: 1px solid var(--line); }
.acover img { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
.acover-ph { display: flex; align-items: center; justify-content: center; width: 100%; height: 100%; padding: 16px; text-align: center; background: linear-gradient(160deg, #1E3F8F, #3A5BA8 70%, #8AA4E3); color: #fff; font-weight: 700; font-size: 16px; line-height: 1.45; }
.abody { display: flex; flex-direction: column; gap: 4px; } .abody .t { font-size: 15px; font-weight: 600; line-height: 1.5; } .abody .m { font-size: 13px; color: var(--muted); line-height: 1.6; }
.arch-hero { display: grid; grid-template-columns: 1fr; gap: 0; align-items: center; justify-items: center; text-align: center; max-width: 900px; margin: 0 auto; }
.arch-hero h1 { text-wrap: balance; }
.arch-hero .acts { justify-content: center; margin-top: 16px; } .arch-hero .eyebrow { display: inline-block; }
.arch-cover { border-radius: 16px; overflow: hidden; box-shadow: 0 18px 44px rgba(0,0,0,.18); border: 1px solid var(--line); background: var(--bg2); } .arch-cover img { display: block; width: 100%; }
@media (max-width: 760px) { .arch-hero { grid-template-columns: 1fr; gap: 24px; } .arch-cover { max-width: 260px; } }
.pdf-frame { width: 100%; height: min(78vh, 980px); min-height: 480px; border: 1px solid var(--line); border-radius: 16px; background: var(--bg2); }
.art-ol { padding-left: 22px; } .art-ol li { margin: 6px 0; }
.lightbox { position: fixed; inset: 0; z-index: 90; background: rgba(10, 12, 18, .94); display: none; flex-direction: column; }
.lightbox.on { display: flex; }
.lb-bar { display: flex; align-items: center; gap: 16px; padding: 12px 20px; color: #fff; font-size: 14px; } .lb-cap { flex: 1; opacity: .85; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; } .lb-open { color: #fff; opacity: .85; } .lb-x { background: transparent; border: 0; color: #fff; font-size: 20px; cursor: pointer; padding: 4px 8px; }
.lb-body { flex: 1; min-height: 0; overflow: auto; display: flex; align-items: center; justify-content: center; padding: 0 20px 20px; }
.lb-body img { max-width: 100%; max-height: 100%; width: auto; height: auto; object-fit: contain; cursor: zoom-in; border-radius: 6px; }
.lightbox.zoom .lb-body { display: block; } .lightbox.zoom .lb-body img { max-width: none; max-height: none; cursor: zoom-out; margin: 0 auto; }
.gallery { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin: 8px 0 24px; }
.gallery.one { grid-template-columns: 1fr; }
.gallery .gal-item { margin: 0; } .gallery .gal-item a { display: block; border-radius: 16px; overflow: hidden; background: var(--bg2); border: 1px solid var(--line); }
.gallery .gal-item img { display: block; width: 100%; height: auto; }
.gallery .gal-item figcaption { font-size: 13px; color: var(--muted); margin-top: 8px; text-align: center; }
.gallery.album { grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 10px; } .gallery.album .gal-item figcaption { display: none; } .gallery.album .gal-item a { aspect-ratio: 4 / 3; border-radius: 10px; } .gallery.album .gal-item img { width: 100%; height: 100%; object-fit: cover; transition: transform .25s; } .gallery.album .gal-item a:hover img { transform: scale(1.03); }
@media (max-width: 600px) { .gallery.album { grid-template-columns: repeat(2, 1fr); gap: 8px; } }
.lb-nav { position: absolute; top: 50%; transform: translateY(-50%); width: 48px; height: 72px; border: 0; background: rgba(255,255,255,.12); color: #fff; font-size: 40px; line-height: 1; border-radius: 10px; cursor: pointer; display: none; } .lightbox.multi .lb-nav { display: block; } .lb-prev { left: 12px; } .lb-next { right: 12px; } .lb-nav:hover { background: rgba(255,255,255,.25); } .lightbox .lb-body { position: relative; }
.art-files { margin: 24px 0; padding: 18px 22px; border-radius: 16px; background: var(--bg2); }
.art-files a { word-break: break-all; overflow-wrap: anywhere; }
.art-files strong { display: block; font-size: 14px; margin-bottom: 6px; } .art-files ul { margin: 0; padding-left: 18px; } .art-files li { margin: 4px 0; }
/* 마스코트 챗봇(이음이·이루미) */
.kchat-fab { position: fixed; right: 20px; bottom: 20px; z-index: 70; display: flex; align-items: center; gap: 10px; padding: 6px 16px 6px 6px; border: 0; border-radius: 999px; background: var(--accent); color: #fff; font: inherit; font-size: 15px; font-weight: 700; box-shadow: 0 14px 34px rgba(30, 63, 143, .35); cursor: pointer; transition: transform .15s ease, box-shadow .15s ease; }
.kchat-fab:hover { transform: translateY(-2px); box-shadow: 0 18px 40px rgba(30, 63, 143, .42); }
.kchat-fab img { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; background: #fff; border: 2px solid #fff; }
.kchat-fab[aria-expanded="true"] { display: none; }
.kchat { position: fixed; right: 20px; bottom: 20px; z-index: 71; width: min(400px, calc(100vw - 40px)); height: min(640px, calc(100vh - 40px)); display: flex; flex-direction: column; background: #fff; color: var(--fg); border-radius: 24px; box-shadow: 0 30px 80px rgba(0, 0, 0, .28); overflow: hidden; }
.kchat[hidden] { display: none; }
.kc-head { display: flex; align-items: center; gap: 10px; padding: 14px 14px 12px 16px; background: linear-gradient(135deg, #1E3F8F, #3A5BA8); color: #fff; }
.kc-face { width: 42px; height: 42px; border-radius: 50%; object-fit: cover; border: 2px solid rgba(255,255,255,.7); background: #fff; }
.kc-who { flex: 1; min-width: 0; display: flex; flex-direction: column; } .kc-name { font-size: 16px; font-weight: 700; } .kc-sub { font-size: 12px; opacity: .85; }
.kc-lang { display: inline-flex; background: rgba(255,255,255,.18); border-radius: 999px; padding: 2px; } .kc-lang button { border: 0; background: transparent; color: #fff; font: inherit; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 999px; cursor: pointer; opacity: .8; } .kc-lang button[aria-pressed="true"] { background: #fff; color: var(--accent); opacity: 1; }
.kc-x { border: 0; background: transparent; color: #fff; font-size: 16px; cursor: pointer; padding: 4px 6px; }
.kc-body { flex: 1; overflow: auto; padding: 16px 14px 8px; display: flex; flex-direction: column; gap: 10px; background: #f5f6f8; }
.kc-msg { display: flex; gap: 8px; align-items: flex-end; max-width: 92%; } .kc-msg.me { align-self: flex-end; flex-direction: row-reverse; }
.kc-msg img { width: 28px; height: 28px; border-radius: 50%; object-fit: cover; flex: none; background: #fff; }
.kc-bub { padding: 10px 14px; border-radius: 18px; font-size: 15px; line-height: 1.6; background: #fff; border: 1px solid var(--line); word-break: keep-all; overflow-wrap: anywhere; }
.kc-msg.me .kc-bub { background: var(--accent); color: #fff; border-color: var(--accent); border-bottom-right-radius: 6px; } .kc-msg.bot .kc-bub { border-bottom-left-radius: 6px; }
.kc-bub a { color: var(--accent); text-decoration: underline; } .kc-msg.me .kc-bub a { color: #fff; }
.kc-bub p { margin: 0 0 8px; } .kc-bub p:last-child { margin: 0; } .kc-bub ul, .kc-bub ol { margin: 4px 0 6px; padding-left: 18px; } .kc-bub li { margin: 2px 0; }
.kc-src { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; } .kc-src a { font-size: 12px; padding: 3px 9px; border-radius: 999px; background: var(--s1-bg); color: var(--accent); text-decoration: none; border: 1px solid #cfe0ff; }
.kc-typing span { display: inline-block; width: 6px; height: 6px; margin: 0 2px; border-radius: 50%; background: #9aa3b2; animation: kc-dot 1s infinite; } .kc-typing span:nth-child(2) { animation-delay: .15s; } .kc-typing span:nth-child(3) { animation-delay: .3s; }
@keyframes kc-dot { 0%, 80%, 100% { transform: translateY(0); opacity: .5; } 40% { transform: translateY(-4px); opacity: 1; } }
.kc-quick { display: flex; gap: 6px; flex-wrap: wrap; padding: 8px 14px 4px; background: #f5f6f8; } .kc-quick button { border: 1px solid #cfe0ff; background: #fff; color: var(--accent); font: inherit; font-size: 13px; font-weight: 600; padding: 6px 11px; border-radius: 999px; cursor: pointer; } .kc-quick button:hover { background: var(--s1-bg); }
.kc-form { display: flex; gap: 8px; padding: 10px 12px 6px; background: #fff; border-top: 1px solid var(--line); } .kc-in { flex: 1; border: 1px solid var(--line); border-radius: 999px; padding: 11px 16px; font: inherit; font-size: 15px; } .kc-in:focus { outline: 2px solid var(--accent); border-color: var(--accent); }
.kc-send { width: 42px; height: 42px; border-radius: 50%; border: 0; background: var(--accent); color: #fff; font-size: 18px; font-weight: 700; cursor: pointer; } .kc-send:disabled { opacity: .5; }
.kc-note { margin: 0; padding: 0 16px 10px; font-size: 11px; color: var(--muted); background: #fff; }
@media (max-width: 520px) { .kchat { right: 0; bottom: 0; width: 100vw; height: 100dvh; border-radius: 0; } .kchat-fab .kc-hi { display: none; } .kchat-fab { padding: 6px; } }
@media (prefers-reduced-motion: reduce) { .kc-typing span { animation: none; } }
/* 사이트 배너(관리자 "홈 화면"에서 켬) */
.bv { background: #07091a; color: #f5f5f7; position: relative; overflow: hidden; } .bv::before { content: ""; position: absolute; inset: -40% -20% auto; height: 120%; background: radial-gradient(ellipse at 50% 0%, rgba(41,151,255,.28), transparent 60%); pointer-events: none; }
.bv .wrap { position: relative; } .bv .head { text-align: center; align-items: center; margin-bottom: 28px; } .bv .head .lead { margin-left: auto; margin-right: auto; text-align: center; } .bv .eyebrow { color: #7fb4ff; } .bv h2 { color: #fff; } .bv .lead { color: #c7c9d3; }
.bvid { position: relative; max-width: 1100px; margin: 0 auto; border-radius: 20px; overflow: hidden; background: #000; box-shadow: 0 30px 90px rgba(30,63,143,.35), 0 0 0 1px rgba(255,255,255,.08); aspect-ratio: 16 / 9; }
.bvid video { display: block; width: 100%; height: 100%; object-fit: cover; background: #000; }
.bvid .wm { position: absolute; right: 14px; top: 12px; font-size: 11px; letter-spacing: .04em; color: rgba(255,255,255,.75); background: rgba(0,0,0,.35); padding: 4px 9px; border-radius: 999px; pointer-events: none; backdrop-filter: blur(4px); }
.bvid .play { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: linear-gradient(180deg, rgba(0,0,0,0) 40%, rgba(0,0,0,.45)); border: 0; cursor: pointer; color: #fff; }
.bvid .play > span { width: 84px; height: 84px; border-radius: 50%; background: rgba(255,255,255,.14); border: 1.5px solid rgba(255,255,255,.7); display: flex; align-items: center; justify-content: center; font-size: 34px; padding-left: 6px; backdrop-filter: blur(6px); transition: transform .2s, background .2s; }
.bvid .play:hover > span { transform: scale(1.06); background: rgba(30,63,143,.75); border-color: transparent; } .bvid .play em { position: absolute; bottom: 20px; left: 0; right: 0; text-align: center; font-style: normal; font-size: 14px; color: rgba(255,255,255,.85); }
.bvid.playing .play { display: none; }
.bvid.auto .play { display: none; } .bvid .snd { display: none; position: absolute; left: 14px; bottom: 14px; border: 0; cursor: pointer; font: inherit; font-size: 13px; font-weight: 600; color: #fff; background: rgba(0,0,0,.55); padding: 8px 14px; border-radius: 999px; backdrop-filter: blur(6px); } .bvid .snd:hover { background: rgba(30,63,143,.85); } .bvid.auto .snd { display: block; }
.bv .cap { max-width: 1100px; margin: 16px auto 0; display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; font-size: 13px; color: #a1a1a6; } .bv .cap a { color: #7fb4ff; } .bv .cap .cr { display: inline-flex; align-items: center; gap: 8px; } .bv .cap .cr b { color: #f5f5f7; font-weight: 600; }
@media (max-width: 600px) { .bvid { border-radius: 12px; } .bvid .play > span { width: 64px; height: 64px; font-size: 26px; } .bvid .play em { display: none; } }
/* 안내 띠: 꽉 찬 파랑 대신 옅은 바탕 + 가는 선 (2026-12-27 유은님 「파란 바가 촌스러움」) */
.site-banner { background: #F5F8FE; border-bottom: 1px solid var(--line); color: #0F1E3D; font-size: 14px; font-weight: 500; padding: 9px 0; text-align: center; }
.site-banner .wrap::before { content: "안내"; display: inline-block; margin-right: 10px; padding: 1px 9px; border-radius: 999px; background: #1E3F8F; color: #fff; font-size: 12px; font-weight: 700; vertical-align: 1px; }
html[lang="en"] .site-banner .wrap::before { content: "Notice"; }
.site-banner a { color: #1E3F8F; font-weight: 700; text-decoration: none; margin-left: 10px; } .site-banner a:hover { text-decoration: underline; text-underline-offset: 3px; }
/* 관리자(콘텐츠 스튜디오) */
.cms-root { padding: 0; }
.login-wrap { min-height: 100vh; background: var(--bg2); padding: 48px 16px; }
.login-brand { display: flex; align-items: center; gap: 12px; margin-bottom: 20px; } .login-brand div span { font-size: 13px; color: var(--muted); display: block; } .login-brand strong { font-size: 18px; display: block; }
.mark { display: inline-flex; width: 38px; height: 38px; border-radius: 10px; background: var(--accent); color: #fff; font-weight: 800; font-size: 20px; align-items: center; justify-content: center; flex: none; }
.cms { display: grid; grid-template-columns: 236px 1fr; min-height: 100vh; background: #f5f6f8; color: #1d1d1f; }
.cms-side { background: #151b2b; color: #c9d1e3; display: flex; flex-direction: column; padding: 20px 14px; position: sticky; top: 0; height: 100vh; }
.cms-brand { display: flex; align-items: center; gap: 10px; padding: 6px 8px 18px; color: #fff; } .cms-brand:hover { text-decoration: none; } .cms-brand strong { display: block; font-size: 17px; letter-spacing: .04em; } .cms-brand div span { display: block; font-size: 11px; color: #8d97ad; letter-spacing: .08em; }
.cms-sec { font-size: 11px; letter-spacing: .14em; text-transform: uppercase; color: #6f7a92; padding: 10px 12px 6px; }
.cms-nav { display: flex; flex-direction: column; gap: 2px; }
.cms-nav a { display: flex; align-items: center; gap: 10px; padding: 10px 12px; border-radius: 10px; color: #c9d1e3; font-size: 14px; font-weight: 500; }
.cms-nav a i { font-style: normal; width: 18px; text-align: center; color: #8d97ad; font-size: 14px; }
.cms-nav a:hover { background: rgba(255,255,255,.06); text-decoration: none; color: #fff; } .cms-nav a.on { background: rgba(30,63,143,.22); color: #fff; } .cms-nav a.on i { color: #8AA4E3; }
.cms-nav .sub { display: none; flex-direction: column; gap: 1px; margin: 0 0 6px 0; padding-left: 26px; border-left: 0; }
.cms-nav > a.on + .sub { display: flex; }
.cms-nav .sub a { padding: 6px 12px; font-size: 13px; color: #9aa6bd; border-radius: 8px; } .cms-nav .sub a:hover { color: #fff; background: rgba(255,255,255,.05); } .cms-nav .sub a.on { color: #fff; background: rgba(30,63,143,.18); }
.cms-nav .sub .cnt { background: rgba(255,255,255,.07); font-size: 10px; height: 18px; min-width: 18px; }
.cms-nav .cnt { margin-left: auto; min-width: 22px; height: 20px; padding: 0 7px; border-radius: 999px; background: rgba(255,255,255,.1); font-size: 11px; display: inline-flex; align-items: center; justify-content: center; } .cms-nav .cnt:empty { display: none; }
.cms-side-foot { margin-top: auto; display: flex; flex-direction: column; gap: 12px; padding-top: 16px; border-top: 1px solid rgba(255,255,255,.08); }
.cms-open { display: flex; justify-content: space-between; padding: 8px 12px; font-size: 13px; color: #c9d1e3; } .cms-open:hover { color: #fff; text-decoration: none; }
.cms-user { display: flex; align-items: center; gap: 10px; padding: 6px 8px; font-size: 13px; flex-wrap: wrap; } .cms-user strong { display: block; color: #fff; font-size: 13px; } .cms-user span:not(.avatar) { display: block; font-size: 11px; color: #8d97ad; } .cms-user .btn { margin-left: auto; color: #c9d1e3; border-color: rgba(255,255,255,.2); }
.avatar { width: 32px; height: 32px; border-radius: 50%; background: #2a3550; color: #fff; display: inline-flex; align-items: center; justify-content: center; font-weight: 700; flex: none; }
.cms-main { min-width: 0; display: flex; flex-direction: column; }
.cms-top { position: sticky; top: 0; z-index: 20; display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 0 48px; height: 64px; background: #fff; border-bottom: 1px solid var(--line); }
.crumb-top { display: flex; align-items: center; gap: 10px; font-size: 14px; color: var(--muted); } .crumb-top strong { color: var(--fg); font-weight: 600; } .crumb-top .sep { color: #c7c7cc; }
.cms-top-r { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; justify-content: flex-end; }
.top-actions { display: inline-flex; gap: 8px; } .top-actions:empty { display: none; }
.cms-top .deploy { padding: 6px 12px; font-size: 13px; background: var(--bg2); border-radius: 999px; max-width: 420px; }
.cms-top .deploy #deploy-text { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.btn.dark { background: #151b2b; color: #fff; } .btn.dark:hover { filter: none; background: #0f1420; }
.cms-body { padding: 36px 48px 96px; width: 100%; max-width: 1760px; }
.cms-head { margin-bottom: 28px; display: flex; justify-content: space-between; gap: 16px; align-items: flex-end; flex-wrap: wrap; }
.cms-head .eyebrow { font-size: 11px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); margin: 0 0 6px; text-align: left; }
.cms-head h2 { margin: 0; font-size: 30px; letter-spacing: -.02em; } .cms-head p { margin: 6px 0 0; color: var(--muted); font-size: 15px; }
.cms-head .meta { text-align: right; font-size: 12px; color: var(--muted); line-height: 1.6; } .cms-head .meta strong { color: var(--fg); font-size: 13px; }
.panel { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 28px 32px; } .panel + .panel { margin-top: 24px; }
.panel h3 { margin: 0; font-size: 18px; } .panel .ph { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 16px; }
.panel .ph p { margin: 4px 0 0; font-size: 13px; color: var(--muted); }
.cms-split { display: grid; grid-template-columns: 440px 1fr; gap: 32px; align-items: start; }
@media (min-width: 1500px) { .cms-split { grid-template-columns: 520px 1fr; gap: 40px; } }
@media (min-width: 1800px) { .cms-split { grid-template-columns: 600px 1fr; gap: 48px; } }
.cms-list { position: sticky; top: 88px; padding: 0; overflow: hidden; display: flex; flex-direction: column; max-height: calc(100vh - 112px); min-width: 0; }
.cms-list .lh { display: flex; justify-content: space-between; align-items: center; padding: 18px 20px 12px; } .cms-list .lh strong { font-size: 15px; } .cms-list .lh .n { color: var(--muted); font-weight: 500; margin-left: 6px; }
.cms-list .search { padding: 0 20px 12px; } .cms-list .search input { width: 100%; border: 1px solid var(--line); border-radius: 10px; padding: 9px 12px 9px 34px; font-size: 14px; background: #fff url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="%236e6e73" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>') 12px center no-repeat; }
.cms-list .chips { display: flex; gap: 6px; flex-wrap: wrap; padding: 0 20px 12px; } .cms-list .chips button { height: 26px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line); background: #fff; font-size: 12px; font-weight: 600; } .cms-list .chips button.on { background: var(--fg); color: #fff; border-color: var(--fg); }
.cms-list .items { overflow: auto; border-top: 1px solid var(--line); }
.cms-item { display: block; padding: 16px 22px; border-bottom: 1px solid var(--line); color: var(--fg); border-left: 3px solid transparent; }
.cms-item:hover { background: #fafafa; text-decoration: none; } .cms-item.on { background: #f0f5ff; border-left-color: var(--accent); }
.cms-item .row1 { display: flex; justify-content: space-between; gap: 8px; font-size: 11px; color: var(--muted); margin-bottom: 4px; } .cms-item .row1 .st { font-weight: 600; } .cms-item .row1 .st.pub { color: #1a6b30; } .cms-item .row1 .st.off { color: #7a5200; }
.cms-item .t { display: block; font-size: 15px; font-weight: 600; line-height: 1.45; } .cms-item .d { display: block; font-size: 12px; color: var(--muted); margin-top: 4px; }
.cms-item.off .t { color: var(--muted); }
.cms-list .add { display: block; text-align: center; padding: 14px; font-size: 14px; font-weight: 600; color: var(--accent); border-top: 1px solid var(--line); background: #fff; } .cms-list .add:hover { background: #f0f5ff; text-decoration: none; }
.cms-editor .form { background: transparent; padding: 0; border-radius: 0; gap: 24px; }
.cms-editor .field label { font-size: 13px; } .cms-editor .field label .req { color: #c0392b; margin-left: 2px; }
.cms-editor .field input, .cms-editor .field select, .cms-editor .field textarea { padding: 11px 13px; border-radius: 10px; font-size: 15px; }
.cms-editor textarea { min-height: 88px; resize: vertical; font: inherit; line-height: 1.6; }
.cms-editor .ed { min-height: 460px; font-size: 17px; }
.cms-editor .status-row { display: flex; gap: 20px; flex-wrap: wrap; align-items: center; padding: 14px 16px; border-radius: 12px; background: var(--bg2); font-size: 14px; }
.cms-editor .danger-link { color: #c0392b; font-size: 13px; font-weight: 600; background: none; border: 0; padding: 0; cursor: pointer; }
.dirty { color: #b26a00; font-weight: 600; } .saved { color: #1a6b30; font-weight: 600; }
.stat-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; }
.stat { background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 20px 22px; color: var(--fg); } .stat:hover { text-decoration: none; border-color: #c7c7cc; }
.stat .delta { display: inline-block; margin-left: 8px; font-size: 13px; font-weight: 600; color: var(--muted); } .stat .delta.up { color: #0a7a3d; } .stat .delta.down { color: #b42318; }
.chips-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; } .chips-row .chip.on { background: var(--accent); color: #fff; border-color: var(--accent); }
.chart { width: 100%; height: auto; display: block; font: 12px/1 inherit; } .chart text.val { fill: #1E3F8F; font-size: 13px; font-weight: 700; } .chart text.uval { fill: #D9731A; font-size: 11px; font-weight: 700; } .chart text { fill: var(--muted); font-size: 11px; } .chart .grid { stroke: #eceef3; stroke-width: 1; } .chart .bar { fill: #1E3F8F; } .chart .bar:hover { fill: #0947c4; } .chart .line { fill: none; stroke: #F28C28; stroke-width: 2; stroke-linejoin: round; } .chart .dot { fill: #F28C28; stroke: #fff; stroke-width: 2; }
.legend { display: flex; gap: 16px; font-size: 13px; color: var(--muted); margin: 0 0 8px; } .legend i { display: inline-block; width: 10px; height: 10px; border-radius: 3px; margin-right: 6px; vertical-align: -1px; }
.bars { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px 12px; align-items: center; font-size: 14px; } .bars .lbl { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; } .bars .lbl .sub { color: var(--muted); font-size: 12px; margin-left: 6px; } .bars .n { color: var(--muted); font-size: 13px; font-variant-numeric: tabular-nums; } .bars .trk { grid-column: 1 / -1; height: 6px; background: #eef1f6; border-radius: 4px; overflow: hidden; margin: -4px 0 4px; } .bars .trk b { display: block; height: 100%; background: #1E3F8F; border-radius: 4px; }
.rank { width: 100%; border-collapse: collapse; font-size: 14px; } .rank th { text-align: left; font-size: 12px; color: var(--muted); font-weight: 600; padding: 6px 8px; border-bottom: 1px solid var(--line); } .rank td { padding: 8px; border-bottom: 1px solid #f0f1f4; vertical-align: top; } .rank td.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; } .rank .pth { color: var(--muted); font-size: 12px; display: block; } .rank .share { height: 4px; background: #eef1f6; border-radius: 3px; margin-top: 6px; overflow: hidden; } .rank .share b { display: block; height: 100%; background: #1E3F8F; }
.grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px; } .grid2 .panel { margin: 0; }
.hours { display: grid; grid-template-columns: repeat(24, 1fr); gap: 2px; align-items: end; height: 90px; } .hours b { display: block; background: #1E3F8F; border-radius: 3px 3px 0 0; min-height: 2px; opacity: .9; } .hours-x { display: grid; grid-template-columns: repeat(24, 1fr); font-size: 10px; color: var(--muted); margin-top: 4px; } .hours-x span:nth-child(3n+2), .hours-x span:nth-child(3n+3) { visibility: hidden; }
.stat .k { font-size: 12px; color: var(--muted); font-weight: 600; } .stat .num { display: block; font-size: 34px; font-weight: 800; letter-spacing: -.02em; margin: 6px 0 2px; } .stat p { margin: 0; font-size: 13px; color: var(--muted); }
.feed-row { display: grid; grid-template-columns: 56px 1fr auto; gap: 14px; align-items: center; padding: 12px 0; border-bottom: 1px solid var(--line); }
.feed-row .th { width: 56px; height: 40px; border-radius: 8px; background: var(--bg2); object-fit: cover; } .feed-row .th.ph { display: flex; align-items: center; justify-content: center; font-size: 11px; color: var(--muted); }
.feed-row .t { font-size: 14px; font-weight: 600; line-height: 1.4; } .feed-row .m { font-size: 12px; color: var(--muted); margin-top: 2px; } .feed-row.off .t { color: var(--muted); text-decoration: line-through; }
.feed-row .acts { display: flex; gap: 6px; }
.hist { display: flex; flex-direction: column; } .hist .h { display: grid; grid-template-columns: 1fr auto; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--line); font-size: 14px; } .hist .h .m { font-size: 12px; color: var(--muted); margin-top: 2px; }
@media (max-width: 1100px) { .cms-body { padding: 28px 24px 80px; } .cms-top { padding: 0 24px; } .cms-split { grid-template-columns: 320px 1fr; gap: 24px; } .panel { padding: 22px 24px; } }
@media (max-width: 900px) { .cms-nav .sub { display: none !important; } .cms { grid-template-columns: 1fr; } .cms-side { position: static; height: auto; padding: 12px 12px 8px; min-width: 0; max-width: 100vw; overflow: hidden; } .cms-brand { padding-bottom: 10px; } .cms-sec { display: none; } .cms-nav { flex-direction: row; overflow-x: auto; gap: 4px; padding-bottom: 6px; -webkit-overflow-scrolling: touch; scrollbar-width: none; } .cms-nav::-webkit-scrollbar { display: none; } .cms-nav a { white-space: nowrap; padding: 8px 10px; } .cms-nav a i { display: none; } .cms-side-foot { display: none; } .cms-top { padding: 0 16px; height: auto; min-height: 56px; flex-wrap: wrap; row-gap: 8px; padding-top: 8px; padding-bottom: 8px; } .cms-body { padding: 20px 16px 60px; } .cms-split { grid-template-columns: 1fr; } .cms-list { position: static; max-height: none; } .cms-list .items { max-height: 360px; } .feed-row { grid-template-columns: 1fr; } .feed-row .th { display: none; } }
.adm { display: grid; grid-template-columns: 220px 1fr; gap: 40px; align-items: start; }
.adm-nav { position: sticky; top: 72px; display: flex; flex-direction: column; gap: 4px; }
.adm-nav a { display: flex; justify-content: space-between; align-items: center; padding: 10px 14px; border-radius: 12px; color: var(--fg); font-weight: 500; }
.adm-nav a:hover { background: var(--bg2); text-decoration: none; } .adm-nav a.on { background: var(--fg); color: var(--bg); }
.adm-nav .cnt { font-size: 12px; color: var(--muted); } .adm-nav a.on .cnt { color: inherit; opacity: .7; }
.adm-main { min-width: 0; }
.adm-head { display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; margin-bottom: 20px; }
.adm-head h2 { margin: 0; font-size: 26px; }
.adm .li { grid-template-columns: 1fr auto; }
.adm .li .acts { display: flex; gap: 6px; flex-wrap: wrap; justify-content: flex-end; }
.btn.xs { height: 30px; padding: 0 12px; font-size: 13px; } .btn.danger { background: #c0392b; color: #fff; } .btn.ghost.danger { background: transparent; color: #c0392b; border: 1px solid #c0392b; }
.adm .li.off { opacity: .55; }
.ed-bar { display: flex; flex-wrap: wrap; gap: 4px; padding: 8px; border: 1px solid var(--line); border-bottom: 0; border-radius: 12px 12px 0 0; background: var(--bg2); }
.ed-bar button { height: 32px; padding: 0 10px; border: 0; border-radius: 8px; background: transparent; font-size: 13px; font-weight: 600; } .ed-bar button:hover { background: var(--bg); } .ed-bar button.on { background: var(--fg); color: var(--bg); }
.ed-bar .sep { width: 1px; background: var(--line); margin: 4px 4px; }
.ed { min-height: 360px; border: 1px solid var(--line); border-radius: 0 0 12px 12px; padding: 18px 20px; background: var(--bg); font-size: 16px; line-height: 1.75; outline: none; overflow: auto; }
.ed:focus { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent); }
.ed img { max-width: 100%; height: auto; } .ed table { border-collapse: collapse; width: 100%; } .ed td, .ed th { border: 1px solid var(--line); padding: 6px 10px; }
.ed-src { min-height: 360px; width: 100%; border: 1px solid var(--line); border-radius: 0 0 12px 12px; padding: 16px; font: 13px/1.6 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background: var(--bg); color: var(--fg); resize: vertical; }
.files-box { display: flex; flex-direction: column; gap: 8px; } .files-box .f { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 10px 14px; border-radius: 12px; background: var(--bg2); font-size: 14px; }
.toast { position: fixed; left: 50%; bottom: 24px; transform: translateX(-50%); z-index: 50; max-width: calc(100% - 32px); padding: 12px 18px; border-radius: 999px; background: var(--fg); color: var(--bg); font-size: 14px; font-weight: 600; box-shadow: 0 8px 30px rgba(0,0,0,.25); opacity: 0; pointer-events: none; transition: opacity .25s; }
.toast[data-show="1"] { opacity: 1; }
.deploy { display: flex; align-items: center; gap: 10px; padding: 10px 16px; border-radius: 12px; background: var(--bg2); font-size: 14px; }
.deploy .dot { width: 10px; height: 10px; border-radius: 50%; background: var(--muted); flex: none; } .deploy[data-state="running"] .dot { background: #f5c35a; animation: blink 1s infinite; } .deploy[data-state="ok"] .dot { background: #2fbf71; } .deploy[data-state="fail"] .dot { background: #c0392b; }
@keyframes blink { 50% { opacity: .3; } }
.modal { position: fixed; inset: 0; z-index: 60; display: none; align-items: center; justify-content: center; padding: 16px; background: rgba(0,0,0,.45); }
.modal[data-open="1"] { display: flex; }
.modal .box { width: min(100%, 560px); max-height: 90vh; overflow: auto; border-radius: 20px; background: var(--bg); padding: 28px; box-shadow: 0 20px 60px rgba(0,0,0,.3); }
.modal .box.wide { width: min(100%, 960px); }
.login { max-width: 560px; margin: 0 auto; }
.kv { display: grid; grid-template-columns: auto 1fr; gap: 6px 16px; font-size: 14px; } .kv dt { color: var(--muted); } .kv dd { margin: 0; }
@media (max-width: 860px) { .adm { grid-template-columns: 1fr; gap: 20px; } .adm-nav { position: static; flex-direction: row; overflow-x: auto; padding-bottom: 4px; } .adm-nav a { white-space: nowrap; } .adm .li { grid-template-columns: 1fr; } .adm .li .acts { justify-content: flex-start; } }
.nav a:hover { text-decoration: none; color: var(--accent); }
.mega { position: absolute; left: 0; right: 0; top: 100%; background: var(--bg); border-bottom: 1px solid var(--line); box-shadow: 0 24px 48px rgba(0,0,0,.10); z-index: 40; opacity: 0; visibility: hidden; transform: translateY(-10px); transition: opacity .22s ease, transform .22s ease, visibility 0s linear .22s; }
.mega.open { opacity: 1; visibility: visible; transform: none; transition: opacity .22s ease, transform .22s ease, visibility 0s; }
.mega-col { opacity: 0; transform: translateY(6px); transition: opacity .3s ease, transform .3s ease; } .mega.open .mega-col { opacity: 1; transform: none; }
.mega.open .mega-col:nth-child(2) { transition-delay: .03s; } .mega.open .mega-col:nth-child(3) { transition-delay: .06s; } .mega.open .mega-col:nth-child(4) { transition-delay: .09s; } .mega.open .mega-col:nth-child(5) { transition-delay: .12s; }
.dim { position: fixed; inset: 0; background: rgba(15, 23, 42, .32); backdrop-filter: blur(2px); -webkit-backdrop-filter: blur(2px); opacity: 0; pointer-events: none; transition: opacity .25s ease; z-index: 30; }
.dim.on { opacity: 1; pointer-events: auto; }
.mega-inner { display: grid; grid-template-columns: 220px 1fr; gap: 40px; padding: 28px 16px 34px; }
.mega-intro { display: flex; flex-direction: column; gap: 8px; align-self: stretch; padding: 4px 32px 4px 0; border-right: 1px solid var(--line); }
.mega-intro .eyebrow { display: block; text-align: left; font-size: 12px; letter-spacing: .04em; color: var(--accent); margin: 0; } .mega-intro strong { font-size: 20px; line-height: 1.35; letter-spacing: -.01em; } .mega-intro p { margin: 0 0 6px; font-size: 14px; line-height: 1.65; color: var(--muted); } .mega-intro .more { font-size: 14px; }
.mega-cols { display: grid; grid-template-columns: repeat(5, 1fr); gap: 28px; }
@media (min-width: 1025px) { .mega-cols { grid-template-columns: repeat(5, auto); justify-content: space-between; gap: 24px; } .mega-col-title { white-space: nowrap; } .mega-col li a { white-space: nowrap; } .mega-inner { grid-template-columns: 200px 1fr; gap: 32px; } }
@media (min-width: 1025px) { html[lang=en] .mega-col li a { white-space: normal; } html[lang=en] .mega-cols { gap: 20px; } html[lang=en] .mega-col { max-width: 230px; } }
.mega-col-title { display: block; font-size: 16px; font-weight: 700; color: var(--fg); padding-bottom: 10px; margin-bottom: 8px; border-bottom: 2px solid var(--fg); }
.mega-col-title:hover { text-decoration: none; color: var(--accent); border-color: var(--accent); }
.mega-col ul { list-style: none; margin: 0; padding: 0; } .mega-col li a { display: block; padding: 6px 0; font-size: 15px; color: var(--muted); line-height: 1.5; } .mega-col li a:hover, .mega-col li a:focus-visible { color: var(--accent); text-decoration: none; font-weight: 600; }
.mega-col.hot .mega-col-title { color: var(--accent); border-color: var(--accent); }
.mega-col li.feat { margin: 10px 0 6px; } .mega-col li.feat > a { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 10px 12px; border-radius: 12px; background: color-mix(in srgb, var(--accent) 10%, transparent); color: var(--accent); font-size: 16px; font-weight: 700; }
.mega-col li.feat > a:hover, .mega-col li.feat > a:focus-visible { background: var(--accent); color: var(--accent-fg); font-weight: 700; } .mtag { padding: 2px 8px; border-radius: 999px; background: var(--accent); color: var(--accent-fg); font-size: 11px; font-weight: 700; white-space: nowrap; } .mega-col li.feat > a:hover .mtag { background: #fff; color: var(--accent); }
.mega-intro a.more.feat { font-weight: 800; }
.mega-col li.feat.mkt > a, .mnav .msub > a.feat.mkt { --accent: #00968f; --accent-fg: #fff; } .mega-col li.feat.mkt { margin-top: 4px; } @media (min-width: 1025px) { .mega-col li.feat > a { font-size: 15px; padding: 9px 10px; gap: 6px; } .mega-col li.feat .mtag { font-size: 10.5px; padding: 2px 6px; } } .mega-intro a.more.feat.mkt { color: #00968f; }
.mnav .msub > a.feat .mtag { color: var(--accent-fg); font-size: 12px; } .mnav .msub > a.feat { justify-content: flex-start; gap: 8px; margin-bottom: 4px; background: color-mix(in srgb, var(--accent) 9%, transparent); color: var(--accent); font-weight: 700; }
.mega-col li.has-sub > a { color: var(--fg); font-weight: 600; } .mega-col ul ul { margin: 2px 0 6px 6px; padding-left: 12px; border-left: 1px solid var(--line); } .mega-col ul ul a { font-size: 14px; padding: 4px 0; }
.hdr { position: sticky; }
@media (max-width: 1024px) { .mega-inner { grid-template-columns: 1fr; gap: 20px; } .mega-intro { display: none; } .mega-cols { gap: 20px; } }
@media (max-width: 860px) { .mega, .dim { display: none !important; } }
.srch { position: fixed; inset: 0; z-index: 60; display: none; } .srch.on { display: block; }
.srch-back { position: absolute; inset: 0; background: rgba(15, 23, 42, .42); backdrop-filter: blur(3px); -webkit-backdrop-filter: blur(3px); animation: fadein .2s ease; }
.srch-box { position: absolute; left: 50%; top: 11vh; transform: translateX(-50%); width: min(720px, calc(100% - 32px)); background: var(--bg); border-radius: 22px; box-shadow: 0 30px 80px rgba(0,0,0,.30); overflow: hidden; animation: popin .22s ease; }
.srch-head { display: flex; align-items: center; gap: 12px; padding: 14px 18px; border-bottom: 1px solid var(--line); color: var(--muted); }
.srch-head input { flex: 1; border: 0; outline: 0; background: transparent; font-size: 18px; color: var(--fg); min-width: 0; } .srch-head input::-webkit-search-cancel-button, .srch-head input::-webkit-search-decoration { -webkit-appearance: none; display: none; } .srch-head input::placeholder { color: var(--muted); }
.srch-x { border: 0; background: var(--bg2); width: 32px; height: 32px; border-radius: 50%; font-size: 14px; color: var(--muted); }
.srch-cnt { padding: 10px 18px 0; font-size: 13px; color: var(--muted); }
.srch-list { max-height: 56vh; overflow: auto; padding: 6px 18px 8px; } .srch-list .li { padding: 12px 4px; } .srch-list .li .t { font-size: 16px; }
.srch-foot { padding: 10px 18px 14px; font-size: 12px; color: var(--muted); border-top: 1px solid var(--line); }
body.noscroll { overflow: hidden; }
@keyframes fadein { from { opacity: 0; } to { opacity: 1; } } @keyframes popin { from { opacity: 0; transform: translateX(-50%) translateY(-10px) scale(.98); } to { opacity: 1; transform: translateX(-50%) translateY(0) scale(1); } }
/* KELI 소개: 조직도 */
.org { display: flex; flex-direction: column; align-items: center; max-width: 1040px; margin: 0 auto; }
.org-lv { display: flex; justify-content: center; width: 100%; }
.org-box { position: relative; background: var(--bg); border-radius: 18px; padding: 22px 22px 20px; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center; width: min(100%, 420px); box-shadow: 0 1px 0 rgba(0,0,0,.04), 0 10px 26px rgba(20, 40, 80, .07); }
.org-ic { width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: var(--s1-bg); color: var(--accent); margin-bottom: 4px; } .org-ic svg { width: 24px; height: 24px; }
.org-box strong { font-size: 18px; font-weight: 700; letter-spacing: -.01em; } .org-box span { font-size: 13px; color: var(--muted); }
.org-tags { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; margin-top: 8px; }
.org-tags b { font-weight: 500; font-size: 12.5px; line-height: 1.2; padding: 6px 10px; border-radius: 999px; background: var(--bg2); color: var(--fg); }
.org-box.top { background: var(--fg); color: var(--bg); } .org-box.top span { color: var(--bg); opacity: .75; } .org-box.top .org-ic { background: rgba(255,255,255,.14); color: #fff; } .org-box.top .org-tags b { background: rgba(255,255,255,.12); color: #fff; }
.org-box.mid { border: 2px solid var(--accent); }
.org-box.hot { background: var(--accent); color: #fff; } .org-box.hot > *:not(.shine) { position: relative; z-index: 1; } .org-box.hot span { color: #fff; opacity: .85; } .org-box.hot .org-ic { background: rgba(255,255,255,.18); color: #fff; } .org-box.hot .org-tags b { background: rgba(255,255,255,.16); color: #fff; }
.org-line { position: relative; width: 2px; height: 46px; background: linear-gradient(to bottom, var(--accent) 0 55%, transparent 55% 100%) 0 0 / 2px 12px repeat-y; display: flex; align-items: center; justify-content: center; animation: org-flow-y 1.1s linear infinite; }
.org-line::after { content: ""; position: absolute; left: 50%; bottom: -2px; width: 0; height: 0; border-left: 6px solid transparent; border-right: 6px solid transparent; border-top: 9px solid var(--accent); transform: translateX(-50%); animation: org-tip 1.1s ease-in-out infinite; }
.org-line b { position: absolute; white-space: nowrap; font-size: 12px; font-weight: 600; color: var(--accent); background: var(--bg2); border: 1px solid var(--line); border-radius: 999px; padding: 2px 10px; }
.org-row { position: relative; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; width: 100%; padding-top: 26px; }
.org-row::before, .org-row::after { content: ""; position: absolute; top: 0; height: 2px; background: linear-gradient(to right, var(--accent) 0 55%, transparent 55% 100%) 0 0 / 12px 2px repeat-x; }
.org-row::before { left: calc((100% - 40px) / 6); right: 50%; animation: org-flow-left 1.1s linear infinite; }
.org-row::after { left: 50%; right: calc((100% - 40px) / 6); animation: org-flow-right 1.1s linear infinite; }
.org-row .org-box { width: auto; }
.org-row .org-box::before { content: ""; position: absolute; left: 50%; top: -26px; width: 2px; height: 26px; margin-left: -1px; background: linear-gradient(to bottom, var(--accent) 0 55%, transparent 55% 100%) 0 0 / 2px 12px repeat-y; animation: org-flow-y 1.1s linear infinite; }
.org-row .org-box::after { content: ""; position: absolute; left: 50%; top: -8px; width: 0; height: 0; border-left: 6px solid transparent; border-right: 6px solid transparent; border-top: 9px solid var(--accent); transform: translateX(-50%); animation: org-tip 1.1s ease-in-out infinite; }
@keyframes org-flow-y { to { background-position-y: 12px; } }
@keyframes org-flow-right { to { background-position-x: 12px; } }
@keyframes org-flow-left { to { background-position-x: -12px; } }
@keyframes org-tip { 0%, 100% { transform: translateX(-50%) translateY(0); opacity: 1; } 50% { transform: translateX(-50%) translateY(3px); opacity: .7; } }
.org-box.hot { animation: org-hot 3.2s ease-in-out infinite; }
.org-box.hot .shine { position: absolute; inset: 0; border-radius: inherit; overflow: hidden; pointer-events: none; }
.org-box.hot .shine::before { content: ""; position: absolute; top: -40%; bottom: -40%; left: -60%; width: 40%; background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.28) 50%, rgba(255,255,255,0) 100%); transform: skewX(-18deg); animation: org-shine 4.5s ease-in-out infinite; }
@keyframes org-hot { 0%, 100% { transform: translateY(0); box-shadow: 0 10px 26px rgba(30, 63, 143, .22); } 50% { transform: translateY(-4px); box-shadow: 0 20px 44px rgba(30, 63, 143, .45); } }
@keyframes org-shine { 0% { left: -60%; } 35%, 100% { left: 140%; } }
@media (prefers-reduced-motion: reduce) { .org-line, .org-line::after, .org-row::before, .org-row::after, .org-row .org-box::before, .org-box.hot, .org-box.hot .shine::before { animation: none; } }
.org-base { width: 100%; background: var(--bg); border: 2px dashed #c3cad6; border-radius: 18px; padding: 16px 22px; display: flex; gap: 10px 22px; justify-content: center; flex-wrap: wrap; align-items: center; }
.org-base strong { font-size: 16px; margin-right: 6px; }
.org-m { display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; } .org-m .org-ic { width: 36px; height: 36px; margin: 0; } .org-m .org-ic svg { width: 20px; height: 20px; }
@media (max-width: 760px) { .org-row { grid-template-columns: 1fr; gap: 0; padding-top: 0; } .org-row::before { display: none; } .org-row .org-box { margin-top: 26px; } .org-row .org-box:first-child { margin-top: 0; } .org-row .org-box:first-child::before { display: none; } .org-base { flex-direction: column; align-items: flex-start; } }
/* 홈 KELI 소개 도형: 궤도형(가운데 KELI, 둘레에 참여 주체) */
.orbit { position: relative; width: min(100%, 560px); aspect-ratio: 1 / 1; margin: 0 auto; }
.orbit-svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.orbit-svg .ring { fill: none; stroke: #c3cad6; stroke-width: .45; stroke-dasharray: 1.6 1.6; transform-origin: 50px 50px; animation: orbit-spin 90s linear infinite; }
.orbit-svg .spokes line { stroke: #d6dbe4; stroke-width: .45; }
@media (prefers-reduced-motion: reduce) { .orbit-svg .ring { animation: none; } }
@keyframes orbit-spin { to { transform: rotate(360deg); } }
.ob-core { position: absolute; left: 50%; top: 50%; width: 36%; aspect-ratio: 1 / 1; transform: translate(-50%, -50%); border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; text-align: center; color: #fff; background: radial-gradient(circle at 35% 30%, #3A5BA8 0%, #1E3F8F 55%, #0847c4 100%); box-shadow: 0 18px 44px rgba(30, 63, 143, .32), inset 0 0 0 6px rgba(255,255,255,.12); }
.ob-core { animation: core-breathe 6s ease-in-out infinite; }
.ob-core::before, .ob-core::after { content: ""; position: absolute; inset: -4%; border-radius: 50%; border: 2px solid rgba(30, 63, 143, .45); animation: core-pulse 3.6s ease-out infinite; pointer-events: none; }
.ob-core::after { animation-delay: 1.8s; }
@keyframes core-breathe { 0%, 100% { transform: translate(-50%, -50%) scale(1); box-shadow: 0 18px 44px rgba(30, 63, 143, .32), inset 0 0 0 6px rgba(255,255,255,.12); } 50% { transform: translate(-50%, -50%) scale(1.04); box-shadow: 0 24px 56px rgba(30, 63, 143, .42), inset 0 0 0 6px rgba(255,255,255,.18); } }
@keyframes core-pulse { 0% { transform: scale(.96); opacity: .7; } 100% { transform: scale(1.38); opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .ob-core { animation: none; } .ob-core::before, .ob-core::after { animation: none; display: none; } }
.ob-core strong { font-size: clamp(26px, 6.4vw, 40px); font-weight: 800; letter-spacing: .03em; line-height: 1; }
.ob-core span { font-size: clamp(11px, 2.3vw, 14px); line-height: 1.35; opacity: .92; font-weight: 600; }
.ob-node { position: absolute; width: 26%; height: 26%; overflow: hidden; transform: translate(-50%, -50%); border-radius: 50%; background: #fff; border: 1px solid var(--line); box-shadow: 0 10px 26px rgba(0,0,0,.07); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; text-align: center; padding: 6%; }
.ob-node .org-ic { width: 28%; height: 28%; margin: 0 0 3px; flex: none; } .ob-node .org-ic svg { width: 55%; height: 55%; }
.ob-node strong { font-size: clamp(11px, 2.5vw, 14px); font-weight: 700; letter-spacing: -.01em; line-height: 1.25; }
.ob-node span { font-size: clamp(9px, 1.9vw, 11.5px); color: var(--muted); line-height: 1.3; max-width: 92%; }
.ob-node.src { background: #151b2b; color: #fff; border-color: #151b2b; box-shadow: 0 14px 30px rgba(21, 27, 43, .3); } .ob-node.src .org-ic { background: rgba(255,255,255,.14); color: #fff; } .ob-node.src span { color: rgba(255,255,255,.75); }
.ob-tag { position: absolute; transform: translate(-50%, -50%); white-space: nowrap; font-size: clamp(10px, 2.1vw, 12.5px); font-weight: 700; color: var(--accent); background: var(--s1-bg); border: 1px solid #cfe0ff; border-radius: 999px; padding: 4px 11px; }
.kd-cycle ol { gap: 0; }
.kd-cycle li { flex: 1; aspect-ratio: auto; }
/* 홈 KELI 소개 도형: 위→아래 흐름(이전 판 공용 규칙) */
.hl { color: var(--accent); font-weight: 700; }
.intro-grid .acts { display: flex; gap: 12px 28px; flex-wrap: wrap; align-items: center; }
.intro-grid { grid-template-columns: 6fr 6fr; align-items: center; gap: 56px; }
.kdiag { display: flex; flex-direction: column; align-items: center; }
.kd-src, .kd-node { display: flex; align-items: center; gap: 14px; background: var(--bg2); border-radius: 16px; padding: 14px 18px; min-width: 0; }
.kd-src { width: min(100%, 420px); } .kd-src .org-ic, .kd-node .org-ic { margin: 0; flex: 0 0 auto; }
.kd-src strong, .kd-node strong { display: block; font-size: 16px; font-weight: 700; letter-spacing: -.01em; }
.kd-src span, .kd-node span { display: block; font-size: 13px; color: var(--muted); line-height: 1.45; }
.kd-line { height: 40px; } .kd-line b { left: 50%; margin-left: 14px; }
.kd-core { width: 100%; display: flex; align-items: center; gap: 22px; padding: 22px 28px; border-radius: 20px; background: linear-gradient(120deg, #1E3F8F, #30529E); color: #fff; box-shadow: 0 16px 36px rgba(30, 63, 143, .28); }
.kd-core strong { font-size: 38px; font-weight: 800; letter-spacing: .02em; line-height: 1; }
.kd-core div { display: flex; flex-direction: column; gap: 3px; border-left: 1px solid rgba(255,255,255,.35); padding-left: 22px; min-width: 0; }
.kd-core .t { font-size: 17px; font-weight: 700; } .kd-core .s { font-size: 13px; opacity: .88; }
.kd-targets { width: 100%; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.kd-node .org-ic { width: 40px; height: 40px; } .kd-node .org-ic svg { width: 20px; height: 20px; } .kd-node strong { font-size: 15px; } .kd-node span { font-size: 12.5px; }
.kd-cycle { width: min(100%, 560px); margin: 26px auto 0; display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.kd-cycle .k { font-size: 13px; font-weight: 700; color: var(--muted); }
.kd-cycle ol { list-style: none; margin: 0; padding: 0; display: flex; flex: 1; align-items: center; counter-reset: c; min-width: 0; }
.kd-cycle li { counter-increment: c; position: relative; flex: 1; text-align: center; font-size: 14px; font-weight: 600; padding: 8px 4px; border-radius: 999px; background: var(--bg2); }
.kd-cycle li::before { content: counter(c, decimal-leading-zero); display: block; font-size: 11px; font-weight: 700; color: var(--accent); letter-spacing: .04em; }
.kd-cycle li + li { margin-left: 18px; } .kd-cycle li + li::after { content: ""; position: absolute; left: -18px; top: 50%; width: 18px; border-top: 2px solid #c3cad6; }
@media (max-width: 1000px) { .intro-grid { grid-template-columns: 1fr; gap: 40px; } .intro-grid > .head { max-width: 760px; } .kdiag { width: 100%; max-width: 640px; margin: 0 auto; } }
@media (max-width: 480px) { .ob-node span { display: none; } .ob-node .org-ic { width: 34%; height: 34%; } .ob-tag { padding: 3px 8px; } }
@media (max-width: 480px) { .kd-targets { grid-template-columns: 1fr; } .kd-core { flex-direction: column; align-items: flex-start; gap: 10px; } .kd-core div { border-left: 0; padding-left: 0; } .kd-cycle li + li { margin-left: 10px; } .kd-cycle li + li::after { left: -10px; width: 10px; } }
/* 상호작용: 과하지 않은 움직임 */
.btn { transition: transform .15s ease, box-shadow .15s ease, background .15s ease, filter .15s ease; }
.btn:hover { transform: translateY(-1px); box-shadow: 0 8px 18px rgba(30, 63, 143, .22); } .btn.ghost:hover { box-shadow: 0 6px 16px rgba(0,0,0,.08); } .btn:active { transform: translateY(0); box-shadow: none; }
.tab { transition: background .15s ease, color .15s ease, transform .15s ease; } .tab:hover { transform: translateY(-1px); }
.li { transition: background .15s ease; } a.card { transition: transform .2s ease, box-shadow .2s ease; } a.card:hover { transform: translateY(-3px); box-shadow: 0 14px 32px rgba(0,0,0,.08); }
.more::after { display: inline-block; white-space: pre; transition: transform .15s ease; } .more:hover::after { transform: translateX(3px); }
.util .ico { transition: background .15s ease, transform .15s ease; } .util .ico:hover { transform: scale(1.06); }
.vid-play .play { transition: transform .2s ease; } .vid-play:hover .play { transform: scale(1.08); }
.cover { margin: 0 0 28px; } .cover-src { margin-top: 8px; font-size: 13px; color: var(--muted); text-align: right; } .cover img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 20px; display: block; background: var(--bg2); }
.li-thumb { display: block; width: 128px; aspect-ratio: 16 / 10; border-radius: 12px; overflow: hidden; background: var(--bg2); flex: 0 0 auto; } .li-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.li.li-ev { grid-template-columns: auto 1fr auto; }
.li-thumb-ph { display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #1E3F8F, #3A5BA8); color: #fff; font-size: 12px; font-weight: 700; text-align: center; padding: 6px; }
@media (max-width: 640px) { .li.li-ev { grid-template-columns: 1fr; } .li-thumb { width: 100%; } }
.card-thumb { display: block; margin: -32px -28px 4px; aspect-ratio: 16 / 9; overflow: hidden; border-radius: 20px 20px 0 0; background: var(--bg2); } .card-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.art { margin-top: 32px; font-size: 17px; line-height: 1.85; }
.art > p { margin: 0 0 16px; }
.art-lead { font-size: 19px; line-height: 1.7; color: var(--fg); margin: 0 0 28px !important; }
details.li:hover, details.li[open], details.li summary:focus, details.li summary:active, .li:focus, .li:active { background: transparent; outline: none; } details.li summary:focus-visible, .li:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }   /* 공지 목록: 마우스를 올려도 회색 바탕 없음(2026. 12. 9.) */
details.li .body.art, details.li .body.art p, details.li .body.art li, details.li .body.art dd, details.li .body.art dt, details.li .body.art .art-lead, details.li .body.art .art-note, details.li .body.art .art-sum, details.li .body.art figcaption, details.li .body.art td, details.li .body.art th { font-size: 15px !important; }   /* 펼친 본문 글자 크기 한결같이 */
details.li .body.art .art-lead { color: var(--muted); margin: 0 0 10px !important; line-height: 1.7; } details.li .body.art .art-h { font-size: 17px !important; }
.art-h { font-size: 22px; font-weight: 700; letter-spacing: -0.01em; margin: 40px 0 14px; padding-left: 14px; border-left: 4px solid var(--accent); line-height: 1.3; }
.art-h:first-child { margin-top: 0; }
.art-kv { display: grid; grid-template-columns: 110px 1fr; gap: 10px 18px; margin: 0 0 24px; padding: 22px 26px; background: var(--bg2); border-radius: 18px; }
.art-kv dt { color: var(--muted); font-size: 15px; font-weight: 600; } .art-kv dd { margin: 0; }
.art-ul { list-style: none; padding: 0; margin: 0 0 24px; display: flex; flex-direction: column; gap: 10px; }
.art-ul li { position: relative; padding-left: 20px; }
.art-ul li::before { content: ""; position: absolute; left: 0; top: .72em; width: 8px; height: 8px; border-radius: 50%; background: var(--accent); }
ol.art-ul { counter-reset: n; } ol.art-ul li::before { content: counter(n); counter-increment: n; width: auto; height: auto; top: 0; background: none; color: var(--accent); font-weight: 700; font-size: 15px; }
.art-sum { background: var(--bg2); border-radius: 18px; padding: 22px 26px; margin: 0 0 28px; }
.art-sum .k { display: block; font-size: 13px; font-weight: 600; color: var(--muted); margin-bottom: 10px; }
.art-k { margin: 16px 0 6px; font-size: 14px; font-weight: 600; color: var(--muted); }
.art-sum .art-ul { margin: 0; gap: 8px; }
.art-fig { margin: 28px 0; } .art-fig img { max-width: 100%; width: auto; height: auto; border-radius: 18px; display: block; margin: 0 auto; }
@media (min-width: 1240px) { .wrap.narrow .art > .art-fig { margin-left: -100px; margin-right: -100px; } .wrap.narrow .body.art > .art-fig { margin-left: 0; margin-right: 0; } }
.art-fig figcaption { margin-top: 10px; font-size: 14px; color: var(--muted); text-align: center; }
.art-tbl { margin: 0 0 24px; }
.art-quote { margin: 28px 0; padding: 18px 24px; border-left: 4px solid var(--accent); background: var(--bg2); border-radius: 0 16px 16px 0; font-size: 17px; line-height: 1.7; }
.art-quote cite { display: block; margin-top: 8px; font-style: normal; font-size: 14px; color: var(--muted); }
.art-note { margin: 28px 0 0; padding: 16px 20px; border-radius: 14px; background: var(--bg2); font-size: 14px; line-height: 1.8; color: var(--muted); }
.art-btn { display: inline-flex; align-items: center; height: 44px; padding: 0 22px; border-radius: 999px; background: var(--accent); color: #fff !important; font-weight: 600; font-size: 15px; text-decoration: none !important; }
.art-btn:hover { filter: brightness(.92); }
.art .ph, .ed .ph { color: #b26a00; }
@media (max-width: 640px) { .art-kv { grid-template-columns: 1fr; gap: 4px 0; } .art-kv dt { margin-top: 8px; } .art-kv dt:first-child { margin-top: 0; } .art { font-size: 16px; } .art-lead { font-size: 17px; } }
.post { margin-top: 28px; font-size: 17px; line-height: 1.85; } .post p { margin: 0 0 14px; } .post ul, .post ol { margin: 0 0 14px; padding-left: 22px; } .post li { margin: 4px 0; } .post h3 { margin: 24px 0 8px; } .post img { max-width: 100%; border-radius: 16px; margin: 8px 0; } .post table { border-collapse: collapse; width: 100%; } .post td, .post th { border-bottom: 1px solid var(--line); padding: 8px 10px; text-align: left; }
.kv { display: grid; grid-template-columns: 96px 1fr; gap: 10px 16px; margin: 0; } .kv dt { color: var(--muted); font-size: 15px; } .kv dd { margin: 0; }
[data-ev-empty][hidden] { display: none; }
.chipgrp { display: flex; flex-direction: column; gap: 8px; padding-top: 10px; border-top: 1px solid var(--line); }
.chipgrp:first-child { border-top: 0; padding-top: 0; }
.chipgrp .gk { font-size: 13px; font-weight: 600; color: var(--muted); }
.chip { display: inline-flex; align-items: center; height: 36px; padding: 0 14px; border-radius: 999px; background: var(--bg2); font-size: 14px; color: var(--fg); }
.sec.alt .chip { background: var(--bg); }
.chip.sel { display: inline-flex; gap: 8px; cursor: pointer; }
.chip.sel input { width: 16px; height: 16px; } .chip.sel a { color: inherit; text-decoration: none; } .chip.sel a:hover { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; } .chip.sel .ext { font-size: 11px; margin-left: 3px; color: var(--muted); } .chip.sel a:hover .ext { color: var(--accent); }
.chip.sel small { font-size: 11px; color: var(--soon); background: var(--soon-bg); border-radius: 999px; padding: 1px 7px; }
.done { background: var(--ok-bg); color: var(--ok); border-radius: 16px; padding: 20px; font-size: 15px; display: none; }
.done[data-show="1"] { display: block; }
.done code { font-weight: 700; }
/* footer */
.ftr { background: #1d1d1f; color: #d2d2d7; padding-block: 48px 40px; font-size: 14px; }
:root[data-theme="dark"] .ftr, .ftr { color: #d2d2d7; }
.ftr .wrap { display: flex; flex-direction: column; gap: 28px; }
.ftr .cols { display: grid; grid-template-columns: 1.6fr 1fr 1fr; gap: 32px; }
@media (max-width: 760px) { .ftr .cols { grid-template-columns: 1fr; } }
.ftr .col { display: flex; flex-direction: column; gap: 8px; }
.ftr strong { color: #ffffff; font-size: 15px; }
.ftr a { color: #d2d2d7; }
.ftr .copy { display: inline-flex; align-items: center; gap: 8px; }
.ftr .copy button { height: 28px; padding: 0 10px; border-radius: 999px; border: 1px solid #424245; background: transparent; color: #d2d2d7; font-size: 12px; }
.ftr .bot { display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; border-top: 1px solid #424245; padding-top: 20px; color: #a1a1a6; font-size: 13px; }
.empty { background: var(--bg2); border-radius: 20px; padding: 40px 24px; text-align: center; color: var(--muted); }
.sec.alt .empty { background: var(--bg); }
.kv { display: grid; grid-template-columns: 140px 1fr; gap: 10px 20px; font-size: 15px; }
.kv dt { color: var(--muted); }
.kv dd { margin: 0; }
@media (max-width: 520px) { .kv { grid-template-columns: 1fr; } }
.stages { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 8px; }
.stage { border-radius: 14px; background: var(--bg2); padding: 12px 10px 14px; font-size: 14px; font-weight: 600; text-align: center; color: var(--muted); display: flex; flex-direction: column; gap: 4px; align-items: center; opacity: .55; }
.stage .no { font-size: 12px; font-weight: 700; letter-spacing: .04em; }
.stage.on { opacity: 1; }
.stage.s1.on { background: var(--s1-bg); color: var(--s1); } .stage.s2.on { background: var(--s2-bg); color: var(--s2); } .stage.s3.on { background: var(--s3-bg); color: var(--s3); }
.stage.s4.on { background: var(--s4-bg); color: var(--s4); } .stage.s5.on { background: var(--s5-bg); color: var(--s5); } .stage.s6.on { background: var(--s6-bg); color: var(--s6); }
.stbar { display: grid; grid-template-columns: repeat(6, 1fr); gap: 3px; margin-top: 10px; }
.stbar span { height: 5px; border-radius: 3px; background: var(--line); opacity: .5; }
.stbar span.on { opacity: 1; } .stbar .s1.on { background: var(--s1); } .stbar .s2.on { background: var(--s2); } .stbar .s3.on { background: var(--s3); } .stbar .s4.on { background: var(--s4); } .stbar .s5.on { background: var(--s5); } .stbar .s6.on { background: var(--s6); }
.flow { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; }
.flow-step { display: flex; flex-direction: column; gap: 12px; min-width: 0; }
.fs-head { position: relative; height: 72px; padding: 12px 22px 12px 18px; display: flex; flex-direction: column; justify-content: center; gap: 2px; clip-path: polygon(0 0, calc(100% - 14px) 0, 100% 50%, calc(100% - 14px) 100%, 0 100%, 12px 50%); }
.flow-step:first-child .fs-head { clip-path: polygon(0 0, calc(100% - 14px) 0, 100% 50%, calc(100% - 14px) 100%, 0 100%); border-radius: 14px 0 0 14px; }
.fs-head .no { font-size: 12px; font-weight: 700; letter-spacing: .06em; opacity: .8; } .fs-head .lb { font-size: 16px; font-weight: 700; line-height: 1.25; }
.flow-step.s1 .fs-head { background: var(--s1-bg); color: var(--s1); } .flow-step.s2 .fs-head { background: var(--s2-bg); color: var(--s2); } .flow-step.s3 .fs-head { background: var(--s3-bg); color: var(--s3); }
.flow-step.s4 .fs-head { background: var(--s4-bg); color: var(--s4); } .flow-step.s5 .fs-head { background: var(--s5-bg); color: var(--s5); } .flow-step.s6 .fs-head { background: var(--s6-bg); color: var(--s6); }
.fs-list { display: flex; flex-direction: column; gap: 6px; padding: 0 4px; }
.fs-list .chip { height: auto; min-height: 34px; padding: 6px 12px; font-size: 14px; justify-content: flex-start; background: var(--bg); }
.fs-list .chip.src-manual { font-weight: 700; color: var(--fg); }
.flow-step.s1 .chip.src-manual { color: var(--s1); } .flow-step.s2 .chip.src-manual { color: var(--s2); } .flow-step.s3 .chip.src-manual { color: var(--s3); } .flow-step.s4 .chip.src-manual { color: var(--s4); } .flow-step.s5 .chip.src-manual { color: var(--s5); } .flow-step.s6 .chip.src-manual { color: var(--s6); }
.fs-list .chip.muted { color: var(--muted); font-weight: 400; }
@media (max-width: 1000px) { .flow { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 640px) { .flow { grid-template-columns: repeat(2, minmax(0, 1fr)); } .fs-head { height: 64px; padding-left: 14px; } .fs-head .lb { font-size: 15px; } }
@media (max-width: 760px) { .stages { grid-template-columns: repeat(3, minmax(0, 1fr)); } .stage { padding: 12px 6px; font-size: 13px; } }
@media (max-width: 400px) { .stages { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.cta { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px; }
.cta .acts { display: flex; gap: 12px 24px; flex-wrap: wrap; justify-content: center; align-items: center; }
.vs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
@media (max-width: 640px) { .vs { grid-template-columns: 1fr; } }
.note { font-size: 13px; color: var(--muted); }
.mkt-notice { margin: 20px auto 0; max-width: 980px; display: flex; justify-content: center; flex-wrap: wrap; align-items: center; gap: 6px 12px; padding: 14px 18px; border-radius: 14px; background: color-mix(in srgb, var(--accent, #1E3F8F) 7%, transparent); border: 1px solid color-mix(in srgb, var(--accent, #1E3F8F) 22%, transparent); font-size: 14px; line-height: 1.6; text-align: left; }
.mkt-notice > b { color: var(--accent, #1E3F8F); }
.mkt-notice .mkt-acts { display: inline-flex; gap: 14px; flex-wrap: wrap; }
.mkt-notice .mkt-acts a { font-weight: 600; color: var(--accent, #1E3F8F); text-decoration: underline; text-underline-offset: 3px; }
br.d { display: none; }
@media (min-width: 761px) { br.d { display: inline; } }
"""

JS = r"""
(function(){
  var qs=function(s,r){return (r||document).querySelector(s)}, qsa=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
  // mobile nav
  var b=qs('.burger'), m=qs('.mnav');
  if(b&&m){ var setM=function(o){ m.setAttribute('data-open',o?'1':'0'); b.setAttribute('aria-expanded',String(o)); b.setAttribute('aria-label',document.documentElement.lang==='en'?(o?'Close menu':'Open menu'):(o?'메뉴 닫기':'메뉴 열기')); document.documentElement.classList.toggle('mnav-lock',o); document.body.classList.toggle('mnav-on',o); };
    b.addEventListener('click',function(){ setM(m.getAttribute('data-open')!=='1'); });
    m.addEventListener('click',function(e){ if(e.target.closest('a')) setM(false); });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&m.getAttribute('data-open')==='1'){ setM(false); b.focus(); } });
    window.addEventListener('resize',function(){ if(window.innerWidth>860&&m.getAttribute('data-open')==='1') setM(false); }); }
  // generic tab filters: [data-tabs] buttons filter [data-items] children by data-key
  qsa('[data-tabs]').forEach(function(bar){
    var target=qs('[data-items="'+bar.getAttribute('data-tabs')+'"]'); if(!target) return;
    var count=qs('[data-count="'+bar.getAttribute('data-tabs')+'"]');
    function apply(key){
      var n=0; qsa('[data-key]',target).forEach(function(el){ var on=(key==='all'||el.getAttribute('data-key')===key); el.hidden=!on; if(on&&!el.hasAttribute('data-grp'))n++; });
      qsa('.tab',bar).forEach(function(t){ t.setAttribute('aria-pressed',String(t.getAttribute('data-val')===key)); });
      if(count) count.textContent=n+'개';
    }
    qsa('.tab',bar).forEach(function(t){ t.addEventListener('click',function(){ apply(t.getAttribute('data-val')); }); });
    // 처음 열면 항상 "전체". 주소 뒤에 #분류 가 붙어 있을 때만 그 분류로(전체 메뉴의 하위 항목). 지난번 선택은 기억하지 않음(사무국 결정 2026-11-03)
    var init='all';
    var h=''; try{ h=decodeURIComponent(location.hash.replace('#','')); }catch(e){ h=location.hash.replace('#',''); }
    if(h && qs('.tab[data-val="'+h+'"]',bar)) init=h;
    apply(init);
    // 같은 페이지에서 메뉴의 하위 항목(#분류)을 눌러도 그 분류로 바꾸고 목록으로 내려간다 (2026-12-29: 서비스 페이지에서 메뉴가 안 눌리는 것처럼 보이던 문제)
    window.addEventListener('hashchange',function(){ var k=''; try{ k=decodeURIComponent(location.hash.replace('#','')); }catch(e){ k=location.hash.replace('#',''); }
      if(k && qs('.tab[data-val="'+k+'"]',bar)){ apply(k); var y=bar.getBoundingClientRect().top+window.pageYOffset-110; window.scrollTo({top:Math.max(0,y),behavior:'smooth'}); } });
  });
  // 보도자료 출처 탭(뉴스레터): 전체 · 한림대학교(기본) · 한국대학신문 · 교수신문 · 주요 언론 (2026-12-07, 12-21 유은님 지시)
  (function(){
    var bar=qs('[data-press-tabs]'); if(!bar) return;
    var list=qs('[data-press="list"]'), cnt=qs('[data-press-count]'), cur='hallym';
    var h=location.hash.replace('#',''); if(qs('.tab[data-val="'+h+'"]',bar)) cur=h;
    function apply(){
      var n={all:0,hallym:0,unn:0,kyosu:0,major:0}, shown=0;
      qsa('[data-src]',list).forEach(function(el){ var k=el.getAttribute('data-src'); n[k]=(n[k]||0)+1; n.all++; var on=(cur==='all'||k===cur); el.hidden=!on; if(on) shown++; });
      qsa('.tab',bar).forEach(function(t){ var v=t.getAttribute('data-val'); t.setAttribute('aria-pressed',String(v===cur)); var c=qs('[data-n]',t); if(c) c.textContent=n[v]||0; });
      if(cnt) cnt.textContent=shown+'건';
    }
    qsa('.tab',bar).forEach(function(t){ t.addEventListener('click',function(){ cur=t.getAttribute('data-val'); apply(); }); });
    window.KELI_pressFilter=apply; apply();
  })();
  // KELI 앱(PWA): 서비스 워커 등록 · 앱 창 표시 · 설치 안내 (2026-12-11)
  (function(){
    var std=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true||/[?&]app=1/.test(location.search)||document.referrer.indexOf('android-app://')===0;
    if(std){ document.documentElement.classList.add('app'); try{ sessionStorage.setItem('keli-app','1'); }catch(e){} }
    else { try{ if(sessionStorage.getItem('keli-app')) document.documentElement.classList.add('app'); }catch(e){} }
    if('serviceWorker' in navigator && location.protocol==='https:' && !/admin\.html/.test(location.pathname)){
      window.addEventListener('load',function(){ navigator.serviceWorker.register('/sw.js').catch(function(){}); });
    }
    var mb=qs('[data-app-menu]'); if(mb) mb.addEventListener('click',function(){ var b=qs('.burger'); if(b) b.click(); });
    var deferred=null, bn=qs('.appbn'), en=document.documentElement.lang==='en';
    var ua=navigator.userAgent||'', ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1), mobile=ios||/Android|Mobile/.test(ua);
    function dismissed(){ try{ var t=+localStorage.getItem('keli-appbn-x')||0; return Date.now()-t<30*864e5; }catch(e){ return false; } }
    function show(msg){ if(!bn||std||dismissed()||!mobile) return; if(msg){ var m=qs('[data-appbn-msg]',bn); if(m) m.textContent=msg; } bn.hidden=false; }
    window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); deferred=e; show(); qsa('[data-app-install]').forEach(function(b){ b.hidden=false; }); });
    window.addEventListener('appinstalled',function(){ if(bn) bn.hidden=true; try{ localStorage.setItem('keli-appbn-x',String(Date.now())); }catch(e){} });
    if(ios && !std){ show(en?'Share → "Add to Home Screen"':'공유 → 「홈 화면에 추가」'); qsa('.appbn [data-app-install]').forEach(function(b){ b.textContent=en?'How':'방법'; }); }
    qsa('[data-app-install]').forEach(function(b){ b.addEventListener('click',function(){ if(deferred){ deferred.prompt(); deferred.userChoice.finally(function(){ deferred=null; }); } else { var g=qs(ios?'#app-ios':'#app-android'); if(g) g.scrollIntoView({behavior:'smooth',block:'center'}); else location.href='app.html'+(ios?'#app-ios':'#app-android'); } }); });
    var x=qs('[data-appbn-close]'); if(x) x.addEventListener('click',function(){ bn.hidden=true; try{ localStorage.setItem('keli-appbn-x',String(Date.now())); }catch(e){} });
    var st=qs('[data-app-state]'); if(st&&std){ st.hidden=false; qsa('main [data-app-install]').forEach(function(b){ b.hidden=true; }); }
  })();
  // 새 소식 알림함: assets/feed.json(공지·행사·보도자료·인사이트·영상 최신 30건) → 안 본 글 수를 종과 소식 탭에 표시 (2026-12-11 유은님 지시)
  //   처음 방문한 기기는 지금 있는 글을 모두 본 것으로 치고, 그 뒤에 올라온 글만 새 글로 센다. 앱(Capacitor)에 Firebase가 연결되어 있으면 휴대폰 푸시 알림도 켤 수 있다.
  (function(){
    var bell=qs('[data-bell]'); if(!bell||location.protocol==='file:') return;
    var en=document.documentElement.lang==='en', SK='keli-seen', items=[], panel=null;
    function seen(){ try{ return JSON.parse(localStorage.getItem(SK)||'null'); }catch(e){ return null; } }
    function save(a){ try{ localStorage.setItem(SK,JSON.stringify(a.slice(-400))); }catch(e){} }
    function esc(t){ return String(t||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function unseen(){ var s=seen()||[]; return items.filter(function(it){ return s.indexOf(it.k)<0; }); }
    function badge(){ var n=unseen().length, b=qs('[data-bell-n]',bell); if(b){ b.hidden=!n; b.textContent=n>9?'9+':String(n); } bell.setAttribute('aria-label',(en?'News alerts':'새 소식 알림')+(n?(en?' ('+n+' new)':' (새 글 '+n+'건)'):'')); qsa('[data-bell-dot]').forEach(function(d){ d.hidden=!n; }); }
    var Cap=window.Capacitor, FM=Cap&&Cap.isPluginAvailable&&Cap.isPluginAvailable('FirebaseMessaging')?Cap.Plugins.FirebaseMessaging:null;
    function pushOn(){ try{ return localStorage.getItem('keli-push')==='1'; }catch(e){ return false; } }
    function setPush(on){ if(!FM) return Promise.resolve(false);
      var p=on ? FM.requestPermissions().then(function(r){ if(r.receive!=='granted') throw 0; return FM.subscribeToTopic({topic:'keli-news'}); }) : FM.unsubscribeFromTopic({topic:'keli-news'});
      return p.then(function(){ try{ localStorage.setItem('keli-push',on?'1':'0'); }catch(e){} return true; }).catch(function(){ return false; }); }
    if(FM){ try{ FM.addListener('notificationActionPerformed',function(ev){ var d=(ev&&ev.notification&&ev.notification.data)||{}; if(d.url) location.href=d.url; }); }catch(e){} }
    function foot(){
      if(FM) return '<span>'+(en?'Phone notifications for new posts':'새 글이 올라오면 휴대폰으로 알림')+'</span><button type="button" data-push aria-pressed="'+pushOn()+'">'+(pushOn()?(en?'On':'켜짐'):(en?'Turn on':'알림 켜기'))+'</button>';
      if(document.documentElement.classList.contains('app')) return '<span>'+(en?'New posts show a red dot here and on the News tab.':'새 글은 여기와 소식 탭에 빨간 점으로 표시돼요')+'</span>';
      return '<span>'+(en?'Install the KELI app to see new posts at a glance':'KELI 앱을 설치하면 새 글을 바로 확인할 수 있어요')+'</span><a href="app.html">'+(en?'Install':'앱 설치')+'</a>';
    }
    function render(newKeys){
      if(!panel){ panel=document.createElement('div'); panel.className='bellp'; panel.hidden=true; panel.setAttribute('role','dialog'); panel.setAttribute('aria-label',en?'New posts':'새 소식'); document.body.appendChild(panel);
        document.addEventListener('click',function(e){ if(!panel.hidden&&!panel.contains(e.target)&&!bell.contains(e.target)) close(); });
        document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!panel.hidden){ close(); bell.focus(); } }); }
      panel.innerHTML='<div class="bellp-h"><strong>'+(en?'New posts':'새 소식')+'</strong><button type="button" data-bell-x>'+(en?'Close':'닫기')+'</button></div><div class="bellp-l">'+
        (items.length?items.map(function(it){ return '<a href="'+esc(it.href)+'"'+(it.ext?' target="_blank" rel="noopener"':'')+(newKeys.indexOf(it.k)>-1?' class="new"':'')+'><span class="k">'+esc(it.kind)+'</span><span><span class="t">'+esc(it.title)+'</span><span class="d">'+esc(it.date)+'</span></span></a>'; }).join(''):'<p class="muted" style="padding:16px">'+(en?'No posts yet.':'아직 글이 없습니다.')+'</p>')+
        '</div><div class="bellp-f">'+foot()+'</div>';
      qs('[data-bell-x]',panel).addEventListener('click',close);
      var pb=qs('[data-push]',panel); if(pb) pb.addEventListener('click',function(){ var want=!pushOn(); pb.disabled=true; setPush(want).then(function(ok){ pb.disabled=false; if(!ok&&want){ pb.textContent=en?'Not allowed':'알림이 허용되지 않음'; return; } pb.setAttribute('aria-pressed',String(pushOn())); pb.textContent=pushOn()?(en?'On':'켜짐'):(en?'Turn on':'알림 켜기'); }); });
    }
    function open(){ var nk=unseen().map(function(it){ return it.k; }); render(nk); panel.hidden=false; bell.setAttribute('aria-expanded','true'); save((seen()||[]).concat(nk)); badge(); }
    function close(){ if(panel) panel.hidden=true; bell.setAttribute('aria-expanded','false'); }
    bell.addEventListener('click',function(e){ e.stopPropagation(); if(panel&&!panel.hidden) close(); else open(); });
    fetch('assets/feed.json',{cache:'no-store'}).then(function(r){ return r.ok?r.json():null; }).then(function(d){
      if(!d||!d.items) return; items=d.items; bell.hidden=false;
      if(seen()===null) save(items.map(function(it){ return it.k; }));   // 처음 온 기기: 지금 글은 본 것으로
      badge();
      if(/[?&]alerts=1/.test(location.search)) open();
    }).catch(function(){});
  })();
  // forms (demo: validate, show receipt)
  function validate(f){ var ok=true; qsa('.field',f).forEach(function(fd){ var inp=qs('input,select,textarea',fd); if(!inp) return; var bad=false; if(inp.required && !inp.value.trim()) bad=true; if(inp.type==='email' && inp.value && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(inp.value)) bad=true; fd.classList.toggle('err',bad); if(bad) ok=false; }); var ag=qs('input[type=checkbox][required]',f); if(ag&&!ag.checked){ ok=false; ag.focus(); } return ok; }
  qsa('form[data-demo]').forEach(function(f){
    f.addEventListener('submit',function(e){ e.preventDefault(); if(!validate(f)) return; var d=qs('.done',f); var id=f.getAttribute('data-demo').toUpperCase()+'-'+new Date().toISOString().slice(0,10).replace(/-/g,'')+'-'+String(Math.floor(Math.random()*900)+100); if(d){ var c=qs('code',d); if(c) c.textContent=id; d.setAttribute('data-show','1'); d.scrollIntoView({block:'nearest'}); } var sub=qs('button[type=submit]',f); if(sub){ sub.disabled=true; sub.textContent='접수되었습니다'; } });
  });
  // 도입·참여 문의: 관리자 서버(/api/contact)로 보냄 → 사무국 메일(contact@keliedu.org) 전달 + 관리자 문의함 보관. 서버가 안 되면 메일 앱으로 넘김
  qsa('form[data-inquiry]').forEach(function(f){
    f.addEventListener('submit',function(e){ e.preventDefault(); if(!validate(f)) return;
      var sub=qs('button[type=submit]',f), done=qs('.done',f), fail=qs('.fail',f); if(fail){ fail.hidden=true; fail.textContent=''; }
      function val(n){ var el=f.elements[n]; return el?String(el.value||'').trim():''; }
      var sv=qsa('input[name="services"]:checked',f).map(function(c){ return c.value; });
      var data={ type: val('type'), org: val('org'), name: val('name'), email: val('email'), tel: val('tel'), services: sv, course: val('course'), body: val('body'), hp: val('hp'), page: location.pathname, lang: document.documentElement.lang||'ko' };
      function mailto(){ var t=['참여 유형: '+(qs('#f-type option:checked',f)||{}).textContent,'기관명: '+data.org,'담당자: '+data.name,'이메일: '+data.email,'연락처: '+(data.tel||'-'),'관심 서비스: '+(sv.join(', ')||'-'),'적용 교과목: '+(data.course||'-'),'','문의 내용:',data.body||'-'].join('\n'); location.href='mailto:contact@keliedu.org?subject='+encodeURIComponent('[서비스 도입 문의] '+data.org+' · '+data.name)+'&body='+encodeURIComponent(t); }
      function bad(msg){ if(sub){ sub.disabled=false; sub.textContent='문의 보내기'; } if(fail){ fail.hidden=false; fail.innerHTML=msg; } }
      if(!window.KELI_API){ mailto(); return; }
      if(sub){ sub.disabled=true; sub.textContent='보내는 중…'; }
      fetch(window.KELI_API+'/api/contact',{ method:'POST', headers:{'Content-Type':'text/plain'}, body: JSON.stringify(data) }).then(function(r){ return r.json().catch(function(){ return {}; }).then(function(j){ return {ok:r.ok, st:r.status, j:j}; }); }).then(function(x){
        if(x.st===404||x.st===401){ if(sub){ sub.disabled=false; sub.textContent='문의 보내기'; } mailto(); return; }   // 서버가 아직 옛 코드 → 메일 앱으로
        if(!x.ok||!x.j.ok){ bad((x.j&&x.j.error?x.j.error:'보내지 못했습니다.')+' <span>아래 주소로 직접 보내 주셔도 됩니다:</span> <a href="mailto:contact@keliedu.org">contact@keliedu.org</a>'); return; }
        if(done){ var c=qs('code',done); if(c) c.textContent=x.j.ref; done.setAttribute('data-show','1'); done.scrollIntoView({block:'nearest'}); }
        if(sub) sub.textContent='접수되었습니다';
        try{ if(navigator.sendBeacon) navigator.sendBeacon(window.KELI_API+'/api/hit', new Blob([JSON.stringify({t:'click',p:location.pathname,x:'inquiry:sent'})],{type:'text/plain'})); }catch(e){}
      }).catch(function(){ bad('<span>네트워크 문제로 보내지 못했습니다.</span> <a href="#" data-mailto>메일 앱으로 보내기</a> <span>또는 이 주소로 보내 주세요:</span> contact@keliedu.org'); var a=qs('[data-mailto]',f); if(a) a.addEventListener('click',function(ev){ ev.preventDefault(); mailto(); }); });
    });
  });
  // prefill service from ?service= or #svc=
  var p=new URLSearchParams(location.search); var svc=p.get('service');
  function nrm(t){ return String(t||'').toLowerCase().replace(/[^a-z0-9가-힣]/g,''); }
  if(svc){ var ns=nrm(svc); qsa('input[name="services"]').forEach(function(c){ if(c.value===svc||nrm(c.value).indexOf(ns)===0) c.checked=true; }); }
  // copy buttons
  qsa('[data-copy]').forEach(function(btn){ btn.addEventListener('click',function(){ var t=btn.getAttribute('data-copy'); var EN=document.documentElement.lang==='en'; function ok(){ btn.textContent=EN?'Copied':'복사됨'; setTimeout(function(){btn.textContent=EN?'Copy':'복사';},1500);} if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(t).then(ok,function(){ fallback(); }); } else fallback(); function fallback(){ var s=document.createElement('textarea'); s.value=t; document.body.appendChild(s); s.select(); try{document.execCommand('copy'); ok();}catch(e){} document.body.removeChild(s);} }); });
  // stats: admin-entered numbers (assets/stats.json) + live course count (assets/stats.live.json) + count-up
  (function(){
    if(!qsa('[data-stat]').length) return;
    function fmt(n){ return Number(n).toLocaleString('ko-KR'); }
    function setStat(k,v){ qsa('[data-stat="'+k+'"]').forEach(function(e){ if(e.hasAttribute('data-count')) e.setAttribute('data-count',String(v)); else e.textContent=(typeof v==='number')?fmt(v):String(v); }); }
    function countUp(){
      var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      qsa('[data-count]').forEach(function(el){
        var to=parseInt(el.getAttribute('data-count'),10)||0;
        if(reduce||!('IntersectionObserver' in window)){ el.textContent=fmt(to); return; }
        el.textContent='0';
        var io=new IntersectionObserver(function(en){ if(!en[0].isIntersecting) return; io.disconnect();
          var t0=null, dur=1400;
          function step(ts){ if(!t0) t0=ts; var p=Math.min(1,(ts-t0)/dur), e=1-Math.pow(1-p,3); el.textContent=fmt(Math.round(to*e)); if(p<1) requestAnimationFrame(step); }
          requestAnimationFrame(step); },{threshold:0.35});
        io.observe(el);
      });
    }
    function load(u){ return fetch(u,{cache:'no-store'}).then(function(r){ if(!r.ok) throw new Error(u); return r.json(); }); }
    var manual=null;
    if(location.protocol==='file:'){ countUp(); return; }   // zip을 로컬에서 열었을 때는 내장값으로
    load('assets/stats.json').then(function(s){ manual=s;
      if(s.services!=null) setStat('services',s.services);
      if(s.universities!=null) setStat('universities',s.universities);
      if(s.companies!=null) setStat('companies',s.companies);
      if(s.universities!=null&&s.companies!=null) setStat('partners',Number(s.universities)+Number(s.companies));
      if(s.courses!=null&&s.courses!==''){ setStat('courses',s.courses); setStat('courses_note','사무국 입력값'); }
    }).catch(function(){}).then(function(){ return load('assets/stats.live.json'); }).then(function(l){
      if(l&&l.courses){ setStat('courses_live',l.courses); setStat('courses_date',l.fetched_at||''); if(!(manual&&manual.courses!=null&&manual.courses!=='')){ setStat('courses',l.courses); setStat('courses_note','한림 AI 교육 포털 '+(l.fetched_at||'')+' 기준'); } }
    }).catch(function(){}).then(function(){ return load('assets/services.live.json'); }).then(function(v){
      if(v&&v.count&&!(manual&&manual.services!=null&&manual.services!=='')){ var _it=hid('services', v.items||[]), _ex=window.KELI_SVC_EXTRA||[0,0], _n=_it.length+_ex[0], _l=_it.filter(function(i){ return i.status==='live'; }).length+_ex[1]; setStat('services',_n); setStat('services_note','운영 중 '+_l+' · 오픈 예정 '+(_n-_l)+' · 포털 '+String(v.fetched_at||'').replace(/ /g,'\u00a0')+' 기준'); }
    }).catch(function(){}).then(countUp);
  })();
  // 관리자가 숨긴 자동 연동 글(content/hidden.json → window.KELI_HIDDEN)은 다시 그릴 때도 뺀다
  function hid(kind, items){ var h=((window.KELI_HIDDEN||{})[kind])||[]; return items.filter(function(it){ return h.indexOf(String(it.id))<0; }); }
  // 관심 서비스 이름 → Marketplace 설명 페이지(새 창). 체크 상자는 그대로 선택용
  function svcName(n){ var k=String(n||'').toLowerCase().replace(/[^0-9a-z가-힣]/g,''), L=window.KELI_SVC_LINKS||[], h='';
    for(var i=0;i<L.length;i++){ if(L[i][0]&&(k===L[i][0]||k.indexOf(L[i][0])===0)){ h='service-'+L[i][1]+'.html'; break; } }
    return h?'<a href="'+h+'" target="_blank" rel="noopener" title="'+esc(n)+' 서비스 설명 보기(새 창)">'+esc(n)+'<span aria-hidden="true" class="ext">↗</span></a>':esc(n); }
  // 관심 서비스 체크 목록: 포털 피드(assets/services.live.json)로 다시 그림 (체크 상태 유지)
  (function(){
    var box=qs('#svc-opts'); if(!box||location.protocol==='file:') return;
    fetch('assets/services.live.json',{cache:'no-store'}).then(function(r){ return r.ok?r.json():null; }).then(function(d){
      if(!d||!d.items||!d.items.length) return; var items=hid('services', d.items); var cats=d.categories||[];
      var checked={}; qsa('input[name=services]:checked', box).forEach(function(i){ checked[i.value]=1; });
      var html=''; cats.forEach(function(c){ var its=items.filter(function(i){ return i.category===c; }); if(!its.length) return;
        html+='<div class="chipgrp"><span class="gk">'+esc(c)+'</span><div class="chips">'+its.map(function(i){ return '<label class="chip sel"><input type="checkbox" name="services" value="'+esc(i.name)+'"'+(checked[i.name]?' checked':'')+'> '+svcName(i.name)+(i.status==='coming_soon'?' <small>오픈 예정</small>':'')+'</label>'; }).join('')+'</div></div>'; });
      if(html){ box.innerHTML=html; var src=qs('#svc-src'); if(src&&d.fetched_at) src.textContent='목록은 한림 AI 교육 포털(ai.hallym.ac.kr/hallym-ai)에서 매일 자동으로 가져옵니다 · '+d.fetched_at+' 기준.'; }
    }).catch(function(){});
  })();
  // events feed: AI교육확산센터 [KELI] 글 (assets/events.live.json) → [data-events] 다시 그리기
  (function(){
    var boxes=qsa('[data-events]'); if(!boxes.length||location.protocol==='file:') return;
    function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function status(it){ var now=new Date(Date.now()+9*3600e3).toISOString().slice(0,16); if(it.start&&now<it.start) return ['upcoming','예정']; if(it.end&&now<=it.end) return ['live','진행 중']; return ['ended','종료']; }
    function href(it,pages){ return pages.indexOf(String(it.id))>-1 ? 'event-'+it.id+'.html' : it.url; }
    function ext(it,pages){ return pages.indexOf(String(it.id))>-1 ? '' : ' target="_blank" rel="noopener"'; }
    function badge(it){ var s=status(it); return '<span class="badge '+(s[0]==='upcoming'?'live':'')+'">'+s[1]+'</span>'; }
    function d(it){ return (it.start||'').slice(0,10).replace(/-/g,'.'); }
    function th(it,c){ return it.thumb?'<span class="'+c+'"><img src="'+esc(it.thumb)+'" alt="" loading="lazy"></span>':''; }
    function card(it,p){ return '<a class="card card-ev" href="'+href(it,p)+'"'+ext(it,p)+'>'+th(it,'card-thumb')+'<div class="row"><span class="k">'+esc((it.badges||['행사'])[0])+'</span>'+badge(it)+'</div><h3>'+esc(it.title)+'</h3><p>'+esc(it.when)+'<br>'+esc(it.place)+'</p><span class="more">자세히 보기</span></a>'; }
    function sub(it){ return [it.when,it.place].filter(Boolean).map(esc).join(' · '); }
    function row(it,p){ return '<a class="li li-ev" href="'+href(it,p)+'"'+ext(it,p)+'>'+th(it,'li-thumb')+'<span><span class="badge" style="margin-right:8px">'+esc((it.badges||['행사'])[0])+'</span><span class="t">'+esc(it.title)+'</span>'+(sub(it)?'<br><span class="m">'+sub(it)+'</span>':'')+'</span><span class="d">'+d(it)+' '+badge(it)+'</span></a>'; }
    function short(it,p){ return '<a class="li" href="'+href(it,p)+'"'+ext(it,p)+'><span><span class="badge" style="margin-right:8px">'+esc((it.badges||['행사'])[0])+'</span><span class="t">'+esc(it.title)+'</span>'+(sub(it)?'<br><span class="m">'+sub(it)+'</span>':'')+'</span><span class="d">'+d(it)+'</span></a>'; }
    fetch('assets/events.live.json',{cache:'no-store'}).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(f){
      var items=hid('events', f.items||[]); if(!items.length) return;
      boxes.forEach(function(b){ var p=(b.getAttribute('data-pages')||'').split(','); var kind=b.getAttribute('data-events');
        if(kind==='home') b.innerHTML=card(items[0],p);
        else if(kind==='rows') b.innerHTML=items.slice(0,3).map(function(it){ return short(it,p); }).join('');
        else if(kind==='list') b.innerHTML=items.map(function(it){ return row(it,p); }).join('');
      });
      var up=items.some(function(it){ return status(it)[0]!=='ended'; }); var em=qs('[data-ev-empty]'); if(em) em.hidden=up;
      var fd=qs('[data-feed-date]'); if(fd&&f.fetched_at) fd.textContent=f.fetched_at;
      qsa('[data-ev-status]').forEach(function(el){ var id=(el.closest('[data-ev]')||{}).getAttribute? el.closest('[data-ev]').getAttribute('data-ev'):null; var it=items.filter(function(x){ return String(x.id)===id; })[0]; if(it){ var s=status(it); el.textContent=s[1]; el.className='badge '+(s[0]==='upcoming'?'live':''); } });
    }).catch(function(){});
  })();
  // 글 제목·요약 한 줄 맞춤(2026. 12. 9. 유은님: 제목·요약은 한 줄로). 넘치면 최소 크기(data-fit)까지 글자를 줄이고, 그래도 넘치면 고르게 두 줄로
  (function(){
    var els=qsa('[data-fit]'); if(!els.length) return;
    els.forEach(function(e){ e.setAttribute('data-fs', e.style.fontSize||''); });
    function fit(){ els.forEach(function(e){
      e.classList.remove('hl-split'); e.style.fontSize=e.getAttribute('data-fs'); e.style.whiteSpace='nowrap'; e.style.textWrap='nowrap';
      var par=e.parentElement, cs=getComputedStyle(par), avail=par.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
      var tw=function(){ var r=document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect().width; };
      var min=parseFloat(e.getAttribute('data-fit'))||16, fs=parseFloat(getComputedStyle(e).fontSize), w=tw(), min1=e.querySelector('.hl-b')?Math.max(min,Math.round(fs*0.72)):min;
      if(w>avail){ var t=Math.max(min1, Math.floor(fs*avail/w)); e.style.fontSize=t+'px'; while(tw()>avail && t>min1){ t-=1; e.style.fontSize=t+'px'; } }
      if(tw()>avail && !e.classList.contains('hl-split') && e.querySelector('.hl-b')){ e.classList.add('hl-split'); e.style.fontSize=e.getAttribute('data-fs'); fs=parseFloat(getComputedStyle(e).fontSize); w=tw(); if(w>avail){ var t2=Math.max(min, Math.floor(fs*avail/w)); e.style.fontSize=t2+'px'; while(tw()>avail && t2>min){ t2-=1; e.style.fontSize=t2+'px'; } } }
      if(tw()>avail){ e.style.whiteSpace=''; e.style.textWrap='balance'; }
    }); }
    fit(); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(fit);
    var tm; window.addEventListener('resize',function(){ clearTimeout(tm); tm=setTimeout(fit,120); });
  })();
  // 게시글 주소 복사(공유) 단추
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-share]'); if (!b) return; e.preventDefault(); e.stopPropagation();
    var u = b.getAttribute('data-url') ? new URL(b.getAttribute('data-url'), location.href).href : location.href.split('#')[0];
    var lab = b.querySelector('span'), old = lab ? lab.textContent : '';
    function done(ok) { b.classList.toggle('done', ok); if (lab) lab.textContent = ok ? '복사했습니다' : '복사 실패'; setTimeout(function () { b.classList.remove('done'); if (lab) lab.textContent = old; }, 1800); }
    function fallback() { try { var t = document.createElement('textarea'); t.value = u; t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select(); var ok = document.execCommand('copy'); document.body.removeChild(t); done(ok); } catch (x) { done(false); } }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(function () { done(true); }, fallback); else fallback();
  }, true);
  // press feed: 한림대 보도자료(press.live.json) + 한국대학신문 기사(unn.live.json) 병합 → [data-press] 다시 그리기
  (function(){
    var boxes=qsa('[data-press]'); if(!boxes.length||location.protocol==='file:') return;
    function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function href(it,p){ return it.src==='unn' ? it.url : (p.indexOf(String(it.id))>-1 ? 'press-'+it.id+'.html' : it.url); }
    function ext(it,p){ return (it.src==='unn' || p.indexOf(String(it.id))<0) ? ' target="_blank" rel="noopener"' : ''; }
    function th(it){ return it.thumb ? '<span class="li-thumb"><img src="'+esc(it.thumb)+'" alt="" loading="lazy"></span>' : '<span class="li-thumb li-thumb-ph"><span>'+(it.src==='unn'?esc(it.source||'한국대학신문'):'한림대학교')+'</span></span>'; }
    function meta(it){ return it.src==='unn' ? '언론 보도 · '+esc(it.source||'한국대학신문')+(it.reporter?' · '+esc(it.reporter):'') : '보도자료 · 한림대학교'+(it.category?' · '+esc(it.category):''); }
    function key(it){ return it.src!=='unn' ? 'hallym' : (it.major ? 'major' : (it.source==='교수신문' ? 'kyosu' : 'unn')); }
    function row(it,p,sum){ var src=it.src==='unn'?esc(it.source||'한국대학신문'):'한림대학교', by=it.src==='unn'?esc(it.reporter||''):esc(it.category||''), sb=[by,(sum&&it.summary)?esc(it.summary.slice(0,90)):''].filter(Boolean).join(' · '); return '<a class="li li-ev" href="'+href(it,p)+'"'+ext(it,p)+' data-src="'+key(it)+'">'+th(it)+'<span><span class="badge" style="margin-right:8px">'+src+'</span><span class="t">'+esc(it.title)+'</span>'+(sb?'<br><span class="m">'+sb+'</span>':'')+'</span><span class="d">'+esc(it.date||'')+'</span></a>'; }
    function load(u){ return fetch(u,{cache:'no-store'}).then(function(r){ return r.ok ? r.json() : {items:[]}; }).catch(function(){ return {items:[]}; }); }
    Promise.all([load('assets/press.live.json'), load('assets/unn.live.json'), load('assets/media.live.json')]).then(function(fs){
      var uu={}; (fs[1].items||[]).forEach(function(x){ uu[x.url]=1; });
      var a=hid('press', fs[0].items||[]), b=hid('unn', (fs[1].items||[]).map(function(x){ x.src='unn'; return x; }).concat((fs[2].items||[]).filter(function(x){ return !uu[x.url]; }).map(function(x){ x.src='unn'; x.major=1; return x; })));
      var items=a.concat(b).sort(function(x,y){ return (y.date||'').localeCompare(x.date||''); }); if(!items.length) return;
      boxes.forEach(function(bx){ var p=(bx.getAttribute('data-pages')||'').split(','); var kind=bx.getAttribute('data-press');
        if(kind==='rows') bx.innerHTML=items.slice(0,3).map(function(it){ return row(it,p,false); }).join('');
        else if(kind==='list') bx.innerHTML=items.map(function(it){ return row(it,p,true); }).join('');
      });
      if(window.KELI_pressFilter) window.KELI_pressFilter();
      var fd=qs('[data-press-date]'); if(fd&&fs[0].fetched_at) fd.textContent=fs[0].fetched_at;
    });
  })();
  // videos: 클릭하면 그 자리에서 YouTube 재생 (처음엔 썸네일만 → 데이터 절약)
  // 영상 보기 팝업(HAI 활용 매뉴얼 사이트와 같은 방식): [data-vmodal] 을 누르면 가운데 창에서 재생
  (function(){ var m=null, fr=null, tt=null, last=null;
    function close(){ if(!m) return; m.hidden=true; fr.src='about:blank'; document.body.style.overflow=''; if(last) last.focus(); }
    function open(src, title, from){ if(!m){ m=document.createElement('div'); m.className='vmodal'; m.hidden=true; m.setAttribute('role','dialog'); m.setAttribute('aria-modal','true');
        m.innerHTML='<div class="vmodal-bg" data-vclose></div><div class="vmodal-panel"><div class="vmodal-head"><h2 class="vmodal-title"></h2><button type="button" class="vmodal-x" data-vclose aria-label="닫기">&times;</button></div><div class="vmodal-body"><iframe src="about:blank" title="영상" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen></iframe></div></div>';
        document.body.appendChild(m); fr=m.querySelector('iframe'); tt=m.querySelector('.vmodal-title');
        m.addEventListener('click', function(e){ if(e.target.closest('[data-vclose]')) close(); }); }
      last=from; tt.textContent=title||'영상'; fr.title=title||'영상'; fr.src=src; m.hidden=false; document.body.style.overflow='hidden'; m.querySelector('.vmodal-x').focus(); }
    document.addEventListener('click', function(e){ var b=e.target.closest('[data-vmodal]'); if(!b) return; e.preventDefault(); open(b.getAttribute('data-vmodal'), b.getAttribute('data-vtitle'), b); }, true);
    document.addEventListener('keydown', function(e){ if(e.key==='Escape') close(); });
  })();
  function wirePlay(root){ qsa('.vid-play', root||document).forEach(function(b){ if(b._wired||b.hasAttribute('data-vmodal')) return; b._wired=true; b.addEventListener('click',function(){ var v=b.closest('.vid'); var f=document.createElement('iframe'); f.src=v.getAttribute('data-embed'); f.title=b.getAttribute('aria-label')||'영상'; f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share'; f.setAttribute('allowfullscreen',''); b.replaceWith(f); }); }); }
  wirePlay();
  (function(){
    var boxes=qsa('[data-videos]'); if(!boxes.length||location.protocol==='file:') return;
    function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function card(v){ var meta=[(v.group==='keli'?'KELI 영상':'HAI · 소프트랩'), v.note||'', v.published||v.published_text||'', v.views||''].filter(Boolean).join(' · ');
      return '<div class="vid" data-vid="'+esc(v.id)+'" data-embed="'+esc(v.embed)+'"><button type="button" class="vid-play" aria-label="'+esc(v.title)+' 재생"><img src="'+esc(v.thumb)+'" alt="" loading="lazy"><span class="play"></span>'+(v.length?'<span class="len">'+esc(v.length)+'</span>':'')+'</button><div class="vid-body"><span class="m">'+esc(meta)+'</span>'+(v.is_live_recording?'<span class="badge" style="margin-left:6px">실시간 녹화</span>':'')+'<strong class="t">'+esc(v.title)+'</strong><a class="more" href="'+esc(v.url)+'" target="_blank" rel="noopener">YouTube에서 보기</a></div></div>'; }
    fetch('assets/videos.live.json',{cache:'no-store'}).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(f){
      var items=hid('videos', f.items||[]); if(!items.length) return; var keli=items.filter(function(v){ return v.group==='keli'; }), rel=items.filter(function(v){ return v.group!=='keli'; });
      boxes.forEach(function(b){ var k=b.getAttribute('data-videos');
        if(k==='hub') b.innerHTML=keli.concat(rel).slice(0,2).map(card).join('');
        else if(k==='keli') b.innerHTML=keli.map(card).join('')||'<div class="empty">아직 KELI 영상이 없습니다.</div>';
        else if(k==='related') b.innerHTML=rel.map(card).join('');
      });
      var fd=qs('[data-video-date]'); if(fd&&f.fetched_at) fd.textContent=f.fetched_at;
      wirePlay();
    }).catch(function(){});
  })();
  // mega menu: 상단 메뉴에 올리거나(마우스) 누르면(터치) 전체 메뉴 펼침 (펼침 애니메이션 + 뒤 배경 어둡게)
  (function(){
    var mega=qs('#mega'), hdr=qs('.hdr'), dim=qs('#dim'); if(!mega||!hdr) return;
    var navLinks=qsa('.nav a[data-menu]'), timer=null;
    // 펼침 메뉴 항목이 줄을 바꿀 때 「·」가 줄 첫머리에 오지 않게: 「·」를 앞 낱말에 붙인다
    qsa('.mega-col li a',mega).forEach(function(a){ [].forEach.call(a.childNodes,function(t){ if(t.nodeType===3) t.nodeValue=t.nodeValue.replace(/\s*\u2060?·\u2060?\s+/g,'\u00a0· '); }); });
    // 상단 메뉴 글자를 아래 펼침 메뉴의 칸(제목) 시작점과 같은 줄에 맞춘다(넓은 화면)
    // ※ 유은님 확정(2026. 12. 23.): 상단 메뉴 다섯 개의 가로 간격은 무슨 일이 있어도 똑같게 유지한다. 고친 뒤에는 1100·1280·1440·1920px에서 간격을 재어 확인할 것
    function align(){ var nav=qs('.nav'); if(!nav) return; navLinks.forEach(function(a){ a.style.marginLeft=''; }); nav.classList.remove('aligned');
      var cols=qs('.mega-cols',mega), util=qs('.hdr .util'); if(cols){ cols.style.marginRight=''; cols.style.display=''; cols.style.justifyContent=''; cols.style.gap=''; qsa('.mega-col',cols).forEach(function(c){ c.style.marginRight=''; c.style.flex=''; c.style.width=''; c.style.paddingRight=''; c.style.boxSizing=''; qsa('li a',c).forEach(function(a){ a.style.whiteSpace=''; a.style.wordBreak=''; a.style.flexWrap=''; a.style.rowGap=''; }); }); }
      if(window.innerWidth<=1024) return; nav.classList.add('aligned');
      if(cols&&util){ var ur=util.getBoundingClientRect(), cr=cols.getBoundingClientRect(); cols.style.marginRight=Math.max(0, cr.right-ur.left+16)+'px'; }   // 펼침 메뉴 칸을 오른쪽 단추(검색·ENG·도입 문의) 앞에서 끝나게
      if(cols){ // 상단 메뉴 글자 사이 가로 간격을 모두 같게: 칸마다 오른쪽 여백을 따로 준다(2026. 12. 9.)
        var cs=qsa('.mega-col',cols); cols.style.justifyContent='flex-start'; cols.style.display='flex'; cols.style.gap='0'; cs.forEach(function(c){ c.style.marginRight=''; c.style.flex='none'; });
        var W=cols.getBoundingClientRect().width, tw=cs.map(function(c){ var a=qs('.nav a[data-menu="'+c.getAttribute('data-menu')+'"]'); if(a) return a.getBoundingClientRect().width; var r=document.createRange(); r.selectNodeContents(qs('.mega-col-title',c)); return r.getBoundingClientRect().width; }), cw=cs.map(function(c){ return c.getBoundingClientRect().width; }), n=cs.length;
        var sumT=0; for(var i=0;i<n-1;i++) sumT+=tw[i]; var G=(W-cw[n-1]-sumT)/(n-1), ok=true;
        // 칸이 좁아 긴 항목이 꺾이면, 상단 메뉴 글자가 오른쪽 단추 앞을 넘지 않는 데까지 간격을 넓히고 펼침 칸은 오른쪽으로 더 쓴다(2026. 12. 23.)
        var need=0; for(var i=0;i<n-1;i++) need=Math.max(need, cw[i]-tw[i]+16);
        if(need>G&&util){ var nl=cols.getBoundingClientRect().left, lastW=tw.length?(function(){ var a=qs('.nav a[data-menu="'+cs[n-1].getAttribute('data-menu')+'"]'); return a?a.getBoundingClientRect().width:0; })():0;
          var gmax=(util.getBoundingClientRect().left-24-nl-sumT-lastW)/(n-1), g2=Math.min(need,gmax);
          if(g2>G){ var mr=parseFloat(cols.style.marginRight)||0; cols.style.marginRight=Math.max(-400, mr-(g2-G)*(n-1))+'px'; G=g2; } }
        // 유은님(2026. 12. 27.): 칸 제목 밑줄 사이 가로 간격도 모두 같게(16px). 칸 너비를 늘 (상단 메뉴 글자 + 같은 간격)으로 정한다
        ok=false;
        if(!ok){ // 펼침 메뉴의 긴 항목 때문에 칸이 넓어도 상단 메뉴 간격은 똑같이 둔다: 칸 너비를 (제목 + 같은 간격)으로 정하고 긴 항목은 줄을 바꾼다(2026. 12. 23.)
          for(var i=0;i<n-1;i++){ var c=cs[i]; c.style.marginRight='0'; c.style.width=(tw[i]+G)+'px'; c.style.boxSizing='border-box'; c.style.paddingRight='16px'; qsa('li a',c).forEach(function(a){ if(a.parentNode.classList.contains('feat')){ a.style.flexWrap='wrap'; a.style.rowGap='4px'; return; } a.style.whiteSpace='normal'; a.style.wordBreak='keep-all'; }); }
        }
      }
      var x=nav.getBoundingClientRect().left;
      navLinks.forEach(function(a){ var c=qs('.mega-col[data-menu="'+a.getAttribute('data-menu')+'"] .mega-col-title',mega); if(!c) return; var cl=c.getBoundingClientRect().left; a.style.marginLeft=Math.max(0,cl-x)+'px'; x=cl+a.getBoundingClientRect().width; }); }
    align(); window.addEventListener('resize',align); window.addEventListener('load',align); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(align);
    function isOpen(){ return mega.classList.contains('open'); }
    function open(key){ clearTimeout(timer); mega.classList.add('open'); mega.setAttribute('aria-hidden','false'); if(dim) dim.classList.add('on'); qsa('.mega-col',mega).forEach(function(c){ c.classList.toggle('hot', c.getAttribute('data-menu')===key); }); navLinks.forEach(function(a){ a.setAttribute('aria-expanded', a.getAttribute('data-menu')===key?'true':'false'); }); }
    function closeNow(){ mega.classList.remove('open'); mega.setAttribute('aria-hidden','true'); if(dim) dim.classList.remove('on'); navLinks.forEach(function(a){ a.setAttribute('aria-expanded','false'); }); }
    function close(){ clearTimeout(timer); timer=setTimeout(closeNow,160); }
    navLinks.forEach(function(a){
      a.setAttribute('aria-haspopup','true'); a.setAttribute('aria-expanded','false');
      a.addEventListener('mouseenter',function(){ open(a.getAttribute('data-menu')); });
      a.addEventListener('focus',function(){ open(a.getAttribute('data-menu')); });
      a.addEventListener('click',function(e){ if(window.innerWidth<=860) return; var k=a.getAttribute('data-menu'); var hot=qs('.mega-col.hot',mega); if(!isOpen()||!hot||hot.getAttribute('data-menu')!==k){ e.preventDefault(); open(k); } });
    });
    qs('.nav').addEventListener('mouseenter', function(){ var cur=qs('.nav a.on')||navLinks[0]; if(!isOpen()) open(cur?cur.getAttribute('data-menu'):null); });
    qs('.nav').addEventListener('mouseleave', close); mega.addEventListener('mouseenter', function(){ clearTimeout(timer); }); mega.addEventListener('mouseleave', close);
    if(dim){ dim.addEventListener('mouseenter', close); dim.addEventListener('click', closeNow); }
    hdr.addEventListener('focusout', function(e){ if(!hdr.contains(e.relatedTarget)) close(); });
    document.addEventListener('keydown', function(e){ if(e.key==='Escape') closeNow(); });
    document.addEventListener('click', function(e){ if(!hdr.contains(e.target)) closeNow(); });
    // 메가 메뉴 항목을 누르면 바로 닫는다(같은 페이지 안 이동일 때 메뉴가 열린 채 남아 눌리지 않은 것처럼 보이던 문제, 2026-12-29)
    mega.addEventListener('click', function(e){ var a=e.target.closest('a'); if(a){ closeNow(); if(a.blur) a.blur(); } });
  })();
  // home hero: 점 파도 (prefers-reduced-motion이면 정지 화면 한 장만)
  (function(){
    var cv=qs('#hero-wave'); if(!cv||!cv.getContext) return;
    var ctx=cv.getContext('2d'), w, h, t=0, cols=72, rows=24, mx=0, sx=0, on=true;
    var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function resize(){ var dpr=Math.min(2, window.devicePixelRatio||1); w=cv.clientWidth; h=cv.clientHeight; cv.width=w*dpr; cv.height=h*dpr; ctx.setTransform(dpr,0,0,dpr,0,0); if(w<700){ cols=44; rows=18; } else { cols=72; rows=24; } }
    function frame(){
      sx+=(mx-sx)*.03; t+=.016; ctx.clearRect(0,0,w,h);
      var i,j,cx=w/2;
      var depth=w<700?.42:.60; for(j=0;j<rows;j++){ var zr=j/(rows-1), spread=1.25-.62*zr, baseY=h*.98-zr*h*depth;
        for(i=0;i<cols;i++){ var x=(i/(cols-1)-.5)*2; var yv=Math.sin(x*3.1+t*1.1+sx)*Math.cos(zr*5.2-t*.9)*.5+Math.sin(x*7-t*.7)*.18; var amp=h*.11*(1-.55*zr);
          var X=cx+x*w*.5*spread, Y=baseY-yv*amp, r=.9+1.5*(1-zr), k=Math.max(0,Math.min(1,(yv+.7)/1.4));
          ctx.fillStyle='rgba('+Math.round(205-174*k)+','+Math.round(222-149*k)+','+Math.round(250-68*k)+','+((.25+.75*k)*(1-.55*zr)).toFixed(3)+')'; ctx.beginPath(); ctx.arc(X,Y,r,0,6.283); ctx.fill(); } }
    }
    resize(); frame();
    window.addEventListener('resize', function(){ resize(); frame(); });
    if(reduce) return;
    window.addEventListener('mousemove', function(e){ mx=(e.clientX/window.innerWidth-.5)*2; }, {passive:true});
    if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ on=es[0].isIntersecting; },{threshold:.02}).observe(cv); }
    document.addEventListener('visibilitychange', function(){ if(!document.hidden) on=true; });
    (function loop(){ if(on&&!document.hidden) frame(); requestAnimationFrame(loop); })();
  })();
  // search overlay: 검색 아이콘을 누르면 페이지를 떠나지 않고 팝업으로 검색 (assets/search.json)
  (function(){
    var triggers=qsa('a[href="search.html"]'); if(!triggers.length||location.protocol==='file:') return;
    var box=null, data=null, inp, list, cnt;
    function esc(t){ return String(t||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
    function build(){
      box=document.createElement('div'); box.className='srch'; box.setAttribute('role','dialog'); box.setAttribute('aria-modal','true'); box.setAttribute('aria-label','검색');
      box.innerHTML='<div class="srch-back"></div><div class="srch-box"><div class="srch-head"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input type="search" placeholder="무엇을 찾으세요? 예) 수학, 진단평가, 심포지엄" aria-label="검색어" autocomplete="off"><button type="button" class="srch-x" aria-label="닫기">✕</button></div><div class="srch-cnt"></div><div class="srch-list"></div><div class="srch-foot">Enter 첫 결과로 이동 · Esc 닫기 · <a href="search.html">검색 페이지로</a></div></div>';
      document.body.appendChild(box); inp=qs('input',box); list=qs('.srch-list',box); cnt=qs('.srch-cnt',box);
      qs('.srch-back',box).addEventListener('click', hide); qs('.srch-x',box).addEventListener('click', hide);
      inp.addEventListener('input', run); inp.addEventListener('keydown', function(e){ if(e.key==='Enter'){ var f=qs('a',list); if(f) location.href=f.getAttribute('href'); } });
    }
    function show(){ if(!box) build(); box.classList.add('on'); document.body.classList.add('noscroll'); setTimeout(function(){ inp.focus(); },50); if(!data){ fetch('assets/search.json',{cache:'no-store'}).then(function(r){ return r.json(); }).then(function(d){ data=d; run(); }).catch(function(){ cnt.textContent='검색 목록을 불러오지 못했습니다. 검색 페이지로 이동해 주세요.'; }); } else run(); }
    function hide(){ if(box){ box.classList.remove('on'); document.body.classList.remove('noscroll'); } }
    function run(){ if(!data) return; var v=inp.value.trim().toLowerCase(); if(!v){ list.innerHTML=''; cnt.textContent='Marketplace · 소식 · 아카이브 · 영상 전체 '+data.length+'건에서 찾습니다'; return; }
      var hits=data.filter(function(x){ return (x.t+' '+x.d).toLowerCase().indexOf(v)>-1; }); cnt.textContent=hits.length+'건';
      list.innerHTML=hits.slice(0,30).map(function(x){ return '<a class="li" href="'+esc(x.h)+'"><span class="t">'+esc(x.t)+'</span><span class="d">'+esc(x.d)+'</span></a>'; }).join('')||'<p class="muted" style="padding:16px 4px">결과가 없습니다.</p>'; }
    triggers.forEach(function(a){ a.addEventListener('click', function(e){ if(a.closest('.srch')) return; e.preventDefault(); show(); }); });
    document.addEventListener('keydown', function(e){ if(e.key==='Escape') hide(); if((e.ctrlKey||e.metaKey)&&e.key==='k'){ e.preventDefault(); show(); } });
  })();
  // 글 안의 영상: data-hd(1080p)·data-sd(720p)가 있으면 화면 폭·회선에 따라 하나를 고른다(좁은 화면·느린 회선 → 720p)
  (function(){ var sd=window.innerWidth<820||(navigator.connection&&/2g|3g/.test(navigator.connection.effectiveType||'')); qsa('video[data-hd]').forEach(function(v){ if(v.getAttribute('src')) return; v.src=(sd&&v.getAttribute('data-sd'))||v.getAttribute('data-hd'); }); })();
  // lightbox: 글 안의 그림(.art-fig img · .gallery img)을 누르면 크게 보기(한 번 더 누르면 원본 크기, 바깥 누르거나 Esc로 닫기)
  (function(){
    var imgs=qsa('.art-fig img, .gallery img, .post img'); if(!imgs.length) return;
    var box=document.createElement('div'); box.className='lightbox'; box.innerHTML='<div class="lb-bar"><span class="lb-cap"></span><a class="lb-open" target="_blank" rel="noopener">원본 새 창 ↗</a><button type="button" class="lb-x" aria-label="닫기">✕</button></div><div class="lb-body"><button type="button" class="lb-nav lb-prev" aria-label="이전">‹</button><img alt=""><button type="button" class="lb-nav lb-next" aria-label="다음">›</button></div>'; document.body.appendChild(box);
    var im=qs('img',box), body=qs('.lb-body',box), cur=0;
    function srcOf(i){ return i.getAttribute('data-full')||i.currentSrc||i.src; }
    function capOf(i){ var f=i.closest('figure'); var c=f&&f.querySelector('figcaption'); return c?c.textContent:(i.alt||''); }
    function close(){ box.classList.remove('on','zoom'); document.body.style.overflow=''; }
    function show(k){ cur=(k+imgs.length)%imgs.length; var i=imgs[cur]; im.src=srcOf(i); qs('.lb-cap',box).textContent=(imgs.length>1?(cur+1)+' / '+imgs.length+'  ':'')+capOf(i); qs('.lb-open',box).href=srcOf(i); box.classList.remove('zoom'); box.classList.toggle('multi', imgs.length>1); }
    function open(k){ show(k); box.classList.add('on'); document.body.style.overflow='hidden'; }
    imgs.forEach(function(i,k){ i.style.cursor='zoom-in'; i.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); open(k); }); });
    im.addEventListener('click',function(e){ e.stopPropagation(); box.classList.toggle('zoom'); });
    qs('.lb-prev',box).addEventListener('click',function(e){ e.stopPropagation(); show(cur-1); }); qs('.lb-next',box).addEventListener('click',function(e){ e.stopPropagation(); show(cur+1); });
    box.addEventListener('click',function(e){ if(e.target===box||e.target===body) close(); });
    qs('.lb-x',box).addEventListener('click',close);
    document.addEventListener('keydown',function(e){ if(!box.classList.contains('on')) return; if(e.key==='Escape') close(); if(e.key==='ArrowLeft') show(cur-1); if(e.key==='ArrowRight') show(cur+1); });
  })();
  // search
  var si=qs('#q'); if(si){ var rows=qsa('#results [data-q]'), rc=qs('#rc'); function run(){ var v=si.value.trim().toLowerCase(), n=0; rows.forEach(function(r){ var on=!v||r.getAttribute('data-q').indexOf(v)>-1; r.hidden=!on; if(on)n++; }); if(rc) rc.textContent=n+'건'; } si.addEventListener('input',run); var q0=p.get('q'); if(q0){ si.value=q0; } run(); }
})();
"""

# ------------------------------------------------------------------ 공통 조각
NAV = [('about.html', 'KELI 소개'), ('services.html', 'HAI Ecosystems'), ('join.html', 'KELI 협의체 참여'), ('archive.html', '아카이브'), ('news.html', '소식')]
NEWS_PAGES = {'news.html', 'notice.html', 'events.html', 'newsletter.html', 'videos.html', 'insight.html'}
# 상단 메뉴를 누르거나 올리면 펼쳐지는 전체 메뉴(메가 메뉴). 각 메뉴 아래 게시판·섹션 바로가기
# ---- 서비스 목록(포털 피드 기준)과 수업 6단계 배치: 메뉴(MEGA)보다 먼저 계산
MANUAL_STAGES_FIXED = {   # 매뉴얼 data.js steps 항목 → 이 사이트 slug (2026. 10. 21. 판, 매뉴얼 사이트를 못 읽을 때의 예비값)
    'hai-pbl': ['design', 'class'],
    'hai-fist': ['content', 'assess', 'analysis'],
    'hai-medlearn-x': ['content', 'practice', 'analysis'],
    'hai-mathtutor': ['content', 'practice', 'assess'],
    'hai-forum': ['class', 'assess', 'analysis'],
    'hai-lrs': ['analysis'],
    'hai-epilearn': ['content', 'practice', 'analysis'],
    'hai-tutor': ['content'],
    'smartlead': ['class', 'assess', 'analysis'],
}
SVC_LIVE = _load_json(os.path.join(OUT, 'assets', 'services.live.json'), None)   # 포털 서비스 목록(배포 때마다 scripts/fetch_services.py 가 새로 받음)
# 서비스 상세 보강(content/service_detail.json): 사무국이 받은 소개 자료로 페이지를 보강하고, 포털에 아직 없는 서비스(extra)도 목록에 넣는다 (2026-12-22 HAI-Korean)
SVC_DETAIL = {k: v for k, v in _load_json(os.path.join(CONTENT, 'service_detail.json'), {}).items() if isinstance(v, dict)}
SERVICES, AREAS, SERVICES_FROM_PORTAL = build_services()
for _slug, _dd in SVC_DETAIL.items():
    _hit = next((x for x in SERVICES if x['slug'] == _slug), None)
    if not _hit and _dd.get('extra'):
        _cur = next((c for c in CURATED if c['slug'] == _slug), None)
        if _cur and str(_slug) not in set(str(x) for x in HIDDEN.get('services', [])):
            _an = _dd.get('area_name') or 'AI 학습 지원'
            _hit = dict(_cur, note='', icon='', roles=[], portal_id=None, portal_status='', launch_date='', curated=True,
                        area=_area_key(_an) if SERVICES_FROM_PORTAL else _cur['area'], area_name=_an)
            _pos = max([i for i, x in enumerate(SERVICES) if x['area'] == _hit['area']] or [len(SERVICES) - 1]) + 1
            SERVICES.insert(_pos, _hit)
    if _hit:
        for _k in ('one', 'head', 'desc', 'features', 'usage', 'stage', 'status', 'url', 'img'):
            if _dd.get(_k): _hit[_k] = _dd[_k]
        _hit['detail'] = _dd
SVC_EXTRA = (sum(1 for x in SERVICES if (x.get('detail') or {}).get('extra') and x['slug'] not in PINNED),
             sum(1 for x in SERVICES if (x.get('detail') or {}).get('extra') and x['slug'] not in PINNED and x.get('status') == 'live'))
AREA_LABEL = {a[0]: a[1] for a in AREAS}
AREA_EN = {a[0]: a[2] for a in AREAS}
# AI 서비스 분야별 색 (2026-12-26 유은님 지시: 모든 화면에서 분야에 맞춘 색을 쓰고 서비스별 색을 통일)
# 서비스의 색 = 그 서비스가 속한 분야의 색. 분야 탭·서비스 카드·서비스 상세·체험관·데모 영상에 같은 색을 쓴다.
AREA_COLOR = {'learning': '#0B5CFF', 'teaching': '#7C3AED', 'research': '#059669', 'career': '#D97706',
              'platforms': '#0891B2', 'medical': '#E11D48', 'admin': '#1E3A8A', 'operations': '#475569'}
def area_color(key): return AREA_COLOR.get(key, '#475569')
def area_of_name(name):
    n = _norm(name)
    hit = next((x for x in SERVICES if _norm(x['name']) == n or x['slug'] == name), None)
    return hit['area'] if hit else ''
def area_chip(key, label=None):
    return f'<span class="ac-chip" style="--ac:{area_color(key)}">{E(label or AREA_LABEL.get(key, key))}</span>'
AREA_CSS = ''.join(f'[data-key="{k}"],[data-val="{k}"],.ac-{k}{{--ac:{c}}}' for k, c in AREA_COLOR.items()) + """
.ac-chip { display: inline-flex; align-items: center; gap: 6px; color: var(--ac); font-weight: 700; } .ac-chip::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--ac); flex: none; }
.tabs .tab[data-val]:not([data-val="all"]) { display: inline-flex; align-items: center; gap: 8px; } .tabs .tab[data-val]:not([data-val="all"])::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--ac, transparent); flex: none; }
.tabs .tab[data-val]:not([data-val="all"])[aria-pressed="true"] { background: var(--ac, var(--fg)); color: #fff; } .tabs .tab[data-val]:not([data-val="all"])[aria-pressed="true"]::before { background: #fff; }
.svc[data-key] { border-top: 4px solid var(--ac, rgba(255,255,255,.8)); } .svc[data-key] .meta .k { display: inline-flex; align-items: center; gap: 6px; color: var(--ac, inherit); font-weight: 700; } .svc[data-key] .meta .k::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--ac, transparent); }
.svc-hero-chip { display: inline-flex; padding: 5px 12px; border-radius: 999px; background: color-mix(in srgb, var(--ac) 12%, #fff); border: 1px solid color-mix(in srgb, var(--ac) 40%, #fff); font-size: 14px; margin-bottom: 10px; }
.walk-grp { border-bottom-color: var(--ac, var(--fg)) !important; } .walk-grp strong { color: var(--ac, var(--fg)); }
/* 데모 영상 카드 위 분야 색 선은 둥근 그림 위에 따로 떠 보여서 뺌(2026-12-29 유은님 지적). 분야는 카드 안 분야 칩으로 보여 줌 */ .try-card[style*="--ac"] { border-top: 4px solid var(--ac); }
"""
_manual_live = (SVC_LIVE or {}).get('manual_stages') or {}
MANUAL_STAGES = dict(MANUAL_STAGES_FIXED)
_by_norm = {_norm(x['name']): x['slug'] for x in SERVICES}
for _mname, _stages in _manual_live.items():   # 매뉴얼 이름(HAI-Math, HAI-MedLearnX …) → 사이트 slug
    if _norm(_mname) in _by_norm:
        MANUAL_STAGES[_by_norm[_norm(_mname)]] = _stages
MANUAL_NOT_IN_KELI = [m for m in _manual_live if _norm(m) not in _by_norm]
for _s in SERVICES:
    if _s['slug'] in MANUAL_STAGES:
        _s['stage'] = MANUAL_STAGES[_s['slug']]; _s['stage_src'] = 'manual'
    else:
        _s['stage_src'] = 'office' if _s['stage'] else 'none'

# 구 KELI 플랫폼(keliedu.org) = 솔루션 거래(Marketplace)·데모 신청 / 새 플랫폼 = 정보 제공 (2026-11-12 이원화)
OLD_MARKET = 'https://keliedu.org/keli/solution/collection'
OLD_SIGNUP = 'https://keliedu.org/keli/service/signup'
# HAI Ecosystems 도입·구독은 KELI Marketplace(구 포털) 회원가입 후 이용 — 서비스 관련 게시판마다 같은 안내
MKT_NOTICE = ('<div class="mkt-notice"><b>도입·구독 안내</b><span>HAI Ecosystems 서비스의 데모 신청과 도입·구독은 '
              '<b>KELI Marketplace에서 회원가입 후</b> 이용할 수 있습니다.</span>'
              f'<span class="mkt-acts"><a href="{OLD_SIGNUP}">Marketplace 회원가입</a><a href="{OLD_MARKET}">Marketplace 바로가기</a></span></div>')
OLD_SOLUTION = {'hai-way': 3, 'hai-tutor': 7, 'hai-sync': 18, 'hai-security': 17, 'hai-research': 8, 'hai-prof': 20, 'hai-pbl': 16,
                'hai-medlearn-x': 5, 'hai-mathtutor': 9, 'hai-mate': 15, 'hai-lrs': 11, 'hai-lens': 10, 'hai-korean': 21, 'hai-forum': 2,
                'hai-fist': 14, 'hai-epilearn': 4, 'hai-docs': 13, 'hai-coder': 12, 'hai-check': 19}
def demo_url(slug):
    n = OLD_SOLUTION.get(slug)
    return f'{OLD_MARKET}?mode=view&sltnSn={n}' if n else ''
def _ext(h): return ' target="_blank" rel="noopener"' if str(h).startswith('http') and 'keliedu.org' not in str(h) else ''   # 구 플랫폼(Marketplace)은 현재 창
MEGA = [
    ('about.html', 'KELI 소개', [('about.html#vision', '비전'), ('about.html#consortium', 'KELI 협의체'), ('about.html#org', '조직도')]),
    ('services.html', 'HAI Ecosystems', [('services.html', 'HAI Ecosystems', [(f'services.html#{k}', lb) for k, lb, _ in AREAS] + [('demos.html', '전체 데모 영상')]), ('experience.html', 'HAI 체험관'), (OLD_MARKET, 'Marketplace')]),
    ('join.html', 'KELI 협의체 참여', [('join.html', '참여 방법 · 절차'), ('join.html#members', '참여 기관'), ('join.html#inquiry', '도입 문의')]),
    ('archive.html', '아카이브', [(f'archive-{k}.html', l.replace('·', ' · ')) for k, l in ARCH_CATS]),
    ('news.html', '소식', [('notice.html', '공지사항'), ('events.html', '행사'), ('videos.html', '영상'), ('insight.html', '인사이트'), ('newsletter.html', '뉴스레터 · 보도자료')]),
]

MENU_EN = {'KELI 소개': 'About KELI', 'KELI 협의체 참여': 'Join the Consortium', '아카이브': 'Archive', '소식': 'News', '비전': 'Vision', 'KELI 협의체': 'KELI Consortium', '조직도': 'Organization',
           'AI 학습 지원': 'AI Learning Support', 'AI 교수 지원': 'AI Teaching Support', 'AI 연구 지원': 'AI Research Support', 'AI 진로·취업': 'AI Career & Jobs', 'AI 플랫폼': 'AI Platforms',
           'AI 의료교육': 'AI Medical Education', 'AI 행정 지원': 'AI Administration', 'AI 운영 지원': 'AI Operations', '전체 데모 영상': 'All demo videos', 'HAI 체험관': 'HAI Experience Center',
           '참여 방법 · 절차': 'How to join', '참여 기관': 'Member institutions', '도입 문의': 'Contact us', '매뉴얼 · 소개자료': 'Manuals & brochures', '기술 동향 · 연구': 'Tech trends & research',
           '실증 사례집': 'Case studies', '공지사항': 'Notices', '행사': 'Events', '영상': 'Videos', '뉴스레터 · 보도자료': 'Newsletter & press', '인사이트': 'Insights'}
def header(current):
    en = current == 'en.html'
    L = (lambda t: MENU_EN.get(t, t)) if en else (lambda t: t)
    def on(h):
        if h == 'news.html' and (current in NEWS_PAGES or current.startswith('insight')): return ' class="on"'
        if h == 'services.html' and (current.startswith('service') or current == 'curriculum.html'): return ' class="on"'
        return ' class="on"' if h == current else ''
    links = ''.join(f'<a href="{h}"{on(h)} data-menu="{h}">{L(t)}</a>' for h, t in NAV)
    def _sub_m(it):
        sh, st = it[0], it[1]; kids = it[2] if len(it) > 2 else []
        return f'<a href="{sh}"{_ext(sh)}>{st}</a>' + (('<div class="msub2">' + ''.join(f'<a href="{kh}">{kt}</a>' for kh, kt in kids) + '</div>') if kids else '')
    def _sub_c(it):
        sh, st = it[0], it[1]; kids = it[2] if len(it) > 2 else []
        if sh == OLD_MARKET: return f'<li class="feat mkt"><a href="{sh}"{_ext(sh)}>{L(st)}<span class="mtag">{"Subscribe" if en else "구독·도입"}</span></a></li>'   # 체험관처럼 돋보이게(청록)
        if sh == 'experience.html': return f'<li class="feat"><a href="{sh}">{L(st)}<span class="mtag">{"Try" if en else "체험"}</span></a></li>'   # 돋보이게
        return f'<li class="{"has-sub" if kids else ""}"><a href="{sh}"{_ext(sh)}>{L(st)}</a>' + (('<ul>' + ''.join(f'<li><a href="{kh}">{L(kt)}</a></li>' for kh, kt in kids) + '</ul>') if kids else '') + '</li>'
    def _cur(h): return h.split('#')[0] == current
    def _msub(it):
        sh, st = it[0], it[1]; kids = it[2] if len(it) > 2 else []
        if kids:
            return (f'<a href="{sh}"{_ext(sh)}{" class=\"on\"" if _cur(sh) and "#" not in sh else ""}>{("All " + L(st)) if en else (st + " 전체 보기")}<span aria-hidden="true">›</span></a>'
                    '<div class="msub2">' + ''.join(f'<a href="{kh}"{" class=\"on\"" if _cur(kh) and "#" not in kh else ""}>{L(kt)}</a>' for kh, kt in kids) + '</div>')
        if sh == 'experience.html': return f'<a href="{sh}" class="feat{" on" if _cur(sh) else ""}">{L(st)}<span class="mtag">{"Try it" if en else "직접 해 보기"}</span></a>'
        if sh == OLD_MARKET: return f'<a href="{sh}"{_ext(sh)} class="feat mkt">{L(st)}<span class="mtag">{"Subscribe" if en else "구독·도입"}</span></a>'
        return f'<a href="{sh}"{_ext(sh)}{" class=\"on\"" if _cur(sh) and "#" not in sh else ""}>{L(st)}<span aria-hidden="true">{"↗" if _ext(sh) or "keliedu.org" in str(sh) else "›"}</span></a>'
    def _gopen(h, subs):
        if on(h): return True
        hs = [it[0] for it in subs] + [k[0] for it in subs if len(it) > 2 for k in it[2]]
        return any(_cur(x) for x in hs)
    CHEV = '<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
    mquick = ((f'<div class="mq"><a class="pri" href="experience.html">HAI Experience Center<small>Try the services hands-on</small></a>'
               f'<a href="services.html">HAI Ecosystems<small>All AI services at a glance</small></a>'
               f'<a href="demos.html">Demo videos<small>Watch and request a demo</small></a>'
               f'<a href="{OLD_MARKET}">Marketplace<small>Sign up to adopt or subscribe</small></a></div>'
               f'<p class="mnote">Detail pages are currently available in Korean.</p>') if en else
              (f'<div class="mq"><a class="pri" href="experience.html">HAI 체험관<small>서비스를 직접 눌러 보며 체험</small></a>'
               f'<a href="services.html">HAI Ecosystems<small>AI 서비스 한눈에 보기</small></a>'
               f'<a href="demos.html">전체 데모 영상<small>영상 보고 데모 신청</small></a>'
               f'<a href="{OLD_MARKET}">Marketplace<small>회원가입 후 도입·구독</small></a></div>'))
    mlinks = ('<div class="mnav-in">' + mquick + ''.join(
        f'<details class="mgrp" name="mnav"{" open" if _gopen(h, subs) else ""}><summary>{L(t)}{CHEV}</summary><div class="msub">'
        + (f'<a href="{h}" class="mall">{(L(t) + " overview") if en else (t + " 첫 화면")}<span aria-hidden="true">›</span></a>' if all(it[0] != h for it in subs) else '')
        + ''.join(_msub(it) for it in subs) + '</div></details>' for h, t, subs in MEGA)
        + ('<div class="mfoot"><a href="search.html">Search</a><a href="index.html" lang="ko">한국어</a></div></div>' if en else '<div class="mfoot"><a href="search.html">검색</a><a href="' + ('en.html' if current == 'index.html' else 'en-' + current) + '" data-lang-switch>English</a></div></div>'))
    cols = ''.join(f'<div class="mega-col" data-menu="{h}"><a class="mega-col-title" href="{h}">{L(t)}</a><ul>' + ''.join(_sub_c(it) for it in subs) + '</ul></div>' for h, t, subs in MEGA)
    mega = f'''<div class="mega" id="mega" aria-hidden="true"><div class="wrap mega-inner">
<div class="mega-intro">{('<span class="eyebrow">Hallym University KELI</span><strong>Higher-education AI<br>sharing platform</strong><p>AI education services classroom-tested at Hallym University, shared with universities and institutions. Detail pages are currently available in Korean.</p><a class="more" href="#contact">Contact us</a><a class="more" href="demos.html">All demo videos</a><a class="more feat" href="experience.html">HAI Experience Center</a>') if en else ('<span class="eyebrow">한림대학교 KELI</span><strong>고등교육 AI<br>공유 플랫폼</strong><p>한림대학교가 수업에서 검증한 AI 교육 서비스를 대학·기관과 함께 씁니다.</p><a class="more" href="join.html#inquiry">도입 문의</a><a class="more" href="demos.html">전체 데모 영상</a><a class="more feat" href="experience.html">HAI 체험관</a>')}<a class="more feat mkt" href="{OLD_MARKET}"{_ext(OLD_MARKET)}>Marketplace</a></div>
<div class="mega-cols">{cols}</div>
</div></div>'''
    return f'''<header class="hdr"><div class="wrap bar">
<a class="brand" href="{'en.html' if en else 'index.html'}" aria-label="{'KELI home' if en else 'KELI 홈'}"><img src="assets/img/keli-logo.png" alt="KELI" width="62" height="28"></a>
<nav class="nav" aria-label="{'Main menu' if en else '주요 메뉴'}">{links}</nav>
<div class="util">
<button type="button" class="ico bell" data-bell aria-label="{'News alerts' if en else '새 소식 알림'}" aria-expanded="false" hidden><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg><span class="bell-n" data-bell-n hidden></span></button>
<a class="ico txt" href="search.html" aria-label="{'Search' if en else '검색'}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></a>
 {'<a class="txt lang" href="index.html" lang="ko" aria-label="한국어">KOR</a>' if en else '<a class="txt lang" aria-label="English" href="' + ('en.html' if current == 'index.html' else 'en-' + current) + '" data-lang-switch>ENG</a>'}
<a class="btn sm" href="{'#contact' if en else 'join.html#inquiry'}">{'Contact us' if en else '도입 문의'}</a>
<button class="burger" aria-label="{'Open menu' if en else '메뉴 열기'}" aria-expanded="false" aria-controls="mnav"><svg class="b-open" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="b-close" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div></div>
<nav class="mnav" id="mnav" data-open="0" aria-label="{'Mobile menu' if en else '모바일 메뉴'}">{mlinks}</nav>
{mega}
</header><div class="dim" id="dim"></div>'''

FOOTER = f'''<footer class="ftr"><div class="wrap">
<div class="cols">
<div class="col"><strong>한림대학교 KELI 사무국</strong><span>AI교육혁신원 AI교육확산센터</span>
<span class="copy">{EMAIL} <button type="button" data-copy="{EMAIL}">복사</button></span>
<span>(24252) 강원특별자치도 춘천시 한림대학길 1</span>
<a href="{INSTA}" target="_blank" rel="noopener">Instagram @hallym_keli</a><a href="{YOUTUBE_KELI}" target="_blank" rel="noopener">YouTube KELI 사무국</a></div>
<div class="col"><strong>바로가기</strong><a href="services.html">HAI Ecosystems</a><a href="{OLD_MARKET}">Marketplace</a><a href="join.html#inquiry">도입 문의</a><a href="archive.html">아카이브</a><a href="newsletter.html">뉴스레터 구독</a></div>
<div class="col"><strong>관련 사이트</strong><a href="https://www.hallym.ac.kr" target="_blank" rel="noopener">한림대학교</a><a href="https://hallym-ai-next.foamymole15.chatgpt.site/#services" target="_blank" rel="noopener">AI교육혁신원</a><a href="https://aiadvcenter.csedu4all.com" target="_blank" rel="noopener">AI교육확산센터</a><a href="https://ai.hallym.ac.kr" target="_blank" rel="noopener">한림 AI 교육 포털</a><a href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI 활용 매뉴얼</a><a href="https://www.hiedsoftlab.com/" target="_blank" rel="noopener">에듀테크소프트랩사업단</a></div>
</div>
<div class="bot"><span>주관 한림대학교 · 후원 교육부 글로컬대학30 · © Hallym University</span><span><a href="privacy.html"><strong>개인정보처리방침</strong></a> · <a href="app.html">KELI 앱</a> · <a href="en.html">English</a> · <a href="admin.html">관리자</a></span></div>
</div></footer>'''
FOOTER_EN = f'''<footer class="ftr"><div class="wrap">
<div class="cols">
<div class="col"><strong>KELI Secretariat, Hallym University</strong><span>Center for AI Education Advancement</span>
<span class="copy">{EMAIL} <button type="button" data-copy="{EMAIL}">Copy</button></span>
<span>1 Hallymdaehak-gil, Chuncheon, Gangwon State, 24252, Republic of Korea</span>
<a href="{INSTA}" target="_blank" rel="noopener">Instagram @hallym_keli</a><a href="{YOUTUBE_KELI}" target="_blank" rel="noopener">YouTube KELI Secretariat</a></div>
<div class="col"><strong>Quick links</strong><a href="services.html">HAI Ecosystems</a><a href="{OLD_MARKET}">Marketplace</a><a href="#contact">Contact us</a><a href="archive.html">Archive</a><a href="newsletter.html">Newsletter</a></div>
<div class="col"><strong>Related sites</strong><a href="https://www.hallym.ac.kr" target="_blank" rel="noopener">Hallym University</a><a href="https://hallym-ai-next.foamymole15.chatgpt.site/#services" target="_blank" rel="noopener">Institute for AI Education Innovation</a><a href="https://aiadvcenter.csedu4all.com" target="_blank" rel="noopener">Center for AI Education Advancement</a><a href="https://ai.hallym.ac.kr" target="_blank" rel="noopener">Hallym AI Education Portal</a><a href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI User Manual</a></div>
</div>
<div class="bot"><span>Hosted by Hallym University · Supported by the Ministry of Education (Glocal University 30) · © Hallym University</span><span><a href="privacy.html"><strong>Privacy Policy</strong></a> · <a href="index.html" lang="ko">한국어</a> · <a href="admin.html">Admin</a></span></div>
</div></footer>'''

import sys as _sys
_sys.path.insert(0, os.path.join(BASE, 'gen'))
import mocks as _mocks
CSS = CSS + r"""
/* KELI 앱 새 소식 알림함 (2026-12-11) */
.bell { position: relative; border: 0; background: none; color: inherit; cursor: pointer; padding: 0; display: inline-flex; align-items: center; justify-content: center; }
.bell[hidden] { display: none !important; }
.bell-n { position: absolute; top: -6px; right: -9px; min-width: 17px; height: 17px; padding: 0 4px; border-radius: 9px; background: #e5484d; color: #fff; font-size: 11px; font-weight: 700; line-height: 17px; text-align: center; box-sizing: border-box; }
.bellp { position: fixed; z-index: 120; top: 64px; right: max(16px, calc((100vw - 1200px) / 2)); width: min(400px, calc(100vw - 24px)); max-height: min(70vh, 620px); display: flex; flex-direction: column; background: var(--bg); border: 1px solid var(--line); border-radius: 20px; box-shadow: 0 24px 60px rgba(0, 0, 0, .18); overflow: hidden; }
.bellp[hidden] { display: none; }
.bellp-h { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 16px 18px 10px; }
.bellp-h strong { font-size: 17px; } .bellp-h button { border: 0; background: none; color: var(--accent); font: inherit; font-size: 13px; font-weight: 600; cursor: pointer; }
.bellp-l { overflow-y: auto; padding: 0 8px 8px; }
.bellp-l a { display: flex; gap: 12px; align-items: flex-start; padding: 10px; border-radius: 14px; color: inherit; text-decoration: none; }
.bellp-l a:hover { background: var(--bg2); text-decoration: none; }
.bellp-l .k { flex: none; font-size: 11px; font-weight: 700; color: var(--accent); background: color-mix(in srgb, var(--accent) 10%, transparent); border-radius: 999px; padding: 3px 8px; margin-top: 2px; white-space: nowrap; }
.bellp-l .t { font-size: 14px; font-weight: 600; line-height: 1.45; display: block; } .bellp-l .d { font-size: 12px; color: var(--muted); }
.bellp-l a.new .t::after { content: ""; display: inline-block; width: 7px; height: 7px; margin-left: 6px; border-radius: 50%; background: #e5484d; vertical-align: middle; }
.bellp-f { border-top: 1px solid var(--line); padding: 12px 18px calc(12px + env(safe-area-inset-bottom)); font-size: 13px; color: var(--muted); display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.bellp-f button { flex: none; height: 34px; padding: 0 14px; border-radius: 999px; border: 0; background: var(--accent); color: #fff; font: inherit; font-size: 13px; font-weight: 600; cursor: pointer; }
.bellp-f button[aria-pressed="true"] { background: var(--bg2); color: var(--fg); }
.tab-dot { position: absolute; margin-left: 14px; margin-top: -2px; width: 8px; height: 8px; border-radius: 50%; background: #e5484d; }
html.app .apptab a { position: relative; }
@media (max-width: 860px) { .bellp { top: auto; bottom: 0; right: 0; left: 0; width: 100%; max-height: 80vh; border-radius: 20px 20px 0 0; } html.app .bellp { bottom: calc(64px + env(safe-area-inset-bottom)); } }
/* KELI 앱(PWA) — 설치 안내 띠 · 앱 창 아래 탭 메뉴 (2026-12-11) */
.appbn { background: var(--bg2); border-bottom: 1px solid var(--line); }
.appbn-in { display: flex; align-items: center; gap: 12px; padding-top: 10px; padding-bottom: 10px; }
.appbn-in img { border-radius: 10px; flex: none; }
.appbn-t { flex: 1; min-width: 0; display: flex; flex-direction: column; line-height: 1.35; }
.appbn-t strong { font-size: 15px; } .appbn-t small { font-size: 13px; color: var(--muted); }
.appbn .btn.sm { height: 36px; padding: 0 16px; font-size: 14px; }
.appbn-x { border: 0; background: none; color: var(--muted); font-size: 24px; line-height: 1; width: 32px; height: 32px; padding: 0; cursor: pointer; }
.apptab { display: none; }
html.app .apptab { display: flex; position: fixed; left: 0; right: 0; bottom: 0; z-index: 80; background: color-mix(in srgb, var(--bg) 92%, transparent); -webkit-backdrop-filter: saturate(180%) blur(20px); backdrop-filter: saturate(180%) blur(20px); border-top: 1px solid var(--line); padding: 6px 4px calc(6px + env(safe-area-inset-bottom)); }
html.app .apptab a, html.app .apptab button { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 4px 0; border: 0; background: none; color: var(--muted); font: inherit; font-size: 11px; font-weight: 600; text-decoration: none; cursor: pointer; -webkit-tap-highlight-color: transparent; }
html.app .apptab a[aria-current="page"] { color: var(--accent); }
html.app body { padding-bottom: calc(64px + env(safe-area-inset-bottom)); }
html.app .kchat-fab { bottom: calc(80px + env(safe-area-inset-bottom)); }
html.app .hdr { padding-top: env(safe-area-inset-top); }
html.app .appbn { display: none !important; }
@media (min-width: 861px) { html.app .apptab { display: none; } html.app body { padding-bottom: 0; } html.app .kchat-fab { bottom: 20px; } }
.app-hero-ic { width: 112px; height: 112px; border-radius: 26px; box-shadow: 0 18px 40px rgba(0, 91, 172, .28); margin: 0 auto 20px; display: block; }
.app-steps { counter-reset: st; list-style: none; padding: 0; margin: 0; display: grid; gap: 12px; }
.app-steps li { counter-increment: st; display: flex; gap: 12px; align-items: flex-start; font-size: 16px; line-height: 1.6; }
.app-steps li::before { content: counter(st); flex: none; width: 28px; height: 28px; border-radius: 50%; background: var(--accent); color: #fff; font-size: 14px; font-weight: 700; display: flex; align-items: center; justify-content: center; margin-top: 1px; }
.app-qr { width: 168px; height: 168px; background: #fff; border-radius: 16px; padding: 8px; border: 1px solid var(--line); }
.store-badge { display: inline-flex; align-items: center; gap: 10px; height: 52px; padding: 0 18px; border-radius: 14px; background: var(--fg); color: var(--bg); font-weight: 600; font-size: 15px; opacity: .55; }
"""
CSS = CSS + _mocks.MK_CSS
CSS = CSS + AREA_CSS   # AI 서비스 분야별 색(2026-12-26)
CSS = CSS + r"""
/* ===== 모던 정리 (2026. 12. 27. 유은님 「세련되고 모던하게」) =====
   원칙: 흰 바탕 + 가는 선(1px) 카드, 그림자는 마우스를 올릴 때만, 유리 효과·회색 덩어리 없앰,
   제목은 네이비, 강조는 KELI 파랑 하나, 분야 색은 서비스에만. 상단 메뉴 간격·분야 색·서비스 표지는 그대로 유지 */
:root { --bg2: #F5F7FB; --line: #E3E8F0; --navy: #0F1E3D; --muted: #475164;
  --font: Pretendard, "Pretendard Variable", -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif; }
body { color: #1F2937; letter-spacing: -0.003em; }
h1, h2 { font-weight: 800; letter-spacing: -0.035em; }
body { color: #141B2A; }
.sec.dark h1, .sec.dark h2, .sec.dark h3 { color: #fff; }
.eyebrow { color: var(--accent); font-size: 14px; font-weight: 700; letter-spacing: .01em; }
.sec.dark .eyebrow { color: #8FB6FF; }
.lead { color: var(--muted); }
/* 카드: 흰 바탕 + 가는 선, 같은 모양으로 통일 */
.card, .sec.alt .card, .sec.glass .card, .step, .sec.alt .step, .stat, .form, .sec.alt .form { background: #fff; border: 1px solid var(--line); box-shadow: none; }
.card, .step { border-radius: 20px; }
a.card, .stat { transition: transform .2s ease, box-shadow .2s ease, border-color .2s ease; }
a.card:hover, a.stat:hover { transform: translateY(-3px); border-color: #C9D5EA; box-shadow: 0 14px 36px rgba(15, 30, 61, .08); }
.card .k { color: var(--accent); font-weight: 700; }
/* 서비스 카드: 유리 효과 대신 흰 카드 */
.svc { background: #fff; -webkit-backdrop-filter: none; backdrop-filter: none; border: 1px solid var(--line); box-shadow: none; }
.svc[data-key]:has(.thumb.cover) { border-top: 1px solid var(--line); }
.svc:hover { background: #fff; border-color: #C9D5EA; box-shadow: 0 16px 40px rgba(15, 30, 61, .10); }
.svc .meta { border-top-color: var(--line); }
/* 수업 단계 띠: 무지개 대신 분야 색 한 가지 */
.svc[data-key] .stbar span.on { background: var(--ac, var(--accent)) !important; opacity: 1; }
.svc[data-key] .stbar span { background: #E8ECF3; opacity: 1; }
/* 단계 번호: 색 채운 동그라미로 통일 */
.step .n { display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent); color: #fff; font-size: 14px; font-weight: 800; }

/* 탭·작은 단추: 흰 바탕 + 가는 선 */
.tab, .sec.alt .tab, .sec.glass .tab { background: #fff; border: 1px solid var(--line); font-weight: 600; color: #374151; }
.tab[aria-pressed="true"], .sec.glass .tab[aria-pressed="true"] { background: var(--navy); border-color: var(--navy); color: #fff; }
.tabs .tab[data-val]:not([data-val="all"])[aria-pressed="true"] { border-color: var(--ac, var(--navy)); }
.btn.ghost, a.btn.ghost { background: #fff; color: var(--navy); box-shadow: inset 0 0 0 1px var(--line); }
.btn.ghost:hover { filter: none; box-shadow: inset 0 0 0 1px #C9D5EA; background: #F8FAFD; }
.chip, .sec.alt .chip { background: #fff; border: 1px solid var(--line); }
/* 목록 줄 */
.li { border-bottom-color: var(--line); }
.li:hover { background: #F8FAFD; text-decoration: none; }

/* 바닥글: 검정 대신 KELI 네이비 */
.ftr { background: var(--navy); color: #C3CDE0; }
.ftr strong { color: #fff; }
.ftr a { color: #C3CDE0; } .ftr a:hover { color: #fff; }
.ftr .bot { border-top-color: rgba(255,255,255,.12); color: #8F9BB5; }
.ftr .copy button { border-color: rgba(255,255,255,.22); color: #C3CDE0; }
"""
CSS = CSS + r"""
/* 「KELI란」 우주 배경 (2026-12-27 유은님 「우주처럼」): 남색 밤하늘 그라데이션 + 점 별빛(십자 별 없음) + 궤도 빛 */
.sec.space { position: relative; overflow: hidden; color: #EAF1FF; background: radial-gradient(ellipse 60% 55% at 74% 50%, rgba(70, 110, 230, .35), transparent 70%), radial-gradient(ellipse 80% 40% at 50% 110%, rgba(56, 120, 255, .22), transparent 70%), linear-gradient(160deg, #123a9e 0%, #0a1f66 45%, #06103a 100%); }
.sec.space > .wrap { position: relative; z-index: 1; }
.space-stars, .space-stars::before { position: absolute; inset: 0; pointer-events: none; }
.space-stars { background-image: radial-gradient(1.2px 1.2px at 23px 41px, rgba(255,255,255,.85), transparent 60%), radial-gradient(1px 1px at 137px 89px, rgba(255,255,255,.6), transparent 60%), radial-gradient(1.6px 1.6px at 211px 167px, rgba(190,215,255,.9), transparent 60%), radial-gradient(1px 1px at 71px 203px, rgba(255,255,255,.55), transparent 60%), radial-gradient(1.3px 1.3px at 179px 23px, rgba(255,255,255,.7), transparent 60%), radial-gradient(.9px .9px at 251px 241px, rgba(255,255,255,.5), transparent 60%); background-size: 280px 280px; opacity: .9; }
.space-stars::before { content: ""; background-image: radial-gradient(1.8px 1.8px at 60px 120px, rgba(255,255,255,.95), transparent 60%), radial-gradient(1.4px 1.4px at 330px 40px, rgba(170,205,255,.9), transparent 60%), radial-gradient(1.2px 1.2px at 210px 300px, rgba(255,255,255,.8), transparent 60%), radial-gradient(1.5px 1.5px at 420px 210px, rgba(255,255,255,.85), transparent 60%); background-size: 480px 380px; animation: space-twinkle 5s ease-in-out infinite alternate; }
@keyframes space-twinkle { from { opacity: .35; } to { opacity: 1; } }
@media (prefers-reduced-motion: reduce) { .space-stars::before { animation: none; } }
.sec.space h2 { color: #fff; }
.sec.space .eyebrow { color: #8FB6FF; }
.sec.space .lead { color: #C9D6F2; }
.sec.space .lead .hl { color: #9CC2FF; }
.sec.space .chip { background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.18); color: #EAF1FF; }
.sec.space .btn.ghost, .sec.space a.btn.ghost { background: rgba(255,255,255,.08); color: #fff; box-shadow: inset 0 0 0 1px rgba(255,255,255,.28); }
.sec.space .btn.ghost:hover { background: rgba(255,255,255,.14); }
.sec.space .more { color: #9CC2FF; }
/* 궤도: 빛나는 선과 유리 행성 */
.sec.space .orbit-svg .ring { stroke: rgba(160, 195, 255, .45); }
.sec.space .orbit-svg .spokes line { stroke: rgba(160, 195, 255, .22); }
.sec.space .ob-node { background: rgba(14, 32, 92, .72); border: 1px solid rgba(160, 195, 255, .30); color: #fff; box-shadow: 0 0 0 1px rgba(255,255,255,.04) inset, 0 12px 30px rgba(0, 6, 30, .45); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
.sec.space .ob-node span { color: #B9C8E8; }
.sec.space .ob-node .org-ic { background: rgba(255,255,255,.10); color: #9CC2FF; }
.sec.space .ob-node.src { background: #fff; color: #0F1E3D; border-color: #fff; box-shadow: 0 0 40px rgba(150, 190, 255, .45); }
.sec.space .ob-node.src span { color: #5B6475; } .sec.space .ob-node.src .org-ic { background: #E8EDF8; color: #1E3F8F; }
.sec.space .ob-core { box-shadow: 0 0 60px rgba(90, 140, 255, .65), 0 0 140px rgba(60, 110, 255, .35); }
.sec.space .ob-tag { background: rgba(10, 25, 80, .85); color: #CFE0FF; border-color: rgba(160, 195, 255, .35); }
.sec.space .kd-cycle .k { color: #B9C8E8; }
.sec.space .kd-cycle li { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); color: #fff; }
.sec.space .kd-cycle li::before { color: #9CC2FF; }
.sec.space .kd-cycle li + li::after { border-top-color: rgba(160, 195, 255, .35); }
"""
CSS = CSS + r"""
/* 조직도 우주 디자인 (2026-12-27 유은님 「더 멋있게」): 밤하늘 위 유리 카드, 빛나는 연결선 */
.sec.space .org { --accent: #8FB6FF; }
.sec.space .note, .sec.space .muted { color: #A9B8D8; }
.sec.space .org-box { background: rgba(14, 32, 92, .62); border: 1px solid rgba(160, 195, 255, .26); color: #fff; box-shadow: inset 0 1px 0 rgba(255,255,255,.06), 0 18px 40px rgba(0, 6, 30, .40); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); }
.sec.space .org-box span { color: #B9C8E8; }
.sec.space .org-box .org-ic { background: rgba(143, 182, 255, .14); color: #9CC2FF; box-shadow: 0 0 0 1px rgba(143, 182, 255, .25); }
.sec.space .org-tags b { background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.14); color: #EAF1FF; }
/* 총회: 맨 위 흰 빛 카드 */
.sec.space .org-box.top { background: linear-gradient(180deg, #ffffff, #EEF3FD); color: #0F1E3D; border-color: #fff; box-shadow: 0 0 50px rgba(150, 190, 255, .35), 0 18px 40px rgba(0, 6, 30, .35); }
.sec.space .org-box.top span { color: #4A5670; opacity: 1; }
.sec.space .org-box.top .org-ic { background: #1E3F8F; color: #fff; box-shadow: none; }
.sec.space .org-box.top .org-tags b { background: #E8EDF8; border-color: #D5DEF0; color: #0F1E3D; }
/* 운영위원회: 빛나는 테두리 */
.sec.space .org-box.mid { border: 1.5px solid rgba(143, 182, 255, .85); box-shadow: 0 0 0 4px rgba(143, 182, 255, .10), 0 0 36px rgba(110, 160, 255, .35); }
/* KELI 사무국: 깊은 파랑 + 빛 */
.sec.space .org-box.hot { background: linear-gradient(140deg, #2B5BD6, #1E3F8F 55%, #173A96); border-color: rgba(190, 215, 255, .55); box-shadow: 0 0 60px rgba(90, 140, 255, .55), 0 18px 40px rgba(0, 6, 30, .40); }
.sec.space .org-box.hot span { color: #DCE7FF; opacity: 1; }
.sec.space .org-box.hot .org-ic { background: rgba(255,255,255,.16); color: #fff; box-shadow: none; }
.sec.space .org-box.hot .org-tags b { background: rgba(255,255,255,.14); border-color: rgba(255,255,255,.22); color: #fff; }
/* 연결선 이름표 */
.sec.space .org-line b { background: rgba(10, 25, 80, .9); border-color: rgba(160, 195, 255, .35); color: #CFE0FF; }
.sec.space .org-line, .sec.space .org-row::before, .sec.space .org-row::after, .sec.space .org-row .org-box::before { filter: drop-shadow(0 0 4px rgba(143, 182, 255, .7)); }
/* 참여기관 바닥 */
.sec.space .org-base { background: rgba(255,255,255,.04); border: 1.5px dashed rgba(160, 195, 255, .40); color: #fff; }
.sec.space .org-base .org-m { color: #EAF1FF; }
.sec.space .org-base .org-ic { background: rgba(143, 182, 255, .14); color: #9CC2FF; }
"""
CSS = CSS + r"""
/* 행성 입체감 (2026-12-27 유은님 「행성처럼, universe 느낌」): 왼쪽 위 빛, 오른쪽 아래 그림자, 대기 빛 */
.sec.space { background: radial-gradient(ellipse 38% 30% at 86% 18%, rgba(140, 90, 255, .28), transparent 70%), radial-gradient(ellipse 34% 28% at 8% 85%, rgba(40, 170, 255, .18), transparent 70%), radial-gradient(ellipse 60% 55% at 74% 50%, rgba(70, 110, 230, .35), transparent 70%), linear-gradient(160deg, #123a9e 0%, #0a1f66 45%, #050c2e 100%); }
.space-stars { background-size: 220px 220px; }
.sec.space .ob-node { --p1: #8DB2FF; --p2: #2D5BD0; --p3: #0E2364; border: 0; background: radial-gradient(circle at 30% 26%, color-mix(in srgb, var(--p1) 85%, #fff) 0%, var(--p2) 34%, var(--p3) 74%, #040b2a 100%); box-shadow: inset -16px -20px 34px rgba(2, 6, 30, .62), inset 10px 12px 26px rgba(200, 225, 255, .22), 0 0 0 1px rgba(170, 200, 255, .18), 0 0 34px color-mix(in srgb, var(--p1) 45%, transparent); -webkit-backdrop-filter: none; backdrop-filter: none; }
.sec.space .ob-node span { color: #D3DEF6; }
.sec.space .ob-node strong { text-shadow: 0 1px 6px rgba(0, 6, 30, .55); }
.sec.space .ob-node .org-ic { background: rgba(255,255,255,.16); color: #fff; }
.sec.space .ob-node:nth-of-type(3) { --p1: #6FE3E0; --p2: #1C8FA8; --p3: #0A3557; }   /* 국내 대학: 청록 행성 */
.sec.space .ob-node:nth-of-type(4) { --p1: #B49BFF; --p2: #5B3FC4; --p3: #21145A; }   /* 해외 대학·기관: 보라 행성 */
.sec.space .ob-node:nth-of-type(5) { --p1: #7FC4FF; --p2: #2A6FD0; --p3: #0B2A63; }   /* 에듀테크 기업: 하늘 행성 */
.sec.space .ob-node:nth-of-type(6) { --p1: #9AA8FF; --p2: #3B48B8; --p3: #141B56; }   /* 유관기관: 남보라 행성 */
/* 한림대학교: 빛나는 흰 달 */
.sec.space .ob-node.src { background: radial-gradient(circle at 30% 26%, #ffffff 0%, #F1F5FD 38%, #C9D6EE 78%, #9FB2D8 100%); box-shadow: inset -14px -18px 30px rgba(40, 60, 120, .35), inset 8px 10px 20px rgba(255,255,255,.8), 0 0 46px rgba(170, 205, 255, .55); }
.sec.space .ob-node.src strong { text-shadow: none; }
.sec.space .ob-node.src span { color: #4A5670; } .sec.space .ob-node.src .org-ic { background: #E1E8F7; color: #1E3F8F; }
/* KELI: 가운데 큰 파란 행성 + 기울어진 고리 */
.sec.space .ob-core { background: radial-gradient(circle at 30% 25%, #A9C4FF 0%, #4A78E8 22%, #2149B8 52%, #0F2A78 82%, #08174A 100%); box-shadow: inset -24px -30px 50px rgba(2, 8, 40, .6), inset 14px 16px 36px rgba(210, 228, 255, .30), 0 0 70px rgba(90, 140, 255, .65), 0 0 150px rgba(60, 110, 255, .35); }
.sec.space .ob-core strong, .sec.space .ob-core span { text-shadow: 0 2px 10px rgba(0, 8, 40, .5); position: relative; z-index: 2; }
.sec.space .ob-core::before { inset: 50% auto auto 50%; width: 150%; height: 34%; border: 2px solid rgba(190, 212, 255, .75); border-radius: 50%; transform: translate(-50%, -50%) rotate(-16deg); box-shadow: none; filter: drop-shadow(0 0 6px rgba(140, 180, 255, .7)); animation: none; opacity: 1; z-index: 1; -webkit-mask: linear-gradient(transparent 0 50%, #000 50% 100%); mask: linear-gradient(transparent 0 50%, #000 50% 100%); }
.sec.space .orbit::before { content: ""; position: absolute; left: 50%; top: 50%; width: 54%; height: 12.24%; border: 2px solid rgba(190, 212, 255, .55); border-radius: 50%; transform: translate(-50%, -50%) rotate(-16deg); filter: drop-shadow(0 0 6px rgba(140, 180, 255, .6)); z-index: 0; pointer-events: none; }
.sec.space .ob-core { z-index: 1; } .sec.space .ob-node, .sec.space .ob-tag { z-index: 2; }
.sec.space .ob-node span { max-width: 78%; } .sec.space .ob-node.src span { max-width: 92%; }
.sec.space .ob-core::after { animation: core-pulse 3.6s ease-out infinite; }
@media (prefers-reduced-motion: reduce) { .sec.space .ob-core::after { animation: none; } }
"""
CSS = CSS + r"""
/* 조직도 universe 보강 + KELI 사무국 노란 별 (2026-12-27 유은님) */
.sec.space .org-box:not(.top):not(.hot) { background: radial-gradient(ellipse 120% 90% at 50% -10%, rgba(120, 160, 255, .22), transparent 60%), rgba(12, 28, 84, .66); }
.sec.space .org-box.mid { background: radial-gradient(ellipse 120% 90% at 50% -10%, rgba(140, 180, 255, .30), transparent 60%), rgba(14, 34, 100, .72); }
.sec.space .org-box.hot { background: radial-gradient(circle at 30% 20%, #FFF4C2 0%, #FFD45C 30%, #FBBF24 60%, #E59A0B 100%); color: #1B1405; border: 1px solid rgba(255, 236, 170, .9); box-shadow: 0 0 0 6px rgba(251, 191, 36, .12), 0 0 60px rgba(251, 191, 36, .55), 0 0 140px rgba(251, 191, 36, .28), 0 18px 40px rgba(0, 6, 30, .40); }
.sec.space .org-box.hot strong { color: #1B1405; }
.sec.space .org-box.hot span { color: #4A3608; opacity: 1; }
.sec.space .org-box.hot .org-ic { background: #1B1405; color: #FFD45C; }
.sec.space .org-box.hot .org-tags b { background: rgba(255, 255, 255, .55); border-color: rgba(120, 80, 0, .18); color: #2B1F04; }
.sec.space .org-box.hot .shine::before { background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.55) 50%, rgba(255,255,255,0) 100%); }
.sec.space .org-row .org-box.hot::before { background: linear-gradient(to bottom, #FBBF24 0 55%, transparent 55% 100%) 0 0 / 2px 12px repeat-y; }
.sec.space .org-row .org-box.hot::after { border-top-color: #FBBF24; }
@keyframes org-hot-star { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
.sec.space .org-box.hot { animation: org-hot-star 3.2s ease-in-out infinite; }
@media (prefers-reduced-motion: reduce) { .sec.space .org-box.hot { animation: none; } }
"""
CSS = CSS + r"""
/* 펼침 메뉴 글씨 한 단계 작게 (2026-12-27 유은님 「글씨를 작게 해서 가로 간격 맞춤」). 칸 시작점은 상단 메뉴에 맞춘 그대로 유지 */
@media (min-width: 1025px) { .mega-col li a { font-size: 14px; padding: 5px 0; } .mega-col ul ul a { font-size: 13px; padding: 3px 0; } .mega-col li.feat > a { font-size: 14px; } }
"""
CSS = CSS + r"""
.cl { display: inline-block; } .cl-s { display: block; text-wrap: balance; } .cl-s .cl { display: inline; } @media (min-width: 601px) { .cl-s .cl { display: inline-block; } }   /* 쉼표 단위 줄바꿈: 덩어리 안에서는 되도록 끊지 않음 */
"""
CSS = CSS + r"""
/* 게시글 목록 줄맞춤 (2026-12-27 유은님): 제목이 두 줄이 되면 둘째 줄도 제목 첫 글자 세로선에서 시작. 요약 줄은 왼쪽 끝 */
.li > span:has(> .badge):has(> .t) { display: flex; flex-wrap: wrap; align-items: baseline; column-gap: 0; min-width: 0; }
.li > span:has(> .badge):has(> .t) > .badge { flex: none; align-self: flex-start; margin-top: .2em; }
.li > span:has(> .badge):has(> .t) > .t { flex: 1 1 0; min-width: 0; }
.li > span:has(> .badge):has(> .t) > br { display: none; }
.li > span:has(> .badge):has(> .t) > .m, .li > span:has(> .badge):has(> .t) > .badge ~ :not(.t):not(.badge) { flex-basis: 100%; margin-top: 8px; }
"""
CSS = CSS + r"""
/* 휴대폰 글씨 크기 정리 (2026-12-27 유은님): 402×874 기준, 큰 글씨를 한 단계씩 줄여 한눈에 읽히게 */
@media (max-width: 600px) {
  body { font-size: 15px; line-height: 1.7; }
  h1 { font-size: 28px; } .hero h1 { font-size: clamp(26px, 7.4vw, 30px); }
  h2, h2[style*="font-size"] { font-size: 22px !important; }
  h3 { font-size: 17px; } h3[style*="font-size"] { font-size: 18px !important; }
  .lead, p.lead { font-size: 15.5px; line-height: 1.65; }
  .eyebrow { font-size: 13px; }
  a.more { font-size: 15px; }
  .btn { font-size: 14.5px; }
  .li .t { font-size: 15.5px; } .li .m, .li .d { font-size: 13px; }
  .art, .post { font-size: 15.5px; line-height: 1.8; }
  .svc .cv-name { font-size: 15.5px; } .svc p { font-size: 13.5px; }
  .walk-name { font-size: 22px !important; } .walk-tag { font-size: 14px !important; } .walk-lead { font-size: 14px !important; }
  .card p, .step p { font-size: 14.5px; }
}
/* 체험 「직접 해 보기」 휴대폰: 이음이 안내 상자와 힌트 단추가 잘리지 않게 작게, 촘촘하게 */
@media (max-width: 860px) {
  .walk-main { grid-template-rows: minmax(0, 50%) minmax(0, 1fr); }
  .walk-side { gap: 8px; padding-top: 10px; }
  .walk-side .fd-q { gap: 10px; } .walk-side .walk-av { width: 40px; height: 40px; }
  .walk-side .fd-bubble { padding: 10px 14px; }
  .walk-side .fd-bubble .fd-who { font-size: 12.5px; }
  .walk-side .fd-bubble p.walk-h { font-size: 15px; line-height: 1.5; }
  .walk-side .fd-bubble p.walk-t { font-size: 13.5px; line-height: 1.6; }
  .walk-side .walk-hint { margin-top: 6px; font-size: 13px; padding: 5px 12px; }
  .walk-side .walk-nav { padding-top: 6px; box-shadow: none; border-top: 1px solid var(--line); }
  .walk-side .walk-nav .btn { font-size: 14px; padding: 8px 16px; }
  .walk-main { grid-template-rows: minmax(0, 1fr) auto !important; } .walk-side { max-height: 50vh; max-height: 50dvh; }
  .walk-side .fd-bubble p.walk-h { text-wrap: balance; }
  .walk-shot.ui .mk { height: 100%; min-height: 0 !important; overflow-y: auto; align-content: flex-start; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; } .walk-shot.ui .mk-main { max-height: none !important; overflow: visible; }
  .walk-panel .try-head { padding-top: 10px; padding-bottom: 10px; } .walk-panel .try-head h2 { font-size: 21px !important; }
}
"""
CSS = CSS + r"""
/* 체험 목업(휴대폰): 「왼쪽 메뉴에서 …」 미션은 숨어 있던 왼쪽 메뉴를 위쪽 가로 메뉴로 보여 준다(2026-12-27) */
@container (max-width: 560px) {
  .mk:has(.mk-side [data-goal]) { flex-direction: column; flex-wrap: nowrap; }
  .mk:has(.mk-side [data-goal]) .mk-top { display: none; }
  .mk-side:has([data-goal]) { display: flex; flex-direction: row; align-items: center; width: auto; flex: none; gap: 4px; padding: 8px 10px; overflow-x: auto; scrollbar-width: none; }
  .mk-side:has([data-goal]) > :not(.mk-nav) { display: none; }
  .mk-side:has([data-goal]) .mk-nav { flex: none; width: auto; white-space: nowrap; padding: 7px 11px; }
  .mk-side:has([data-goal]) span.mk-nav { display: none; }
  .mk-tbl { display: block; max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; } .mk-tbl th, .mk-tbl td { white-space: nowrap; }
}
"""
CSS = CSS + r"""
/* 펼침 메뉴 강조 항목(2026-12-28 유은님 「눈에 잘 안 띄고 촌스러워」): 옅은 바탕 대신 진한 색을 채운 단추로 또렷하게 */
.mega-col li.feat > a, .mnav .msub > a.feat { background: #1E3F8F !important; color: #fff !important; border-radius: 10px; box-shadow: 0 1px 2px rgba(15,30,61,.18); }
.mega-col li.feat.mkt > a, .mnav .msub > a.feat.mkt { background: #0F766E !important; }
.mega-col li.feat > a:hover, .mega-col li.feat > a:focus-visible, .mnav .msub > a.feat:hover { background: #162F6B !important; }
.mega-col li.feat.mkt > a:hover, .mega-col li.feat.mkt > a:focus-visible, .mnav .msub > a.feat.mkt:hover { background: #0B5A54 !important; }
.mega-col li.feat .mtag, .mnav .msub > a.feat .mtag { background: rgba(255,255,255,.18) !important; color: #fff !important; border: 1px solid rgba(255,255,255,.45); }
.mega-intro a.more.feat.mkt, .mega-intro a.more.mkt { color: #0F766E; }
"""
CSS = CSS + r"""
.ins-h { font-size: 24px; text-align: center; margin: 0 0 20px; }
.ins-vids { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 24px 18px; max-width: 1100px; margin: 0 auto; }
.ins-vid { margin: 0; display: flex; flex-direction: column; gap: 10px; }
.ins-vid video { width: 100%; aspect-ratio: 9 / 16; background: #0F1E3D; border-radius: 14px; display: block; object-fit: cover; }
.ins-vid figcaption { display: flex; flex-direction: column; gap: 3px; text-align: center; }
.ins-vid .n { font-size: 12px; font-weight: 800; color: #1E3F8F; letter-spacing: .04em; }
.ins-vid b { font-size: 15px; line-height: 1.4; text-wrap: balance; word-break: keep-all; }
.ins-vid small { font-size: 13px; color: var(--muted); word-break: keep-all; }
@media (max-width: 980px) { .ins-vids { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 600px) { .ins-vids { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 12px; } .ins-vid b { font-size: 14.5px; } .ins-h { font-size: 21px; } }
"""
CSS = CSS + r"""
.svc-hero { margin: 0; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 30px rgba(20, 40, 80, .12); }
.svc-hero img { display: block; width: 100%; height: auto; }
@media (max-width: 640px) { .svc-hero { border-radius: 14px; } }
"""
CSS = CSS + r"""
.walk-grp.grp-h { margin: 0 0 20px; padding-bottom: 8px; }
"""
CSS = CSS + r"""
/* 행사 상세: 보도자료가 아닌 행사 안내형(2026-12-29) */
.ev-card { display: flex; gap: 28px; align-items: stretch; padding: 26px 28px; border: 1px solid var(--line); border-radius: 20px; background: #fff; }
.ev-date { flex: none; width: 132px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; border-radius: 16px; background: #1E3F8F; color: #fff; padding: 16px 8px; }
.ev-date .y { font-size: 14px; opacity: .8; font-weight: 600; } .ev-date b { font-size: 30px; font-weight: 800; letter-spacing: -.02em; line-height: 1.15; } .ev-date .w { font-size: 15px; font-weight: 700; opacity: .92; }
.ev-info { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 10px; justify-content: center; }
.ev-info dl { display: grid; grid-template-columns: 88px 1fr; gap: 8px 16px; margin: 0; font-size: 16px; }
.ev-info dt { color: var(--muted); font-weight: 600; } .ev-info dd { margin: 0; font-weight: 600; color: var(--fg); word-break: keep-all; }
.ev-pts { margin-top: 28px; } .ev-pts h2 { font-size: 22px; margin: 0 0 12px; }
.ev-pts ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.ev-pts li { position: relative; padding: 18px 18px 18px 50px; border: 1px solid var(--line); border-radius: 16px; background: #F5F7FB; font-weight: 600; line-height: 1.5; word-break: keep-all; text-wrap: pretty; }
.ev-pts li::before { content: ""; position: absolute; left: 18px; top: 20px; width: 20px; height: 20px; border-radius: 50%; background: #1E3F8F url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center / 13px no-repeat; }
.ev-gal { margin-top: 28px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; } .ev-gal.one { grid-template-columns: 1fr; }
.ev-gal figure { margin: 0; } .ev-gal img { display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover; border-radius: 14px; } .ev-gal.one img { aspect-ratio: 16 / 9; }
.ev-gal figcaption { margin-top: 6px; font-size: 14px; color: var(--muted); text-align: center; }
.ev-more { margin-top: 28px; border-top: 1px solid var(--line); padding-top: 16px; } .ev-more summary { cursor: pointer; font-weight: 700; color: #1E3F8F; list-style: none; } .ev-more summary::-webkit-details-marker { display: none; } .ev-more summary::after { content: " ▾"; } .ev-more[open] summary::after { content: " ▴"; } .ev-more .art { margin-top: 16px; }
@media (max-width: 640px) { .ev-card { flex-direction: column; gap: 16px; padding: 18px; } .ev-date { width: auto; flex-direction: row; gap: 10px; padding: 12px; } .ev-date b { font-size: 24px; } .ev-info dl { grid-template-columns: 76px 1fr; font-size: 15px; } .ev-pts ul { grid-template-columns: 1fr; } .ev-gal { grid-template-columns: 1fr; } }
"""
CSS = CSS + r"""
/* KELI 앱 화면: 안드로이드 설치 파일(APK) 내려받기 (2026-12-30) */
.apk-card { padding: 28px; border: 1px solid var(--line); border-radius: 20px; background: #fff; }
.apk-top { display: flex; align-items: center; gap: 20px; }
.apk-top img { flex: none; border-radius: 18px; }
.apk-top > div { flex: 1; min-width: 0; }
.apk-k { display: block; font-size: 14px; font-weight: 700; color: #1E3F8F; }
.apk-top h2 { margin: 4px 0 6px; font-size: 26px; word-break: keep-all; }
.apk-i { margin: 0; color: var(--muted); font-size: 15px; }
.apk-btn { flex: none; height: 52px; padding: 0 28px; font-size: 17px; }
.apk-steps { list-style: none; margin: 24px 0 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; counter-reset: apk; }
.apk-steps li { counter-increment: apk; padding: 18px; border-radius: 16px; background: #F5F7FB; font-size: 15px; line-height: 1.55; word-break: keep-all; text-wrap: pretty; }
.apk-steps li b { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 16px; color: var(--fg); }
.apk-steps li b::before { content: counter(apk); display: inline-grid; place-items: center; width: 24px; height: 24px; border-radius: 50%; background: #1E3F8F; color: #fff; font-size: 13px; font-weight: 800; }
.apk-note { display: flex; gap: 4px; margin: 16px 0 0; font-size: 14px; line-height: 1.6; color: #C62828; word-break: keep-all; }
.apk-i span { white-space: nowrap; } .apk-i .sep { margin: 0 6px; color: #9AA3B2; }
.apk-steps i { font-style: normal; white-space: nowrap; }
@media (max-width: 640px) { .apk-card { padding: 20px; } .apk-top { flex-wrap: wrap; gap: 14px; } .apk-top img { width: 56px; height: 56px; } .apk-top h2 { font-size: 21px; } .apk-btn { width: 100%; text-align: center; } .apk-steps { grid-template-columns: 1fr; } }
"""
CSS_V = hashlib.md5(CSS.encode('utf-8')).hexdigest()[:8]
ADMIN_V = hashlib.md5(b''.join(open(os.path.join(BASE, 'gen', f), 'rb').read() for f in ('admin.js', 'templates.js'))).hexdigest()[:8]   # 관리자 화면은 admin.js·templates.js 가 바뀔 때마다 새로 받게
import time as _time
BUILD = hex(int(_time.time()))[2:]   # 배포(생성) 시각 → 브라우저에 저장된 옛 페이지를 새 버전으로 바꾸는 데 씀
JS_V = hashlib.md5((JS + open(os.path.join(BASE, 'gen', 'chat.js'), encoding='utf-8').read() + open(os.path.join(BASE, 'gen', 'track.js'), encoding='utf-8').read()).encode('utf-8')).hexdigest()[:8]   # 챗봇·통계 스크립트까지 포함한 해시

def chat_widget(fname):
    en = fname == 'en.html'
    T = (dict(name='Iru-mi', sub='KELI mascot · AI guide', face='media/mascot/irumi.png', lang='Language', close='Close', ph='Ask me anything', q='Question', send='Send',
              note='Answers are generated by AI from this site. Please confirm details with the secretariat (contact@keliedu.org).', fab='Ask Iru-mi') if en else
         dict(name='이음이', sub='KELI 사무국 마스코트 · AI 안내', face='media/mascot/eumi.png', lang='언어', close='닫기', ph='무엇이든 물어보세요', q='질문', send='보내기',
              note='AI가 사이트 내용을 바탕으로 답해요. 정확한 사항은 사무국(+82 033-248-3246, 3242, 3044)로 전화해 주세요.', fab='이음이에게 물어보기'))
    return f'''<div class="kchat" id="kchat" data-lang="{'en' if en else 'ko'}" hidden>
<div class="kc-head"><img class="kc-face" src="{T['face']}" alt=""><div class="kc-who"><strong class="kc-name">{T['name']}</strong><span class="kc-sub">{T['sub']}</span></div><div class="kc-lang" role="group" aria-label="{T['lang']}"><button type="button" data-lang="ko" aria-pressed="{'false' if en else 'true'}" lang="ko">한국어</button><button type="button" data-lang="en" aria-pressed="{'true' if en else 'false'}">EN</button></div><button type="button" class="kc-x" aria-label="{T['close']}">✕</button></div>
<div class="kc-body" aria-live="polite"></div>
<div class="kc-quick"></div>
<form class="kc-form"><input class="kc-in" type="text" autocomplete="off" placeholder="{T['ph']}" aria-label="{T['q']}"><button type="submit" class="kc-send" aria-label="{T['send']}">↑</button></form>
<p class="kc-note">{T['note']}</p>
</div>
<button type="button" class="kchat-fab" id="kchat-fab" aria-label="{T['fab']}" aria-expanded="false"><img src="{T['face']}" alt=""><span class="kc-hi">{T['fab']}</span></button>'''

SEO = SITE_CFG.get('seo') or {}
KEYWORDS = 'KELI, 켈리, 한림대학교 KELI, 한림대 KELI, KELI 플랫폼, 고등교육 AI 공유 플랫폼, AI 교육 서비스, HAI Ecosystems, 에듀테크, 글로컬대학30, K-University AI EdTech and Learning Initiative'
KEYWORDS_EN = 'KELI, Hallym University, K-University AI EdTech and Learning Initiative, higher-education AI sharing platform, AI education services, HAI Ecosystems, EdTech, Glocal University 30'
OG_IMAGE = SITE_URL + 'assets/img/og.png'
NOINDEX = {'admin.html', 'search.html', 'offline.html'}

def seo_title(fname, title):
    """검색 결과에 '한림대학교'와 'KELI 플랫폼'이 함께 보이도록 제목을 다듬는다."""
    if fname == 'index.html': return '한림대학교 KELI 플랫폼 | 고등교육 AI 공유 플랫폼'
    if fname == 'en.html': return 'KELI | Hallym University Higher-Education AI Sharing Platform'
    if fname == 'admin.html': return title
    m = re.match(r'^(.*?)\s*·\s*KELI( 아카이브| 공지사항| 플랫폼| Marketplace)?$', title)
    if m:
        return f'{m.group(1)} | KELI{m.group(2) or " 플랫폼"} · 한림대학교'
    if title.startswith('KELI '):          # 'KELI 소개', 'KELI Marketplace'
        return f'{title} | 한림대학교 KELI 플랫폼'
    return f'{title} | KELI 플랫폼 · 한림대학교'

def jsonld(fname, desc):
    if fname not in ('index.html', 'en.html'): return ''
    en = fname == 'en.html'
    org = {
        '@context': 'https://schema.org', '@type': 'Organization',
        'name': 'Hallym University KELI' if en else '한림대학교 KELI 플랫폼',
        'alternateName': ['KELI', 'K-University AI EdTech and Learning Initiative', 'KELI Platform'] if en
                         else ['KELI', 'KELI 플랫폼', '한림대 KELI', '켈리', 'K-University AI EdTech and Learning Initiative'],
        'url': SITE_URL, 'logo': SITE_URL + 'assets/img/keli-logo.png', 'image': OG_IMAGE,
        'description': desc,
        'email': EMAIL, 'telephone': '+82 033-248-3246, 3242, 3044',
        'address': {'@type': 'PostalAddress', 'streetAddress': '한림대학길 1', 'addressLocality': '춘천시', 'addressRegion': '강원특별자치도', 'postalCode': '24252', 'addressCountry': 'KR'},
        'parentOrganization': {'@type': 'CollegeOrUniversity', 'name': 'Hallym University' if en else '한림대학교', 'url': 'https://www.hallym.ac.kr'},
        'sameAs': [INSTA, YOUTUBE_KELI],
    }
    site = {
        '@context': 'https://schema.org', '@type': 'WebSite',
        'name': 'KELI' if en else 'KELI 플랫폼', 'alternateName': 'Hallym University KELI' if en else '한림대학교 KELI 플랫폼',
        'url': SITE_URL, 'inLanguage': 'en' if en else 'ko',
        'publisher': {'@type': 'Organization', 'name': 'KELI Secretariat, Hallym University' if en else '한림대학교 KELI 사무국'},
        'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE_URL + 'search.html?q={search_term_string}'}, 'query-input': 'required name=search_term_string'},
    }
    return ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (org, site))

def seo_head(fname, title, desc):
    en = fname == 'en.html'
    url = SITE_URL + ('' if fname == 'index.html' else fname)
    bits = [f'<link rel="canonical" href="{url}">']
    if fname in NOINDEX:
        bits.append('<meta name="robots" content="noindex, nofollow">')
    else:
        bits.append('<meta name="robots" content="index, follow, max-image-preview:large">')
        bits.append(f'<meta name="keywords" content="{KEYWORDS_EN if en else KEYWORDS}">')
    if SEO.get('google'): bits.append(f'<meta name="google-site-verification" content="{E(SEO["google"])}">')
    if SEO.get('naver'): bits.append(f'<meta name="naver-site-verification" content="{E(SEO["naver"])}">')
    bits += [
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{"KELI · Hallym University" if en else "KELI 플랫폼 · 한림대학교"}">',
        f'<meta property="og:title" content="{E(title)}">',
        f'<meta property="og:description" content="{E(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{OG_IMAGE}">',
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{"en_US" if en else "ko_KR"}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{E(title)}">',
        f'<meta name="twitter:description" content="{E(desc)}">',
        f'<meta name="twitter:image" content="{OG_IMAGE}">',
        '<link rel="icon" type="image/png" sizes="64x64" href="assets/img/favicon.png">',
        '<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">',
        # KELI 앱(PWA): 홈 화면에 설치 · 앱 창으로 열기 (2026-12-11 유은님 지시)
        '<link rel="manifest" href="manifest.webmanifest">',
        '<meta name="theme-color" content="#ffffff">',
        '<meta name="mobile-web-app-capable" content="yes">',
        '<meta name="apple-mobile-web-app-capable" content="yes">',
        '<meta name="apple-mobile-web-app-status-bar-style" content="default">',
        f'<meta name="apple-mobile-web-app-title" content="KELI">',
        '<meta name="application-name" content="KELI">',
    ]
    if fname in ('index.html', 'en.html'):
        bits += [f'<link rel="alternate" hreflang="ko" href="{SITE_URL}">', f'<link rel="alternate" hreflang="en" href="{SITE_URL}en.html">', f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}">']
    return '\n'.join(bits) + jsonld(fname, desc)

# 새로 배포했는데 브라우저가 저장해 둔 옛 페이지(최대 10분)를 보여 주면, 한 번만 새 버전으로 다시 불러온다
STALE_JS = ("<script>(function(){var B='" + BUILD + "';try{fetch('/assets/build.txt?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.text():''})"
            ".then(function(t){t=(t||'').trim();if(!/^[0-9a-f]{6,12}$/.test(t)||t<=B)return;var k='keli-rl-'+t;try{if(sessionStorage.getItem(k))return;sessionStorage.setItem(k,'1')}catch(e){return}"
            "fetch(location.href,{cache:'reload'}).then(function(){location.reload()})}).catch(function(){})}catch(e){}})();</script>")

# ------------------------------------------------------------------ KELI 앱(PWA): 앱 창에서만 보이는 아래 탭 메뉴 · 휴대폰 브라우저에서 보이는 설치 안내 띠 (2026-12-11)
_TAB_ICON = {
    'home': '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20h5v-6h4v6h5V9.5"/>',
    'svc': '<rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/>',
    'try': '<path d="M9 3h6"/><path d="M10 3v6.5L4.6 18.4A1.7 1.7 0 0 0 6.1 21h11.8a1.7 1.7 0 0 0 1.5-2.6L14 9.5V3"/><path d="M7.5 15h9"/>',
    'news': '<path d="M4 5h13v14a2 2 0 0 0 2 2H6a2 2 0 0 1-2-2z"/><path d="M17 9h3v10a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5M8 17h3"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
}
def app_tabbar(fname):
    en = fname == 'en.html' or fname.startswith('en-')
    def on(keys): return ' aria-current="page"' if any(fname == k or fname.startswith(k) for k in keys) else ''
    items = [('index.html', 'home', 'Home' if en else '홈', ['index.html', 'en.html']), ('services.html', 'svc', 'Services' if en else '서비스', ['service', 'curriculum']),
             ('experience.html', 'try', 'Try' if en else '체험관', ['experience']), ('news.html', 'news', 'News' if en else '소식', ['news', 'notice', 'event', 'press', 'newsletter', 'videos', 'insight'])]
    ic = lambda k: f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_TAB_ICON[k]}</svg>'
    a = ''.join(f'<a href="{h}"{on(ks)}>{ic(k)}<span>{t}</span>' + ('<i class="tab-dot" data-bell-dot hidden></i>' if k == 'news' else '') + '</a>' for h, k, t, ks in items)
    return f'<nav class="apptab" aria-label="{"App menu" if en else "앱 메뉴"}">{a}<button type="button" data-app-menu>{ic("menu")}<span>{"Menu" if en else "전체 메뉴"}</span></button></nav>'
def app_banner(fname):
    if fname == 'app.html': return ''
    en = fname == 'en.html' or fname.startswith('en-')
    return ('<div class="appbn" hidden><div class="wrap appbn-in"><img src="assets/img/app/icon-192.png" alt="" width="40" height="40">'
            f'<span class="appbn-t"><strong>{"KELI app" if en else "KELI 앱"}</strong><small data-appbn-msg>{"Add KELI to your home screen" if en else "홈 화면에 설치하고 앱처럼 쓰세요"}</small></span>'
            f'<button type="button" class="btn sm" data-app-install>{"Install" if en else "설치"}</button>'
            f'<button type="button" class="appbn-x" data-appbn-close aria-label="{"Close" if en else "닫기"}">×</button></div></div>')

def doc(fname, title, body, desc='한림대학교 KELI 플랫폼(K-University AI EdTech and Learning Initiative)은 한림대가 개발하고 수업에서 검증한 AI 교육 서비스 HAI Ecosystems를 국내외 대학·기관에 제공하고 함께 확산하는 고등교육 AI 공유 플랫폼입니다.', skeleton=True):
    title = seo_title(fname, title)
    head_bits = f"""<title>{E(title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="color-scheme" content="light">
<meta name="description" content="{E(desc)}">
{seo_head(fname, title, desc)}
<link rel="stylesheet" href="assets/fonts/pretendard-static/pretendard-static.css">
<link rel="stylesheet" href="assets/site.css?v={CSS_V}">{'' if fname == 'admin.html' else STALE_JS}"""
    is_admin = fname == 'admin.html'
    inner = f"""{head_bits}
{'' if is_admin else header(fname)}
{'' if is_admin else app_banner(fname)}
<main id="main"{' class="cms-root"' if is_admin else ''}>
{body}
</main>
{'' if is_admin else (FOOTER_EN if fname == 'en.html' else FOOTER)}
{'' if is_admin else app_tabbar(fname)}
{'' if is_admin or not BOT.get('enabled', True) else chat_widget(fname)}<script>window.KELI_HIDDEN={json.dumps({k: [str(x) for x in HIDDEN.get(k, [])] for k in ('events', 'press', 'videos', 'unn', 'services')}, ensure_ascii=False)};window.KELI_SVC_EXTRA={json.dumps(list(SVC_EXTRA))};window.KELI_API={json.dumps(((SITE_CFG.get('admin') or {}).get('api') or '').strip())};</script>
<script src="assets/site.js?v={JS_V}"></script>{'<script src="assets/templates.js?v=' + ADMIN_V + '"></script><script src="assets/admin.js?v=' + ADMIN_V + '"></script>' if fname == 'admin.html' else ''}"""
    if not skeleton:
        return inner
    return f"""<!doctype html>
<html lang="{'en' if fname == 'en.html' else 'ko'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{inner}
</body>
</html>
""".replace(f'<link rel="stylesheet" href="assets/site.css?v={CSS_V}">', f'<link rel="stylesheet" href="assets/site.css?v={CSS_V}">\n</head>\n<body>', 1)

# ------------------------------------------------------------------ 줄바꿈 정리
# 규칙: (1) 문장은 마침표(.!?) 뒤에서 줄을 바꾼다 → <br>
#       (2) 단어·어절·조사 중간에서는 절대 끊지 않는다 → 단어결합자(U+2060)
#           - 가운뎃점(대학·기관), 하이픈(HAI-AI, K-University)
#           - 영문·숫자·닫는괄호·따옴표 뒤에 바로 붙는 조사((화)에, "기업"으로, KELI는)
#           - 날짜 표기(2026. 10. 20.)는 줄바꿈 없는 공백으로 묶는다
#       (3) 1개 교과목 × 1개 서비스 × 1개 학기 같은 수량 표현은 숫자와 단위명사를 묶는다
WJ = '⁠'
_SKIP = re.compile(r'(<title>.*?</title>|<script\b.*?</script>|<style\b.*?</style>|<textarea\b.*?</textarea>|<select\b.*?</select>|<div class="crumb">.*?</div>)', re.S)
_TXT = re.compile(r'>([^<]+)<')
_ABBR = {'dr', 'mr', 'mrs', 'ms', 'prof', 'e.g', 'i.e', 'vs', 'etc', 'no', 'inc', 'ltd', 'co', 'univ', 'st', 'jr', 'sr', 'fig', 'vol', 'pp', 'cf', 'al'}
_SENT = re.compile(r'(?<=[가-힣A-Za-z\)\]」』”’"\'])([.!?])\s+(?=[^\s(\[])')
_SENT_TAG = re.compile(r'(?<=[가-힣\)\]」』”’"\'])([.!?])\s+(?=<(?:a|span|strong|em|b|i)\b)')

_EN_FN = re.compile(r'\b(a|an|the|of|to|in|for|and|or|but|with|by|on|at|as|from|into|is|are|be|per|via|its|our|their)\s+(?=[A-Za-z0-9(\["])', re.I)

_ENT = {'&middot;': '\u00b7', '&hellip;': '\u2026', '&lsquo;': '\u2018', '&rsquo;': '\u2019', '&ldquo;': '\u201c', '&rdquo;': '\u201d', '&nbsp;': '\u00a0', '&#39;': "'"}
def _join_words(t, en=False):
    for k, v in _ENT.items():                                                        # 외부 글의 엔티티를 실제 글자로
        t = t.replace(k, v)
    t = re.sub(r'(?<=\d\.) (?=\d)', ' ', t)                                    # 2026. 10. 20.
    t = re.sub(r'(?<=\d개) (?=(?:교과목|서비스|학기))', ' ', t)                   # 1개 교과목 × 1개 학기
    if en:  # 영문: 관사·전치사·접속사 뒤에서 줄이 끊기지 않게(줄은 접속사 '앞'에서 바뀜) + 숫자와 단위 결합
        t = _EN_FN.sub(lambda m: m.group(1) + '\u00a0', t)
        t = re.sub(r'(?<=\d) (?=(?:universities|companies|services|courses|semester|course|service)\b)', '\u00a0', t)
        t = re.sub(r'\(([A-Za-z-]+) ([A-Za-z-]+)\)', lambda m: '(' + m.group(1) + '\u00a0' + m.group(2) + ')', t)   # (HAI Ecosystems)
    t = t.replace('·', WJ + '·' + WJ)                                   # 대학·기관
    if not en: t = re.sub(r'(?<![A-Za-z])AI (?=(?:튜터|시대|교육|서비스|활용|리터러시|기반|에듀테크|교수|학습|윤리|도구)(?![A-Za-z]))', 'AI\u00a0', t)   # 「AI 튜터」처럼 붙여 읽는 말은 한 덩어리(2026-12-28)
    t = re.sub(r'(?<=[A-Za-z0-9가-힣])-(?=[A-Za-z0-9가-힣])', WJ + '-' + WJ, t)         # HAI-AI, K-에듀테크
    t = t.replace('\u2026', WJ + '\u2026' + WJ)                                          # 출범…AI
    t = re.sub(r'(?<=[▲■●◆▶※])\s*', WJ, t)                                               # ▲항목              # HAI-AI, K-University
    t = re.sub(r'(?<=\S)([–—~])(?=\S)', lambda m: WJ + m.group(1) + WJ, t)           # 한림대학교–춘천교육대학교, 09:30~17:00
    t = re.sub(r'(?<=[A-Za-z0-9\)\]」』”’"\'%])(?=[가-힣])', WJ, t)                 # (화)에, "기업"으로, KELI는
    t = re.sub(r'(?<=[가-힣A-Za-z0-9])(?=[\(\[「『])', WJ, t)                       # 도입(유상·협의)
    return t

def _break_sentences(t):
    def rep(m):
        tok = re.search(r'([A-Za-z.]+)$', t[:m.start()])
        if tok:
            w = tok.group(1).lower().rstrip('.')
            if w in _ABBR or len(w) == 1:
                return m.group(0)
        return m.group(1) + '<br>'
    return _SENT.sub(rep, t)

# 쉼표 단위 줄바꿈 (2026-12-27 유은님 「콤마를 기준으로 줄바꿈, 플랫폼 모두에」):
# 제목·소개 문장에서 쉼표로 나뉜 덩어리를 한 줄 단위(inline-block)로 묶어, 줄이 바뀔 때는 쉼표 뒤에서만 바뀌게 한다.
_CL_TAG = re.compile(r'(<(?P<t>p(?= class="lead")|h1|h2|h3)(?: [^>]*)?>)(.*?)(</(?P=t)>)', re.S)
def _cl_balanced(t):
    opens = re.findall(r'<([a-z0-9]+)(?:\s[^>]*)?>', t); closes = re.findall(r'</([a-z0-9]+)>', t)
    opens = [o for o in opens if o not in ('br', 'img', 'wbr')]
    return sorted(opens) == sorted(closes)
# 줄바꿈(2026-12-28 유은님 「줄바꿈 원칙대로」): ① 문장이 여럿이면 문장마다 줄을 바꾼다 ② 긴 문장은 이어 주는 말(~며, ~고, ~서, 등) 뒤 쉼표에서만 바꾼다.
#   「AI와 정보, 지능을」처럼 낱말을 나열하는 쉼표에서는 끊지 않는다
_CL_SENT = re.compile(r'(?<=[다요]\.)\s+(?=\S)')
_CL_CLAUSE = re.compile(r'(며|고|서|면|등|지만|는데|어|아|여|해|도|니|든|나)$')
def _cl_plain(x): return re.sub(r'<[^>]+>', '', x)
def _cl_sentence(x):
    if len(_cl_plain(x)) < 34 or ', ' not in x: return x
    parts = x.split(', ')
    if not all(_cl_balanced(p) for p in parts): return x
    out, cur = [], parts[0]
    for nx in parts[1:]:
        left = _cl_plain(cur).strip()
        if _CL_CLAUSE.search(left) and len(left) >= 8 and len(_cl_plain(nx)) >= 8:
            out.append(cur + ','); cur = nx
        else:
            cur = cur + ', ' + nx
    out.append(cur)
    return x if len(out) < 2 else ' '.join(f'<span class="cl">{y}</span>' for y in out)
def comma_lines(html_):
    def rep(m):
        open_, inner, close = m.group(1), m.group(3), m.group(4)
        if '<br' in inner or 'class="cl"' in inner: return m.group(0)
        sents = _CL_SENT.split(inner.strip())
        if len(sents) > 1 and all(_cl_balanced(x) for x in sents):
            return open_ + ' '.join(f'<span class="cl cl-s">{_cl_sentence(x)}</span>' for x in sents) + close
        y = _cl_sentence(inner)
        return m.group(0) if y == inner else open_ + y + close
    return _CL_TAG.sub(rep, html_)

def nb(html_, en=False):
    out = []
    for i, seg in enumerate(_SKIP.split(html_)):
        if i % 2 == 1:   # title/script/style/textarea/select: <br> 없이 결합자만
            if seg.startswith('<select'):   # <title>은 검색엔진이 읽으므로 결합자 없이 그대로 둔다
                seg = _TXT.sub(lambda m: '>' + _join_words(m.group(1), en) + '<', seg)
            out.append(seg)
            continue
        seg = _TXT.sub(lambda m: '>' + _break_sentences(_join_words(m.group(1), en)) + '<', seg)
        seg = _SENT_TAG.sub(lambda m: m.group(1) + '<br>', seg)
        out.append(seg)
    return ''.join(out)

PAGES = []   # (파일명, lastmod 또는 None) — sitemap.xml 재료

def _lastmod(fname):
    """상세 글은 글의 날짜를 lastmod 로. 그 밖의 페이지는 비워 둔다(매일 다시 만들어도 날짜가 바뀌지 않도록)."""
    m = re.match(r'(archive|notice)-(.+)\.html$', fname)
    if not m: return None
    src = ARCHIVE if m.group(1) == 'archive' else NOTICES
    for it in src:
        if str(it.get('id')) == m.group(2):
            d = re.sub(r'[^0-9]', '', str(it.get('date', '')))[:8]
            return f'{d[:4]}-{d[4:6]}-{d[6:8]}' if len(d) == 8 else None
    return None

def write(fname, title, body, desc=None):
    kw = {'desc': desc} if desc else {}
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(nb(comma_lines(doc(fname, title, body, **kw))))
    if fname not in NOINDEX: PAGES.append((fname, _lastmod(fname)))

def write_sitemap():
    pages = [('index.html', None)] + [p for p in PAGES if p[0] != 'index.html']
    seen = set(); rows = []
    for f, lm in pages:
        if f in seen: continue
        seen.add(f)
        loc = SITE_URL + ('' if f == 'index.html' else f)
        pr = '1.0' if f == 'index.html' else ('0.8' if f in ('about.html', 'services.html', 'join.html', 'archive.html', 'news.html', 'en.html') else ('0.6' if '-' not in f else '0.5'))
        rows.append(f'<url><loc>{E(loc)}</loc>' + (f'<lastmod>{lm}</lastmod>' if lm else '') + f'<priority>{pr}</priority></url>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /admin.html\nDisallow: /search.html\n\nSitemap: {SITE_URL}sitemap.xml\n')
    return len(rows)

def status_badge(s):
    if not s['status']: return ''
    t, c = STATUS[s['status']]
    return f'<span class="badge {c}">{t}</span>'

def svc_thumb(s, lazy=True):
    """서비스 그림: 포털에 등록된 화면 캡처 → 없으면 사무국 그림(로고 PNG는 여백 두고 표시) → 없으면 글자"""
    lz = ' loading="lazy"' if lazy else ''
    if s.get('icon'):
        return f'<div class="thumb"><img src="{E(s["icon"])}" alt="{E(s["name"])} 화면"{lz}></div>'
    if s.get('img'):
        logo = ' logo' if s['img'].endswith('.png') else ''
        return f'<div class="thumb{logo}"><img src="assets/img/services/{s["img"]}" alt="{E(s["name"])} 화면"{lz}></div>'
    return f'<div class="thumb"><span class="word">{E(s["name"])}</span></div>'

def svc_cover(s):
    """서비스 카드 표지: 분야 색 바탕 + 서비스 이름 + 짧은 한글 설명 (체험관 카드와 같은 모양, 2026. 12. 26. 유은님 지시)"""
    tag = walk_tag(s['name']) or s.get('one', '')
    soon = '<span class="walk-soon">준비 중</span>' if s.get('status') == 'soon' else ''
    return (f'<div class="thumb cover">{soon}'
            f'<strong class="cv-name">{E(s["name"])}</strong>' + (f'<span class="cv-tag">{E(tag)}</span>' if tag else '') + '</div>')

def svc_card(s):
    note = f' <small class="muted">{E(s["note"])}</small>' if s.get('note') else ''
    return f'''<a class="svc" href="service-{s['slug']}.html" data-key="{E(s['area'])}">{svc_cover(s)}<div class="body">{f'<small class="muted">{E(s["note"])}</small>' if s.get('note') else ''}<p>{E(s.get('head') or s.get('one') or '')}</p><div class="meta"><span class="k">{E(AREA_LABEL.get(s['area'], s['area']))}</span>{status_badge(s)}</div>{stage_bar(s)}</div></a>'''

def tabs(name, items, all_label='전체'):
    btns = f'<button type="button" class="tab" data-val="all" aria-pressed="true">{all_label}</button>' + ''.join(f'<button type="button" class="tab" data-val="{k}" aria-pressed="false">{v}</button>' for k, v in items)
    return f'<div class="tabs" role="group" aria-label="분류" data-tabs="{name}">{btns}</div>'

def crumb(*items):
    parts = ['<a href="index.html">홈</a>']
    for h, t in items:
        parts.append('›'); parts.append(f'<a href="{h}">{E(t)}</a>' if h else f'<span>{E(t)}</span>')
    return '<div class="wrap"><div class="crumb">' + ' '.join(parts) + '</div></div>'

def steps4():
    return '''<div class="steps">
<div class="step"><span class="n">1</span><strong>문의</strong><p>도입 문의 폼 또는 사무국 이메일로 기관명·관심 서비스·적용 교과목을 알려 주세요.</p></div>
<div class="step"><span class="n">2</span><strong>상담·시연</strong><p>사무국이 무상으로 서비스를 시연하고 적용 방법을 안내합니다.</p></div>
<div class="step"><span class="n">3</span><strong>시범 도입</strong><p>실제 수업에 적용해 효과를 확인합니다.</p></div>
<div class="step"><span class="n">4</span><strong>정식 도입</strong><p>교과목·범위·기간을 정해 운영하며 이용 조건은 사무국과 협의합니다.</p></div>
</div>'''

# ------------------------------------------------------------------ 수업 6단계 배치: HAI 활용 매뉴얼(haimanual.csedu4all.com) 기준
STAGE_NO = {k: f'{i+1:02d}' for i, (k, _) in enumerate(STAGES)}
STAGE_CLS = {k: f's{i+1}' for i, (k, _) in enumerate(STAGES)}

def stage_bar(s):
    """카드용 6칸 색 띠: 맡는 단계만 색, 나머지는 연회색"""
    return '<div class="stbar" aria-label="수업 단계">' + ''.join(f'<span class="{STAGE_CLS[k]}{" on" if k in s["stage"] else ""}" title="{v}"></span>' for k, v in STAGES) + '</div>'

# ------------------------------------------------------------------ 외부 글 재디자인: 가져온 본문을 KELI 스타일 블록으로
_MARK = re.compile(r'^\s*[■□▲△●○◆◇▶▷※★☆]\s*')
_KV = re.compile(r'^\s*([^:：]{1,14}?)\s*[:：]\s*(\S.*)$', re.S)
_CAP = re.compile(r'^\s*(?:&lt;|<|\[|\(|【)?\s*사진\s*\d*\s*[:：]?\s*(.*?)\s*(?:&gt;|>|\]|\)|】)?\s*$', re.S)

def _inner_text(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()

def _clean_inline(h):
    """문단 안쪽 HTML: 허용 태그만 남은 상태. 앞뒤 공백·줄바꿈 정리"""
    return re.sub(r'\s+', ' ', h).strip()

def restyle(body_html, kind='event'):
    """<p>·<ul>·<img>로 된 본문을 lead · 핵심 요약 · 소제목 · 핵심 정보(kv) · 점 목록 · 그림(캡션) 블록으로 바꿈"""
    if not body_html:
        return ''
    toks = re.findall(r'<(p|ul|ol|h3|h4|blockquote|table)\b[^>]*>(.*?)</\1>', body_html, flags=re.S)
    out, pending_fig, summary, lead_done, seen_heading = [], None, [], False, False
    def flush_summary():
        nonlocal summary
        if summary:
            out.append('<div class="art-sum"><span class="k">핵심 요약</span><ul class="art-ul">' + ''.join(f'<li>{s}</li>' for s in summary) + '</ul></div>')
            summary = []
    for tag, inner in toks:
        inner = _clean_inline(inner)
        text = _inner_text(inner)
        if tag in ('h3', 'h4'):
            flush_summary(); out.append(f'<h2 class="art-h">{_MARK.sub("", inner).strip()}</h2>'); seen_heading = True; continue
        if tag == 'table':
            flush_summary(); out.append(f'<div class="tbl-wrap"><table class="tbl art-tbl">{inner}</table></div>'); continue
        if tag in ('ul', 'ol'):
            flush_summary()
            lis = [_clean_inline(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', inner, flags=re.S)]
            lis = [x for x in lis if _inner_text(x)]
            if not lis:
                continue
            kv = [(_KV.match(_inner_text(x)), x) for x in lis]
            if len(lis) >= 2 and sum(1 for m, _ in kv if m) >= max(2, int(len(lis) * 0.6)):
                rows = ''
                for m, x in kv:
                    if m:
                        rows += f'<dt>{html.escape(m.group(1).strip())}</dt><dd>{html.escape(m.group(2).strip())}</dd>'
                    else:
                        rows += f'<dt></dt><dd>{x}</dd>'
                out.append(f'<dl class="art-kv">{rows}</dl>')
            else:
                out.append(f'<{tag} class="art-ul">' + ''.join(f'<li>{x}</li>' for x in lis) + f'</{tag}>')
            continue
        # p / blockquote
        if not text and '<img' not in inner:
            continue
        img = re.search(r'<img[^>]+>', inner)
        if img:
            flush_summary()
            if pending_fig: out.append(pending_fig)
            pending_fig = f'<figure class="art-fig">{img.group(0)}</figure>'
            rest = _inner_text(inner.replace(img.group(0), ''))
            if rest:
                pending_fig = pending_fig.replace('</figure>', f'<figcaption>{html.escape(rest)}</figcaption></figure>')
            continue
        cap = _CAP.match(text)
        if cap and pending_fig and len(text) < 120:
            out.append(pending_fig.replace('</figure>', f'<figcaption>{html.escape(cap.group(1))}</figcaption></figure>')); pending_fig = None
            continue
        if pending_fig:
            out.append(pending_fig); pending_fig = None
        bold_only = re.fullmatch(r'\s*<(strong|b)>(.*?)</\1>\s*', inner, flags=re.S)
        if (_MARK.match(text) and len(text) <= 40) or (bold_only and len(text) <= 40):
            flush_summary()
            t = _MARK.sub('', text).strip().rstrip(':：')
            out.append(f'<h2 class="art-h">{html.escape(t)}</h2>'); seen_heading = True
            continue
        if text.count('▲') >= 2:                                                  # "▲A ▲B ▲C" 나열 → 목록
            flush_summary()
            head, *parts = re.split(r'\s*▲\s*', inner)
            parts = [x.strip() for x in parts if _inner_text(x)]
            if _inner_text(head):
                out.append(f'<p>{head.strip()}</p>')
            out.append('<ul class="art-ul">' + ''.join(f'<li>{x}</li>' for x in parts) + '</ul>')
            continue
        if re.match(r'^\s*[-–ㆍ·]\s+', text) and not seen_heading and not lead_done:
            summary.append(re.sub(r'^\s*[-–ㆍ·]\s+', '', inner)); continue
        flush_summary()
        if not lead_done and not seen_heading:
            out.append(f'<p class="art-lead">{inner}</p>'); lead_done = True
        else:
            out.append(f'<p>{inner}</p>')
    flush_summary()
    if pending_fig: out.append(pending_fig)
    return '<div class="art">' + '\n'.join(out) + '</div>' if out else ''

# ------------------------------------------------------------------ 행사: AI교육확산센터 소식의 [KELI] 글 연동
def _load_feed():
    return _load_json(os.path.join(OUT, 'assets', 'events.live.json'), {"source": "https://aiadvcenter.csedu4all.com/news/stories", "fetched_at": "", "items": []})
FEED = _load_feed()
FEED_ITEMS = sorted(_not_hidden('events', FEED.get('items', [])), key=dkey, reverse=True)
FEED_IDS = ','.join(str(i['id']) for i in FEED_ITEMS)

def ev_status(it):
    """예정 · 진행 중 · 종료 — 생성 시각(KST) 기준. 화면에서는 JS가 다시 계산"""
    import datetime
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%dT%H:%M')
    s, e = it.get('start') or '', it.get('end') or ''
    if s and now < s: return ('upcoming', '예정')
    if e and now <= e: return ('live', '진행 중')
    return ('ended', '종료')

def ev_href(it):
    return f'event-{it["id"]}.html'

# ------------------------------------------------------------------ 협약 기관: 행사 게시판의 '협약·MOU 체결' 행사(진행·종료)에서 자동으로 뽑아 참여 기관에 더함 (2026-11-24)
# 손볼 때는 content/partners.json 에 {"add": [{"name": "…", "kind": "대학|기업|기관"}], "skip": ["…"]} 를 적는다.
def _org_key(n): return re.sub(r'\(.*?\)|[\s·]', '', n or '')
def _org_kind(n):
    k = _org_key(n)
    if re.search(r'(대학교|대학|University)$', k): return '대학'
    if re.search(r'(원|센터|재단|협회|청|부|공단|연구소|위원회|Centre|Center|Institute|Ministry)$', k): return '기관'
    return '기업'
def _mou_orgs(title):
    t = re.sub(r'^\s*\[[^\]]*\]\s*', '', title or '')
    if not re.search(r'협약|MOU', t): return []
    head = re.split(r'\s*(?:KELI|켈리|업무\s*협약|협약|MOU|협의체)', t)[0]
    head = re.sub(r'^(한림대학교|한림대)\s*[-–·,와과]?\s*', '', head).strip(' -–·,')
    out = []
    for n in re.split(r'\s*(?:·|,|/| 및 |&)\s*', head):
        n = n.strip(' -–')
        m = re.match(r'(.+?(?:대학교|대학|연구원|교육원|센터|재단|협회|공단|Centre|Center|University)(?:\([^)]*\))?)(?=\s|$)', n)
        if m: n = m.group(1)   # '춘천교육대학교 에듀테크 허브 구축' → '춘천교육대학교'
        elif re.search(r'^\d|구축|허브|사업|플랫폼|협력|기반|추진|참여|체결|행사|간담회|방문', n): continue   # 기관 이름이 아닌 말
        if len(_org_key(n)) >= 2 and _org_key(n) not in ('한림대학교', '한림대'): out.append(n)
    return out
_PCONF = _load_json(os.path.join(OUT, 'content', 'partners.json'), {'add': [], 'skip': []})
def _mou_partners():
    seen = {_org_key(x) for x in UNIV + CORP} | {_org_key(x) for x in _PCONF.get('skip', [])}
    out = []
    for it in sorted(FEED_ITEMS, key=lambda x: x.get('start') or '', reverse=False):
        if ev_status(it)[0] == 'upcoming': continue   # 협약식이 끝난(또는 진행 중인) 행사만
        for n in _mou_orgs(it.get('title')):
            if _org_key(n) in seen: continue
            seen.add(_org_key(n)); out.append({'name': n, 'kind': _PCONF.get('kind', {}).get(_org_key(n)) or _org_kind(n), 'href': ev_href(it), 'date': (it.get('start') or '')[:10]})
    for a in _PCONF.get('add', []):
        if a.get('name') and _org_key(a['name']) not in seen:
            seen.add(_org_key(a['name'])); out.append({'name': a['name'], 'kind': a.get('kind') or _org_kind(a['name']), 'href': a.get('href', ''), 'date': a.get('date', '')})
    return out

def ev_badge(it):
    k, t = ev_status(it)
    return f'<span class="badge {"live" if k == "upcoming" else ""}" data-ev-status>{t}</span>'

def li_row(href, title, badges=(), sub='', date='', attrs='', thumb='', cls='li'):
    """모든 게시판 목록 한 줄(공지사항 목록 기준): [꼬리표] 제목 / 아래 요약 / 오른쪽 날짜 (2026. 12. 9.)"""
    bd = ''.join(f'<span class="badge{(" " + k) if k else ""}" style="margin-right:8px">{t}</span>' for t, k in badges if t)
    return f'<a class="{cls}" href="{href}"{attrs}>{thumb}<span>{bd}<span class="t">{E(title)}</span>' + (f'<br><span class="m">{sub}</span>' if sub else '') + f'</span><span class="d">{date}</span></a>'

def n_badges(n):
    return ([('고정', 'live')] if n.get('pinned') else []) + [(E(n.get('cat', '')), '')]

def ev_thumb(it, cls='li-thumb'):
    return f'<span class="{cls}"><img src="{it["thumb"]}" alt="" loading="lazy"></span>' if it.get('thumb') else ''

def ev_row(it):
    sub = ' · '.join(E(x) for x in (it.get('when'), it.get('place')) if x)
    return li_row(ev_href(it), it['title'], [(E((it.get('badges') or ['행사'])[0]), '')], sub, f'{E((it.get("start") or "")[:10].replace("-", "."))} {ev_badge(it)}', f' data-ev="{it["id"]}"', ev_thumb(it), 'li li-ev')

def ev_card(it):
    return f'<a class="card card-ev" href="{ev_href(it)}" data-ev="{it["id"]}">{ev_thumb(it, "card-thumb")}<div class="row"><span class="k">{E((it.get("badges") or ["행사"])[0])}</span>{ev_badge(it)}</div><h3>{E(it["title"])}</h3><p>{E(it.get("when") or "")}<br>{E(it.get("place") or "")}</p><span class="more">자세히 보기</span></a>'

FEED_NOTE = f'AI교육확산센터 소식(aiadvcenter.csedu4all.com/news/stories) 중 KELI 관련 글(확산·협력 분류, 또는 제목·본문에 KELI가 있는 글)을 자동으로 가져옵니다. <span data-feed-date>{E(FEED.get("fetched_at", ""))}</span> 기준 {len(FEED_ITEMS)}건.'

# ------------------------------------------------------------------ 뉴스레터: 한림대 보도자료 중 KELI·켈리 글 연동
def _load_press():
    return _load_json(os.path.join(OUT, 'assets', 'press.live.json'), {"source": "https://www.hallym.ac.kr/pr/5865/subview.do", "fetched_at": "", "items": []})
PRESS = _load_press()
# 사무국이 직접 올리는 보도자료(content/press_manual.json): 한림대 누리집에 같은 제목이 올라오면 자동 수집본을 씀
def _norm_t(t): return re.sub(r'[\s\'"‘’“”·,.]', '', t or '')
_live_titles = {_norm_t(x.get('title')) for x in PRESS.get('items', []) if not x.get('manual')}
PRESS['items'] = [x for x in PRESS.get('items', []) if not x.get('manual')] + [x for x in _load_json(os.path.join(OUT, 'content', 'press_manual.json'), {'items': []}).get('items', []) if _norm_t(x.get('title')) not in _live_titles]
PRESS_ITEMS = _not_hidden('press', PRESS.get('items', []))
PRESS_IDS = ','.join(str(i['id']) for i in PRESS_ITEMS)
UNN = _load_json(os.path.join(OUT, 'assets', 'unn.live.json'), {"source": "https://news.unn.net", "fetched_at": "", "items": []})
UNN_ITEMS = _not_hidden('unn', UNN.get('items', []))
for _u in UNN_ITEMS:
    _u['src'] = 'unn'
# 주요 언론(조선·동아·중앙 등, scripts/fetch_media.py) — 한국대학신문 기사와 같은 꼴(src='unn')로 보여 주되 탭은 'major' (2026-12-21 유은님 지시)
MEDIA = _load_json(os.path.join(OUT, 'assets', 'media.live.json'), {"items": []})
MEDIA_ITEMS = _not_hidden('unn', MEDIA.get('items', []))
_unn_urls = {x.get('url') for x in UNN_ITEMS}
MEDIA_ITEMS = [x for x in MEDIA_ITEMS if x.get('url') not in _unn_urls]
for _u in MEDIA_ITEMS:
    _u['src'] = 'unn'; _u['major'] = 1
PRESS_ALL = sorted(PRESS_ITEMS + UNN_ITEMS + MEDIA_ITEMS, key=dkey, reverse=True)   # 한림대 보도자료 + 한국대학신문·교수신문 + 주요 언론, 최신순

# 행사 사진이 없으면(원본 게시판의 기본 마스코트 그림) 같은 행사를 다룬 한림대 보도자료의 대표 사진을 쓴다 (2026-11-24 유은님 지시)
_EV_STOP = {'KELI', 'MOU', '업무협약', '협약', '체결', '한림대학교', '한림대', '방문', '행사', '개최', '및', '참여', '협의', '추진', '기관', '대학교', '협의체'}
def _ev_tokens(t):
    return [w for w in re.findall(r'[가-힣A-Za-z0-9]+', re.sub(r'\(.*?\)', ' ', t or '')) if len(w) >= 3 and w not in _EV_STOP and not w.isdigit()]
def _ev_day(it):
    m = re.search(r'(\d{4})[.-](\d{2})[.-](\d{2})', str(it.get('start') or it.get('posted') or it.get('date') or ''))
    return datetime.date(*map(int, m.groups())) if m else None
def _press_photo_for(ev):
    d0, toks = _ev_day(ev), _ev_tokens(ev.get('title'))
    if not d0 or not toks: return None
    best = None
    for p in PRESS_ITEMS:
        d = _ev_day(p)
        if not p.get('thumb') or not d or not (-1 <= (d - d0).days <= 30): continue
        hay = (p.get('title') or '') + ' ' + re.sub(r'<[^>]+>', ' ', p.get('body_html') or '')[:1500]
        score = sum(1 for w in toks if w in hay)
        if score and (not best or (score, -abs((d - d0).days)) > best[0]): best = ((score, -abs((d - d0).days)), p)
    return best and best[1]
for _ev in FEED.get('items', []):
    if _ev.get('thumb') and '/mascot/' not in str(_ev.get('thumb_remote') or ''): continue
    _p = _press_photo_for(_ev)
    if _p:
        _ev['thumb'] = _p['thumb']; _ev['thumb_from'] = {'title': _p.get('title', ''), 'href': f'press-{_p["id"]}.html'}
        print('event photo from press:', _ev['id'], '<-', _p['id'])

# 사무국이 직접 고른 행사 사진(content/event_photos.json)이 있으면 가장 먼저 쓴다 (2026-12-04 유은님 지시)
_EV_PHOTOS = _load_json(os.path.join(OUT, 'content', 'event_photos.json'), {})
for _ev in FEED.get('items', []):
    _ph = [x for x in (_EV_PHOTOS.get(str(_ev.get('id'))) or []) if isinstance(x, dict) and x.get('src')]
    if _ph:
        _ev['thumb'] = _ph[0]['src']; _ev.pop('thumb_from', None); _ev['photos'] = _ph

def pr_href(it):
    return it['url'] if it.get('src') == 'unn' else f'press-{it["id"]}.html'
def pr_ext(it):
    return ' target="_blank" rel="noopener"' if it.get('src') == 'unn' else ''
def pr_thumb(it, cls='li-thumb'):
    return f'<span class="{cls}"><img src="{E(it["thumb"])}" alt="" loading="lazy"></span>' if it.get('thumb') else f'<span class="{cls} li-thumb-ph"><span>{E(it.get("source") or "한국대학신문") if it.get("src") == "unn" else "한림대학교"}</span></span>'
def pr_meta(it):
    if it.get('src') == 'unn':
        return '언론 보도 · ' + E(it.get('source') or '한국대학신문') + ((' · ' + E(it['reporter'])) if it.get('reporter') else '')
    return '보도자료 · 한림대학교' + ((' · ' + E(it['category'])) if it.get('category') else '')

def pr_key(it):
    """보도자료 목록의 출처 탭: hallym(한림대학교) · unn(한국대학신문) · kyosu(교수신문) · major(주요 언론)"""
    if it.get('src') != 'unn': return 'hallym'
    if it.get('major'): return 'major'
    return 'kyosu' if (it.get('source') or '') == '교수신문' else 'unn'
PRESS_TABS = [('hallym', '한림대학교'), ('unn', '한국대학신문'), ('kyosu', '교수신문'), ('major', '주요 언론')]

def pr_row(it, summary=True):
    src = E(it.get('source') or '한국대학신문') if it.get('src') == 'unn' else '한림대학교'
    by = E(it['reporter']) if it.get('src') == 'unn' and it.get('reporter') else (E(it['category']) if it.get('src') != 'unn' and it.get('category') else '')
    sub = ' · '.join(x for x in (by, E((it.get('summary') or '')[:90]) if summary else '') if x)
    return li_row(pr_href(it), it['title'], [(src, '')], sub, E(it.get('date') or ''), f'{pr_ext(it)} data-pr="{it["id"]}" data-src="{pr_key(it)}"', pr_thumb(it), 'li li-ev')

PRESS_NOTE = f'한림대학교 보도자료(hallym.ac.kr › 홍보 › 보도자료) 글 {len(PRESS_ITEMS)}건, 한국대학신문(news.unn.net)·교수신문(kyosu.net) 기사 {len(UNN_ITEMS)}건, 주요 언론(조선·동아·중앙 등 전국 일간지·경제지·통신사·방송사, 강원 지역 일간지) 기사 {len(MEDIA_ITEMS)}건을 자동으로 가져옵니다. 모든 출처에 같은 검색어(「한림대 KELI」·「한림대 켈리」, 「KELI」·「켈리」, 「KELI Alliance」·「켈리 얼라이언스」, 「HAI Ecosystems」·「HAI 에코시스템」·「HAI 서비스」, 「한림대 HAI-서비스명」)를 쓰고, 제목·요약·본문에 KELI 관련어가 실제로 든 글만 남깁니다. 신문 기사는 제목·요약·사진만 보여 주고 원문으로 연결합니다. <span data-press-date>{E(PRESS.get("fetched_at", ""))}</span> 기준.'

# ------------------------------------------------------------------ 영상: 한림대학교 유튜브(@HALLYMNEWS)의 KELI 영상 연동
def _load_videos():
    return _load_json(os.path.join(OUT, 'assets', 'videos.live.json'), {"source": "https://www.youtube.com/@HALLYMNEWS", "fetched_at": "", "items": []})
VIDEOS = _load_videos()
# 사무국이 직접 고른 KELI 영상(content/videos_extra.json 의 group "keli", 다른 채널 영상 포함)을 KELI 영상에 더한다 (2026-12-16 유은님 지시)
#   게시일(date)이 비어 있으면 배포 때 YouTube 영상 화면에서 읽어 온다. 자동 수집 영상과 같은 id면 자동 수집본을 쓴다.
def _manual_keli_videos():
    import datetime as _dt, urllib.request as _ur
    today = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).date()
    have = {v.get('id') for v in VIDEOS.get('items', [])}
    for v in _load_json(os.path.join(CONTENT, 'videos_extra.json'), {}).get('items', []):
        if v.get('group') != 'keli' or v.get('id') in have: continue
        v = dict(v); d = v.get('date', '')
        if not d or not v.get('length'):
            try:
                h = _ur.urlopen(_ur.Request(v['url'] + '&hl=ko', headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'ko'}), timeout=20).read().decode('utf-8', 'ignore')
                m = re.search(r'"(?:uploadDate|publishDate)":"(\d{4})-(\d{2})-(\d{2})', h) or re.search(r'itemprop="(?:uploadDate|datePublished)" content="(\d{4})-(\d{2})-(\d{2})', h)
                if m and not d: d = f'{m.group(1)}.{m.group(2)}.{m.group(3)}'
                ls = re.search(r'"lengthSeconds":"(\d+)"', h)
                if ls and not v.get('length'):
                    t = int(ls.group(1)); v['length'] = (f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}')
            except Exception as e:
                print('manual video info failed', v.get('id'), e)
        if d:
            y, mo, dd = map(int, re.findall(r'\d+', d)[:3]); v['date'] = d; v['published'] = d
            v['age_days'] = (today - _dt.date(y, mo, dd)).days
        elif v.get('added'):   # 게시일을 못 읽으면 등록일로 순서만 정함(화면에는 날짜를 쓰지 않음)
            y, mo, dd = map(int, re.findall(r'\d+', v['added'])[:3]); v['age_days'] = (today - _dt.date(y, mo, dd)).days
        v['manual'] = True
        VIDEOS.setdefault('items', []).append(v)
    # 화면(JS)이 videos.live.json 순서대로 다시 그리므로 최신순으로 정렬해 둔다
    VIDEOS['items'] = sorted(VIDEOS.get('items', []), key=lambda x: x.get('age_days') if isinstance(x.get('age_days'), (int, float)) else 99999)
_manual_keli_videos()
VIDEO_ITEMS = sorted(_not_hidden('videos', VIDEOS.get('items', [])), key=lambda v: v.get('age_days') if isinstance(v.get('age_days'), (int, float)) else 99999)   # 최신 영상부터
# 구 KELI 플랫폼에서 옮겨 온 영상(한림지식공유세미나 · 파트너 영상) — content/videos_extra.json, 자동 수집 영상과 겹치면 뺀다
_VX = _load_json(os.path.join(CONTENT, 'videos_extra.json'), {}).get('items', [])
_seen = {v.get('id') for v in VIDEO_ITEMS}
VIDEOS_EXTRA = sorted([v for v in _not_hidden('videos', _VX) if v.get('id') not in _seen and v.get('group') == 'seminar'], key=dkey, reverse=True)   # 사이트에는 한림지식공유세미나만
VIDEOS_SEMINAR = [v for v in VIDEOS_EXTRA if v.get('group') == 'seminar']
VIDEOS_PARTNER = [v for v in VIDEOS_EXTRA if v.get('group') == 'partner']
VIDEOS_KELI = [v for v in VIDEO_ITEMS if v.get('group') == 'keli']
VIDEOS_REL = [v for v in VIDEO_ITEMS if v.get('group') != 'keli']

def vid_card(v):
    meta = ' · '.join(x for x in [{'keli': 'KELI 영상', 'seminar': '한림지식공유세미나', 'partner': '파트너 영상'}.get(v.get('group'), 'HAI · 소프트랩'), v.get('note') or '', v.get('published') or v.get('date') or v.get('published_text') or '', v.get('views') or ''] if x)
    live = '<span class="badge" style="margin-left:6px">실시간 녹화</span>' if v.get('is_live_recording') else ''
    return (f'<div class="vid" data-vid="{v["id"]}" data-embed="{E(v["embed"])}">'
            f'<button type="button" class="vid-play" aria-label="{E(v["title"])} 재생"><img src="{v["thumb"]}" alt="" loading="lazy"><span class="play"></span>'
            f'{("<span class=\"len\">" + E(v["length"]) + "</span>") if v.get("length") else ""}</button>'
            f'<div class="vid-body"><span class="m">{E(meta)}</span>{live}<strong class="t">{E(v["title"])}</strong>'
            f'<a class="more" href="{v["url"]}" target="_blank" rel="noopener">YouTube에서 보기</a></div></div>')

VIDEO_NOTE = f'한림대학교 유튜브 채널(youtube.com/@HALLYMNEWS)에서 제목이나 설명에 KELI 또는 켈리가 들어간 영상을 자동으로 가져옵니다. <span data-video-date>{E(VIDEOS.get("fetched_at", ""))}</span> 기준 KELI 영상 {len(VIDEOS_KELI)}건, 관련 영상 {len(VIDEOS_REL)}건. 서비스별 소개 영상은 <a href="{YOUTUBE_KELI}" target="_blank" rel="noopener">KELI 사무국 유튜브 채널</a>에서도 볼 수 있습니다.'

# ------------------------------------------------------------------ 데모 영상: 한림 AI 교육 포털(ai.hallym.ac.kr/hallym-ai) 서비스별 영상 연동
PORTAL_DEMOS = 'https://ai.hallym.ac.kr/hallym-ai'
DEMOS = _load_json(os.path.join(OUT, 'assets', 'demos.live.json'), {"source": PORTAL_DEMOS, "fetched_at": "", "items": []})

def svc_groups():
    """도입 문의 폼의 관심 서비스 묶음: 포털 피드(분류별) → 없으면 사이트 목록(통합 플랫폼 제외)"""
    if SVC_LIVE and SVC_LIVE.get('items'):
        items = _not_hidden('services', SVC_LIVE['items'])
        groups = []
        for cat in SVC_LIVE.get('categories') or []:
            its = [i for i in items if i.get('category') == cat]
            if its: groups.append((cat, [(i['name'], i.get('status', '')) for i in its]))
        return groups, SVC_LIVE.get('fetched_at', '')
    return [(label, [(x['name'], x['status']) for x in SERVICES if x['area'] == key]) for key, label, _ in AREAS if key != 'platform' and any(x['area'] == key for x in SERVICES)], ''

def _svc_n(t): return re.sub(r'[^0-9a-z가-힣]', '', str(t or '').lower())
def svc_page_of(name):
    """관심 서비스 이름(포털 표기)에 맞는 Marketplace 설명 페이지. 'HAI-PBL(시범 운영 서비스)' 처럼 뒤에 덧붙은 말이 있어도 앞이 맞으면 연결."""
    n = _svc_n(name)
    for k, slug in sorted(((_svc_n(x['name']), x['slug']) for x in SERVICES), key=lambda z: -len(z[0])):
        if k and (n == k or n.startswith(k)): return f'service-{slug}.html'
    return ''
def svc_chip(n, st, checked=False):
    href = svc_page_of(n)
    nm = (f'<a href="{href}" target="_blank" rel="noopener" title="{E(n)} 서비스 설명 보기(새 창)">{E(n)}<span aria-hidden="true" class="ext">↗</span></a>' if href else E(n))
    return f'<label class="chip sel"><input type="checkbox" name="services" value="{E(n)}"{" checked" if checked else ""}> {nm}{" <small>오픈 예정</small>" if st == "coming_soon" else ""}</label>'
def svc_opts_html():
    groups, when = svc_groups()
    links = json.dumps(sorted(([_svc_n(x['name']), x['slug']] for x in SERVICES), key=lambda z: -len(z[0])), ensure_ascii=False)
    out = f'<script>window.KELI_SVC_LINKS={links};</script>'
    for label, its in groups:
        chips = ''.join(svc_chip(n, st) for n, st in its)
        out += f'<div class="chipgrp"><span class="gk">{E(label)}</span><div class="chips">{chips}</div></div>'
    return out, when
# 서비스 영상 = HAI 활용 매뉴얼 사이트의 '영상 보기'(assets/manual_videos.json). 영상이 없는 서비스는 버튼을 숨긴다(포털의 지워진 Drive 파일 제외).
MANUAL_VIDEOS = _load_json(os.path.join(OUT, 'assets', 'manual_videos.json'), {}).get('items', [])
# AI에듀테크센터 데모 영상 폴더(구글드라이브, scripts/fetch_drive_demos.py) — 공유가 확인된 영상만 들어 있다. 있으면 맨 앞에 둔다.
DRIVE_DEMOS = _load_json(os.path.join(OUT, 'assets', 'drive_demos.live.json'), {'items': [], 'common': []})
def drive_videos_for(name):
    n = _svc_n(name)
    for it in sorted(DRIVE_DEMOS.get('items', []), key=lambda x: -len(_svc_n(x['service']))):
        k = _svc_n(it['service'])
        if k and (n == k or n.startswith(k) or k.startswith(n)):
            return [{'label': ('강점 시연 영상' if v.get('strength') else ('데모 영상' if v['lang'] == 'KR' else 'English')), 'embed': v['embed'], 'drive': 1} for v in it['videos']]
    return []
def videos_for(name):
    dv = drive_videos_for(name)
    if dv:
        have = {v['label'] for v in dv}
        return dv + [dict(v, label=('이전 영상' if v['label'] in ('데모 영상',) or v['label'] in have else v['label'])) for v in _manual_videos_for(name) if v['label'] not in have or v['label'] == '데모 영상']
    return _manual_videos_for(name)
def _manual_videos_for(name):
    n = _svc_n(name)
    for mv in sorted(MANUAL_VIDEOS, key=lambda x: -len(_svc_n(x.get('portalName') or x['name']))):
        for k in {_svc_n(mv.get('portalName') or ''), _svc_n(mv['name'])}:
            if k and (n == k or n.startswith(k) or k.startswith(n)): return mv['videos']
    return []
def vbtn(name, v, cls='btn ghost sm', label=None):
    return f'<button type="button" class="{cls}" data-vmodal="{E(v["embed"])}" data-vtitle="{E(name + " · " + v["label"])}">▶ {E(label or v["label"])}</button>'
_portal_demo = {}
for _d in DEMOS.get('items', []): _portal_demo.setdefault(_svc_n(_d['name']), _d)
DEMO_ITEMS = []
_HID_SVC_N = set(_svc_n(i['name']) for i in (SVC_LIVE or {}).get('items', []) if str(i.get('id')) in set(str(x) for x in HIDDEN.get('services', [])))
for _d in DEMOS.get('items', []):
    if any(_svc_n(_d['name']) == _svc_n(x['name']) for x in DEMO_ITEMS): continue
    if _svc_n(_d['name']) in _HID_SVC_N: continue   # 목록에서 뺀 서비스(외부 서비스)는 데모 영상에서도 뺀다
    _v = videos_for(_d['name'])
    DEMO_ITEMS.append(dict(_d, videos=_v, embed=(_v[0]['embed'] if _v else '')))   # 영상이 아직 없는 서비스도 '영상 준비 중'으로 보여 준다
DEMO_CATS = []
for _d in DEMO_ITEMS:
    if _d.get('category') not in DEMO_CATS: DEMO_CATS.append(_d.get('category'))

def demo_card(d):
    st = '<span class="badge live">운영 중</span>' if d.get('status') == 'live' else '<span class="badge soon">준비 중</span>'
    name = E(d['name'])
    media = f'<img src="{d["thumb"]}" alt="" loading="lazy">' if d.get('thumb') else f'<span class="vid-ph"><span>{E(d["name"])}</span></span>'
    vs = d.get('videos') or []
    btns = ''.join(vbtn(d['name'], v, label=('영상 보기' if len(vs) == 1 else v['label'])) for v in vs)
    _ak = area_of_name(d['name']) or _area_key(d.get('category', ''))
    return (f'<div class="vid" id="demo-{d["id"]}" style="--ac:{area_color(_ak)}">'
            f'<button type="button" class="vid-play" data-vmodal="{E(vs[0]["embed"])}" data-vtitle="{E(d["name"] + " · " + vs[0]["label"])}" aria-label="{E(d["name"])} 영상 보기">{media}<span class="play"></span></button>'
            f'<div class="vid-body"><span class="m">{area_chip(_ak, d.get("category", ""))} {st}</span><strong class="t">{name}</strong>'
            f'<span class="small muted">{E(d.get("summary", ""))}</span><div class="vbtns">{btns}</div></div></div>')

# ------------------------------------------------------------------ HAI 체험관: 바로 체험(미니 체험판) + 영상으로 따라 하기
def manuals_for(name):
    n = _svc_n(name)
    for mv in sorted(MANUAL_VIDEOS, key=lambda x: -len(_svc_n(x.get('portalName') or x['name']))):
        for k in {_svc_n(mv.get('portalName') or ''), _svc_n(mv['name'])}:
            if k and (n == k or n.startswith(k) or k.startswith(n)): return mv.get('manuals') or []
    return []
def svc_slug_of(name):
    h = svc_page_of(name)
    return h[len('service-'):-len('.html')] if h else ''
# 미니 체험판: 서비스별 역할(시스템 지시)은 관리자 서버(/api/try)에만 있고, 여기에는 화면 문구와 예시 질문만 둔다.
TRY_DEMOS = [
    {'svc': 'hai-tutor', 'name': 'HAI-Tutor', 'what': '교과목 AI 튜터', 'icon': '📘',
     'pitch': '강의 자료를 근거로 답하는 RAG 튜터를 체험합니다. 체험용 강의 자료는 「교육공학 개론 3주차: ADDIE 모형」 한 편입니다.',
     'how': ['강의 자료에 대해 궁금한 점을 묻습니다.', '튜터가 자료를 근거로 설명하고, 근거 부분을 함께 보여 줍니다.', '튜터의 확인 질문에 답하며 스스로 정리합니다.'],
     'samples': ['ADDIE 모형의 다섯 단계를 쉽게 설명해 주세요.', '형성평가와 총괄평가는 어떻게 달라요?', '학습 목표는 어떻게 써야 하나요?']},
    {'svc': 'hai-mathtutor', 'name': 'HAI-MathTutor', 'what': 'AI 수학 튜터', 'icon': '➗',
     'pitch': '정답을 바로 주지 않고, 스스로 풀 수 있도록 단계별 힌트를 주는 수학 튜터를 체험합니다.',
     'how': ['풀고 싶은 문제를 입력합니다.', '튜터가 첫 단계 힌트와 질문을 줍니다.', '내 생각을 답하며 다음 힌트를 받습니다.'],
     'samples': ['x^2 - 5x + 6 = 0 을 풀고 싶어요. 힌트 주세요.', '미분이 왜 기울기인지 이해가 안 돼요.', '1부터 100까지 더하는 빠른 방법이 있나요?']},
    {'svc': 'hai-coder', 'name': 'HAI-Coder', 'what': 'AI 코딩 코스웨어', 'icon': '💻',
     'pitch': '코드와 오류 메시지를 붙여 넣으면, 고친 코드를 바로 주는 대신 원인과 힌트로 스스로 고치게 돕습니다.',
     'how': ['코드나 오류 메시지를 붙여 넣습니다.', '오류의 원인과 살펴볼 곳을 힌트로 받습니다.', '직접 고쳐 보고, 막히면 다시 물어봅니다.'],
     'samples': ['for i in range(10)\n    print(i)\n이 코드에서 SyntaxError가 나요.', "nums = [1, 2, 3]\nprint(nums[3])\nIndexError가 무슨 뜻이에요?", '리스트와 튜플은 언제 다르게 써요?']},
    {'svc': 'hai-way', 'name': 'HAI-Way', 'what': 'AI 진로 설계', 'icon': '🧭',
     'pitch': '전공과 관심사를 이야기하면 진로 경로와 키울 역량, 대학에서 해 볼 활동을 함께 설계해 봅니다.',
     'how': ['전공(또는 관심 분야)과 관심사를 적습니다.', '진로 경로 2~3개와 필요한 역량을 받아 봅니다.', '다음 학기에 해 볼 한 가지를 정합니다.'],
     'samples': ['교육학과 2학년이고 에듀테크에 관심이 있어요.', '경영학 전공인데 데이터 분석 쪽 진로가 궁금해요.', '아직 하고 싶은 일이 없어요. 어떻게 시작하면 좋을까요?']},
]
# 실제 서비스 체험(기업 제공 체험 계정·게스트 링크): content/trials.json
import datetime as _dt
_TODAY = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).strftime('%Y-%m-%d')
TRIALS = {k: v for k, v in (_load_json(os.path.join(CONTENT, 'trials.json'), {}).get('items') or {}).items()
          if isinstance(v, dict) and v.get('url') and (not v.get('until') or str(v['until']) >= _TODAY)}
def trial_box(slug, name, compact=False):
    t = TRIALS.get(slug)
    if not t: return ''
    acct = ''
    if t.get('type') == 'account' and t.get('id'):
        acct = (f'<span class="trial-acct"><span>체험 아이디 <code>{E(t["id"])}</code><button type="button" class="trial-copy" data-copy="{E(t["id"])}">복사</button></span>'
                + (f'<span>비밀번호 <code>{E(t["pw"])}</code><button type="button" class="trial-copy" data-copy="{E(t["pw"])}">복사</button></span>' if t.get('pw') else '') + '</span>')
    note = f'<span class="small muted">{E(t["note"])}</span>' if t.get('note') else ''
    until = f'<span class="small muted">체험 가능 기간: {E(str(t["until"]))}까지</span>' if t.get('until') else ''
    return (f'<div class="trial{" compact" if compact else ""}"><span class="trial-k">실제 서비스 체험</span>'
            f'<span class="small">{"로그인 없이 체험 링크로 바로 들어갑니다." if t.get("type") == "guest" else "아래 체험 계정으로 로그인해 실제 서비스를 써 봅니다."}</span>{acct}{note}{until}'
            f'<a class="btn sm" href="{E(t["url"])}" target="_blank" rel="noopener" data-trial="{slug}">{E(name)} 실제 서비스 열기 ↗</a></div>')
TRIAL_JS = """document.addEventListener('click',function(e){var b=e.target.closest('.trial-copy');if(b){var v=b.getAttribute('data-copy');(navigator.clipboard?navigator.clipboard.writeText(v):Promise.reject()).then(function(){b.textContent='복사됨';setTimeout(function(){b.textContent='복사';},1500);}).catch(function(){window.prompt('복사해 쓰세요',v);});}
var t=e.target.closest('[data-trial]');if(t){try{if(window.KELI_API&&navigator.sendBeacon)navigator.sendBeacon(window.KELI_API+'/api/hit',new Blob([JSON.stringify({t:'click',p:location.pathname,x:'trial:'+t.getAttribute('data-trial')})],{type:'text/plain'}));}catch(x){}}});"""

def try_card(t):
    page = svc_page_of(t['name'])
    steps = ''.join(f'<li>{E(x)}</li>' for x in t['how'])
    return (f'<div class="try-card" style="--ac:{area_color(area_of_name(t["svc"]) or area_of_name(t["name"]))}"><div class="try-top"><span class="try-ic" aria-hidden="true">{t["icon"]}</span><span><span class="m">{E(t["what"])} · <span class="badge live">바로 체험</span></span><strong class="t">{E(t["name"])}</strong></span></div>'
            f'<p class="small muted">{E(t["pitch"])}</p><ol class="try-steps">{steps}</ol>'
            f'<div class="vbtns"><button type="button" class="btn sm" data-try="{t["svc"]}">바로 체험하기</button>'
            + (f'<a class="btn ghost sm" href="{page}">서비스 소개</a>' if page else '') + '</div></div>')
def _man_label(l):
    """매뉴얼 단추 이름: '공통 매뉴얼'→'매뉴얼', '교수자 AI튜터_사용자 가이드_교수용(…)'→'교수용 가이드', '학생 LXP 학생용 매뉴얼'→'학생용 매뉴얼'"""
    l = (l or '매뉴얼').strip(); m = re.match(r'^(공통|교수자|교수|학생)\s+(.*)$', l)
    if not m: return l
    who, rest = m.group(1), m.group(2).strip() or '매뉴얼'
    kind = '가이드' if '가이드' in rest else '매뉴얼'
    if who == '공통': return rest if (len(rest) <= 26 and '_' not in rest) else kind
    return ('교수용 ' if who.startswith('교수') else '학생용 ') + kind
def follow_card(d, pre='try'):
    vs = d.get('videos') or []
    mans = manuals_for(d['name'])
    slug = svc_slug_of(d['name']); dem = demo_url(slug) if slug else ''
    if slug in MANUAL_LATEST: mans = [{'label': '사용자 매뉴얼(최신판)', 'url': MANUAL_LATEST[slug]}]
    if not mans and slug:   # 매뉴얼 사이트에 없으면 서비스 정보(포털)의 매뉴얼을 쓴다
        _sv = next((x for x in SERVICES if x['slug'] == slug), None)
        if _sv and _sv.get('manual'): mans = [{'label': '매뉴얼', 'url': _sv['manual']}]
    st = '<span class="badge live">운영 중</span>' if d.get('status') == 'live' else '<span class="badge soon">준비 중</span>'
    media = f'<img src="{d["thumb"]}" alt="" loading="lazy">' if d.get('thumb') else f'<span class="vid-ph"><span>{E(d["name"])}</span></span>'
    steps = ('<ol class="try-steps">' + ('<li>영상으로 사용 흐름을 봅니다.</li>' if vs else '')
             + ('<li>매뉴얼(PDF)을 펼쳐 화면을 따라가 봅니다.</li>' if mans else '')
             + ('<li>Marketplace에서 데모를 신청해 직접 써 봅니다.</li>' if dem else '<li>도입 문의로 체험 방법을 안내받습니다.</li>') + '</ol>')
    btns = ''.join(vbtn(d['name'], v, cls='btn sm', label=('영상 보기' if len(vs) == 1 else v['label'])) for v in vs)
    docs = ''.join(f'<a class="btn ghost sm" href="{E(m["url"])}" target="_blank" rel="noopener">{E(_man_label(m["label"]))}(PDF)</a>' for m in mans)
    btns += (f'<a class="btn sm btn-demo" href="{dem}">데모 신청</a>' if dem else '')
    page = svc_page_of(d['name'])
    nm = f'<a href="{page}">{E(d["name"])}</a>' if page else E(d['name'])
    play = (f'<button type="button" class="vid-play" data-vmodal="{E(vs[0]["embed"])}" data-vtitle="{E(d["name"] + " · " + vs[0]["label"])}" aria-label="{E(d["name"])} 영상 보기">{media}<span class="play"></span></button>'
            if vs else f'<div class="vid-cover">{media}<span class="vid-soon">영상 준비 중</span></div>')
    _ak = area_of_name(d['name']) or _area_key(d.get('category', ''))
    return (f'<div class="vid fcard" id="{pre}-{d["id"]}" style="--ac:{area_color(_ak)}">' + play +
            f'<div class="vid-body"><span class="m">{area_chip(_ak, d.get("category", ""))} {st}</span><strong class="t">{nm}</strong>'
            f'<span class="small muted">{E(d.get("summary", ""))}</span>{steps}<div class="vbtns">{btns}</div><div class="vbtns docs">{docs}</div>{trial_box(slug, d["name"], True) if slug else ""}</div></div>')

DEMO_NOTE = f'서비스별 영상은 AI에듀테크센터 데모 영상 폴더(새 영상)와 HAI 활용 매뉴얼 사이트(haimanual.csedu4all.com)의 「영상 보기」 영상을 매일 자동으로 가져오며, 서비스 정보는 한림 AI 교육 포털(ai.hallym.ac.kr/hallym-ai)에서 가져옵니다. <span data-demo-date>{E(DEMOS.get("fetched_at", ""))}</span> 기준 {len({d["service_id"] for d in DEMO_ITEMS})}개 서비스 · 영상 {len(DEMO_ITEMS)}건.'

# ------------------------------------------------------------------ 홈 숫자 3 (관리자 입력 + 포털 자동 수집)
STATS = _load_json(os.path.join(OUT, 'assets', 'stats.json'), {
    "_안내": "KELI 사무국이 관리자 화면(admin.html)에서 고치는 파일입니다. 숫자만 바꾸고 저장하면 1~2분 뒤 홈 화면에 반영됩니다. courses를 null로 두면 한림 AI 교육 포털의 AI 강좌 수를 자동으로 씁니다.",
    "services": None, "universities": 23, "companies": 31, "courses": None,
    "basis": "2026. 10. KELI 리플렛 · 포털 파트너 목록",
})
def _load_live():
    return _load_json(os.path.join(OUT, 'assets', 'stats.live.json'), {"courses": 1275, "fetched_at": "2026. 10. 29.", "source": "https://ai.hallym.ac.kr/"})
LIVE = _load_live()
def write_stats_files():
    json.dump(STATS, open(os.path.join(OUT, 'assets', 'stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(LIVE, open(os.path.join(OUT, 'assets', 'stats.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(FEED, open(os.path.join(OUT, 'assets', 'events.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(PRESS, open(os.path.join(OUT, 'assets', 'press.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(VIDEOS, open(os.path.join(OUT, 'assets', 'videos.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(UNN, open(os.path.join(OUT, 'assets', 'unn.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(DEMOS, open(os.path.join(OUT, 'assets', 'demos.live.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

_NESTED_FIG = re.compile(r'<figure class="art-fig">(\s*<img[^>]*>\s*)(<figure class="art-fig">.*?</figure>)(\s*<p>\s*</p>)?\s*<figcaption>\s*</figcaption>\s*</figure>', re.S)
def html_body(b):
    """게시물 본문: HTML이면 그대로, 평문이면 <p>로 감쌈. 그림 안에 그림이 겹친 것은 나란히 풀어 준다"""
    b = b.strip()
    if not b.startswith('<'):
        return '<p>' + b + '</p>'
    for _ in range(10):
        nb_ = _NESTED_FIG.sub(r'<figure class="art-fig">\1<figcaption></figcaption></figure>\2', b)
        if nb_ == b:
            break
        b = nb_
    return b

def page_admin():
    body = f"""
<div id="adm-login" class="login-wrap" hidden>
<div class="login">
<div class="login-brand"><span class="mark">K</span><div><strong>KELI 콘텐츠 스튜디오</strong><span>한림대학교 KELI 사무국 · 사이트 관리</span></div></div>
<form class="form" id="login-form" novalidate>
<div id="login-pw" hidden>
<p class="lead" style="margin:0 0 4px;text-align:left;font-size:18px">아이디와 비밀번호로 들어갑니다.</p>
<p class="small muted" style="margin:0 0 12px">계정은 사무국 관리자가 만들어 드립니다. 비밀번호를 잊으면 관리자에게 재설정을 요청하세요.</p>
<div class="field"><label for="login-id">아이디</label><input id="login-id" autocomplete="username" placeholder="keli"></div>
<div class="field" style="margin-top:10px"><label for="login-pass">비밀번호</label><input id="login-pass" type="password" autocomplete="current-password"></div>
</div>
<div id="login-tok">
<p class="lead" style="margin:0 0 4px;text-align:left;font-size:18px">GitHub 토큰으로 들어갑니다.</p>
<p class="small muted" style="margin:0 0 12px">이 사이트의 글은 GitHub 저장소({REPO})의 파일에 저장되고, 저장하면 1~2분 뒤 자동으로 배포됩니다. 토큰은 이 브라우저에만 저장되고 GitHub 외에는 어디에도 전송되지 않습니다.</p>
<div class="field"><label for="tok">GitHub 토큰 (Fine-grained personal access token)</label><input id="tok" type="password" autocomplete="off" placeholder="github_pat_…"></div>
</div>
<span class="msg" id="tok-msg"></span>
<label class="chk"><input type="checkbox" id="tok-keep" checked><span>이 브라우저에 기억하기(공용 PC에서는 끄세요)</span></label>
<div class="acts"><button class="btn" type="submit" id="tok-go">들어가기</button><a class="more" href="#help" id="tok-help">토큰 만드는 방법</a></div>
</form>
<div class="card" id="setup-card" style="margin-top:20px" hidden>
<span class="k">첫 관리자 계정 만들기 (서버를 처음 연결했을 때 한 번)</span>
<form id="setup-form" class="form" style="background:transparent;padding:0;margin-top:8px;gap:12px" novalidate>
<div class="grid g2" style="gap:12px"><div class="field"><label for="setup-id">아이디</label><input id="setup-id" placeholder="keli"></div><div class="field"><label for="setup-name">이름</label><input id="setup-name" placeholder="KELI 사무국"></div><div class="field"><label for="setup-pass">비밀번호</label><input id="setup-pass" type="password" placeholder="8자 이상"></div><div class="field"><label for="setup-key">설정 열쇠(SETUP_KEY)</label><input id="setup-key" type="password" placeholder="Cloudflare 에 넣은 값"></div></div>
<span class="msg" id="setup-msg"></span><div><button class="btn sm" type="submit" id="setup-go">관리자 만들기</button></div>
</form></div>
<details style="margin-top:20px"><summary class="small muted" style="cursor:pointer">관리자 서버 주소 바꾸기(이 브라우저에만)</summary>
<form id="srv-form" class="form" style="margin-top:10px;gap:10px" novalidate><div class="field"><label for="srv-url">서버 주소</label><input id="srv-url" placeholder="https://keli-admin.<계정>.workers.dev (비우면 GitHub 토큰 로그인)"><span class="hint">현재: <span id="srv-cur">—</span></span></div><div><button class="btn ghost sm" type="submit">적용</button></div></form></details>
<div class="card" style="margin-top:20px" id="help-card">
<span class="k">토큰 만드는 방법 (한 번만)</span>
<ol style="padding-left:20px;margin:8px 0 0;font-size:15px">
<li>GitHub 로그인 → 오른쪽 위 프로필 → Settings → 왼쪽 맨 아래 Developer settings → Personal access tokens → Fine-grained tokens → Generate new token</li>
<li>Token name: KELI 관리자 / Expiration: 1년(또는 원하는 기간)</li>
<li>Repository access: Only select repositories → <strong>{REPO}</strong> 선택</li>
<li>Permissions → Repository permissions: <strong>Contents: Read and write</strong>, <strong>Actions: Read and write</strong> (나머지는 그대로)</li>
<li>Generate token → 나온 문자열(github_pat_…)을 위 칸에 붙여 넣기</li>
</ol>
<p class="small muted" style="margin:10px 0 0">저장소가 다른 사람 소유이면 그 사람이 내 계정을 저장소 Collaborator(Write)로 먼저 초대해야 합니다. 토큰을 잃어버리면 같은 방법으로 새로 만들면 됩니다.</p>
</div>
<p class="small muted" style="text-align:center;margin-top:20px"><a href="index.html">← 사이트로 돌아가기</a></p>
</div>
</div>

<div id="adm-app" class="cms" hidden>
<aside class="cms-side">
<a class="cms-brand" href="#home"><span class="mark">K</span><div><strong>KELI</strong><span>콘텐츠 스튜디오</span></div></a>
<div class="cms-sec">Workspace</div>
<nav class="cms-nav" aria-label="관리자 메뉴">
<a href="#home" data-view="home"><i>▦</i>대시보드</a>
<a href="#site" data-view="site"><i>⌂</i>홈 화면</a>
<a href="#notices" data-view="notices"><i>✎</i>소식·공지<span class="cnt" data-cnt="notices"></span></a>
<a href="#archive" data-view="archive"><i>▤</i>아카이브<span class="cnt" data-cnt="archive"></span></a>
<a href="#insight" data-view="insight"><i>✦</i>인사이트<span class="cnt" data-cnt="insight"></span></a>
<a href="#services" data-view="services"><i>◈</i>서비스<span class="cnt" data-cnt="services"></span></a>
<a href="#events" data-view="events"><i>◷</i>행사<span class="cnt" data-cnt="events"></span></a>
<a href="#press" data-view="press"><i>▣</i>보도·언론<span class="cnt" data-cnt="press"></span></a>
<a href="#videos" data-view="videos"><i>▶</i>영상<span class="cnt" data-cnt="videos"></span></a>
<a href="#bot" data-view="bot"><i>☺</i>챗봇</a>
<a href="#stats" data-view="stats"><i>▥</i>방문 통계</a><a href="#hai" data-view="hai"><i>◎</i>HAI 활용 추이</a><a href="#inbox" data-view="inbox"><i>✉</i>문의함</a>
<a href="#history" data-view="history"><i>↻</i>게시 기록</a>
<a href="#settings" data-view="settings"><i>⚙</i>사이트 설정</a>
</nav>
<div class="cms-side-foot">
<a class="cms-open" href="index.html" target="_blank" rel="noopener">홈페이지 열기 <span>↗</span></a>
<div class="cms-user"><span class="avatar" id="u-avatar">·</span><div><strong id="u-name">—</strong><span>홈페이지 관리자</span></div><button class="btn ghost xs" type="button" id="adm-logout" hidden>로그아웃</button></div>
</div>
</aside>
<div class="cms-main">
<header class="cms-top">
<div class="crumb-top"><span>콘텐츠 스튜디오</span><span class="sep">›</span><strong id="top-title">대시보드</strong></div>
<div class="cms-top-r">
<span class="deploy" id="deploy" data-state="idle"><span class="dot"></span><span id="deploy-text">배포 상태 확인 중…</span></span>
<a class="btn ghost sm" href="index.html" target="_blank" rel="noopener">사이트 보기</a>
<span id="top-actions" class="top-actions"></span>
</div>
</header>
<div class="cms-body"><div id="view"></div></div>
</div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div class="modal" id="modal" role="dialog" aria-modal="true"><div class="box" id="modal-box"></div></div>
<script>window.KELI_ADMIN={{repo:"{REPO}",branch:"main",site:"{SITE_URL}",workflow:"pages.yml",api:{json.dumps(((SITE_CFG.get('admin') or {}).get('api') or '').strip())}}};</script>
"""
    write('admin.html', 'KELI 콘텐츠 스튜디오', body)

# ------------------------------------------------------------------ 페이지
def svc_stat():
    """홈 숫자 카드의 AI 교육 서비스 수: 사무국 입력값이 있으면 그 값, 없으면 포털 등록 서비스 수"""
    if STATS.get('services') not in (None, ''):
        return STATS['services'], '사무국 입력값'
    if SVC_LIVE and SVC_LIVE.get('count'):   # 숨긴 서비스(우리가 개발하지 않은 외부 서비스)는 빼고, 포털 밖 서비스(HAI-Korean 등)는 더함 (2026-12-29)
        items = _not_hidden('services', SVC_LIVE['items'])
        ex_n, ex_live = SVC_EXTRA
        live = sum(1 for i in items if i.get('status') == 'live') + ex_live
        n = len(items) + ex_n
        return n, f"운영 중 {live} · 오픈 예정 {n - live} · 포털 {SVC_LIVE.get('fetched_at', '').replace(' ', chr(160))} 기준"
    return len(SERVICES), 'KELI Marketplace 등재 기준'

def page_index():
    cards = ''.join(svc_card(s) for s in SERVICES)
    svc_n, svc_note = svc_stat()
    notices = ''.join(li_row(f'notice-{n["id"]}.html', n['title'], n_badges(n), '', E(n.get('date', ''))) for n in NOTICES[:3])
    body = f'''
{banner_html()}<section class="hero home"><div class="hero-fx" aria-hidden="true"><canvas id="hero-wave"></canvas></div><div class="wrap">
<span class="eyebrow">{E(site_get('hero', 'eyebrow'))}</span>
<h1>{site_get('hero', 'title')}</h1>
<p class="lead">{site_get('hero', 'lead')}</p>
<div class="acts"><a class="btn" href="{E(site_get('hero', 'cta1_href'))}">{E(site_get('hero', 'cta1_label'))}</a><a class="more" href="{E(site_get('hero', 'cta2_href'))}">{E(site_get('hero', 'cta2_label'))}</a></div>
</div></section>
{brand_video_html()}
<section class="sec alt"><div class="wrap">
<div class="grid g3" id="stats">
<div class="card"><span class="num" data-stat="services" data-count="{svc_n}">{svc_n}</span><h3>AI 교육 서비스</h3><p>한림대가 개발하고 수업에서 검증한 HAI Ecosystems<br><span class="small" data-stat="services_note">{svc_note}</span></p></div>
<div class="card"><span class="num" data-stat="partners" data-count="{STATS['universities'] + STATS['companies']}">{STATS['universities'] + STATS['companies']}</span><h3>참여 기관</h3><p>대학 <span data-stat="universities">{STATS['universities']}</span> · 에듀테크 기업 <span data-stat="companies">{STATS['companies']}</span></p></div>
<div class="card"><span class="num" data-stat="courses" data-count="{LIVE['courses']}">{LIVE['courses']:,}</span><h3>AI 결합 강좌</h3><p>한림대학교 누적 운영 강좌 · <span data-stat="courses_note">한림 AI 교육 포털 {LIVE['fetched_at']} 기준</span></p></div>
</div>
<p class="note" style="margin-top:16px">기준: AI 교육 서비스 수와 AI 결합 강좌 수는 한림 AI 교육 포털(ai.hallym.ac.kr)의 등록 서비스 수와 "AI 강좌 수"를 매일 자동으로 가져옵니다. 참여 기관 수는 사무국이 직접 입력합니다(2026. 10. KELI 리플렛·포털 파트너 목록).</p>
</div></section>

<section class="sec space" id="intro"><div class="space-stars" aria-hidden="true"></div><div class="wrap">
<div class="grid g2 intro-grid">
<div class="head" style="margin:0">
<span class="eyebrow">KELI란</span>
<h2>K-University<br>AI EdTech &amp; Learning Initiative.</h2>
<p class="lead"><b class="hl">한림대학교</b>가 <b class="hl">자체 개발</b>해 수업에서 검증한 AI 교육 서비스 <b class="hl">HAI Ecosystems</b>를 <b class="hl">국내외 대학·기관·기업</b>에 제공하고, 함께 <b class="hl">실증하고 확산</b>하는 <b class="hl">고등교육 AI 공유 플랫폼</b>입니다. 대학마다 따로 만들던 것을 <b class="hl">한 번 만들어 함께 씁니다.</b></p>
<div class="chips"><span class="chip">주관 · 한림대학교 KELI 사무국</span><span class="chip">대상 · 국내외 대학·기관·기업</span><span class="chip">무상 시범 도입 → 유상 정식 도입</span></div>
<div class="acts" style="margin-top:6px"><a class="btn ghost" href="about.html">KELI 소개 더 보기</a><a class="more" href="join.html">참여 방법</a></div>
</div>
<div class="kdiag" role="img" aria-label="KELI 구조: 가운데 KELI 고등교육 AI 공유 플랫폼을 중심으로 한림대학교(HAI Ecosystems 개발·검증)가 서비스를 제공하고, 국내 대학, 해외 대학·기관, 에듀테크 기업, 유관기관이 둘레에서 도입·공동 실증·확산에 참여합니다. 운영 사이클은 발견, 연결, 실증, 확산입니다">
<div class="orbit">
<svg class="orbit-svg" viewBox="0 0 100 100" aria-hidden="true"><circle class="ring" cx="50" cy="50" r="36"/><g class="spokes"><line x1="50" y1="50" x2="50" y2="14"/><line x1="50" y1="50" x2="84.2" y2="38.9"/><line x1="50" y1="50" x2="71.2" y2="79.1"/><line x1="50" y1="50" x2="28.8" y2="79.1"/><line x1="50" y1="50" x2="15.8" y2="38.9"/></g></svg>
<div class="ob-core"><strong>KELI</strong><span>고등교육 AI<br>공유 플랫폼</span></div>
<div class="ob-node src" style="left:50%;top:14%"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6l-5.5 9a2 2 0 001.7 3h11.6a2 2 0 001.7-3L14 9V3"/><path d="M7.5 15h9"/></svg></i><strong>한림대학교</strong><span>HAI Ecosystems<br>개발 · 검증</span></div>
<div class="ob-node" style="left:84.2%;top:38.9%"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 9l9.5-4.5L21.5 9 12 13.5 2.5 9z"/><path d="M6.5 11v4.5c0 1.5 2.5 3 5.5 3s5.5-1.5 5.5-3V11M21.5 9v5"/></svg></i><strong>국내 대학</strong><span>수업 도입 · 시범 운영</span></div>
<div class="ob-node" style="left:71.2%;top:79.1%"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/></svg></i><strong>해외 대학 · 기관</strong><span>현지화 · 국제 프로그램</span></div>
<div class="ob-node" style="left:28.8%;top:79.1%"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4.5h6V7M3 12h18"/></svg></i><strong>에듀테크 기업</strong><span>등재 · 공동 개발</span></div>
<div class="ob-node" style="left:15.8%;top:38.9%"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-5 9 5H3zM5 9v8M9.5 9v8M14.5 9v8M19 9v8M3 20h18"/></svg></i><strong>유관기관</strong><span>공동 연구 · 정책 근거</span></div>
<span class="ob-tag" style="left:50%;top:31.5%">무상 · 유상 제공</span>
<span class="ob-tag" style="left:50%;top:90%">도입 · 공동 실증 · 확산</span>
</div>
<div class="kd-cycle"><span class="k">운영 사이클</span><ol><li>발견</li><li>연결</li><li>실증</li><li>확산</li></ol></div>
</div>
</div></section>

<section class="sec glass" id="services"><div class="wrap">
<div class="head"><span class="eyebrow">HAI(Higher-education AI) Ecosystems</span><h2>수업 설계부터 평가·분석까지, {len(SERVICES)}개 서비스.</h2><p class="lead">한림대학교가 직접 개발해 수업에서 검증한 뒤 KELI Marketplace에 먼저 올린 서비스입니다. 다른 대학과 기관도 도입할 수 있습니다.</p></div>
{tabs('home-svc', [(a[0], a[1]) for a in AREAS])}
<div class="grid g4" data-items="home-svc" style="margin-top:24px">{cards}</div>
<div class="cta" style="margin-top:40px"><div class="acts"><a class="btn" href="experience.html">HAI 체험관</a><a class="btn ghost" href="demos.html">전체 데모 영상</a><a class="btn ghost" href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI 활용 매뉴얼</a></div></div>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="head"><span class="eyebrow">참여 방법</span><h2>모든 참여는 KELI 사무국을 통해 시작합니다.</h2><p class="lead">첫걸음은 도입 문의와 상담·시연입니다. 시범 도입은 무상 또는 협의, 정식 도입은 기관별 협의입니다.</p></div>
{steps4()}
<div class="cta" style="margin-top:40px"><div class="acts"><a class="btn" href="join.html#inquiry">도입 문의</a><a class="more" href="join.html">참여 방법 자세히</a></div></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="grid g2" style="gap:48px">
<div>
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">행사</h2><a class="more" href="events.html">전체 보기</a></div>
<div data-events="home" data-pages="{FEED_IDS}">{ev_card(FEED_ITEMS[0]) if FEED_ITEMS else '<div class="empty">아직 등록된 행사가 없습니다.</div>'}</div>
<p class="note" style="margin-top:12px">예정된 행사가 등록되면 이 자리에 먼저 보입니다.</p>
</div>
<div>
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">공지사항</h2><a class="more" href="notice.html">전체 보기</a></div>
<div class="list">{notices}</div>
<form class="form" data-demo="nl" style="margin-top:20px;padding:20px;gap:12px" novalidate>
<div class="field"><label for="nl-email">뉴스레터 받기</label><div style="display:flex;gap:8px;flex-wrap:wrap"><input id="nl-email" type="email" placeholder="이메일 주소" required style="flex:1;min-width:200px"><button class="btn" type="submit">구독</button></div><span class="msg">이메일 주소를 확인해 주세요.</span></div>
<div class="done"><span>구독 신청이 접수되었습니다. 확인 메일의 링크를 누르면 구독이 완료됩니다. (접수번호 <code></code>)</span></div>
</form>
</div>
</div>
</div></section>
'''
    return body

def page_about():
    body = crumb((None, 'KELI 소개')) + f'''
<section class="hero" style="padding-top:48px"><div class="wrap">
<span class="eyebrow">KELI란</span>
<h1>한림대가 먼저 만들고 검증한 것을,<br>여러 대학이 나누어 씁니다.</h1>
<p class="lead">KELI는 한림대학교가 자체 개발한 고등교육 맞춤형 AI 교육 서비스 HAI(Higher-education AI) Ecosystems를 국내외 대학·기관에 제공하고, 함께 검증·확산하는 고등교육 AI 공유 플랫폼입니다.</p>
<div class="chips"><span class="chip">주관 · 한림대학교 KELI 사무국</span><span class="chip">대상 · 국내외 대학·기관·기업</span><span class="chip">제공 · 무상 시범 도입 → 유상 정식 도입</span></div>
</div></section>
{brand_video_html(compact=True)}
<section class="sec alt" id="why"><div class="wrap">
<div class="head"><h2>왜 함께 만드나요.</h2><p class="lead">대학마다 따로 만들면 비용과 인력이 중복됩니다. 한림대가 먼저 만들고 검증한 것을 여러 대학이 나누어 씁니다.</p></div>
<div class="vs">
<div class="card"><span class="k">따로 만들면</span><h3>대학마다 비용·인력 중복</h3><p>유사한 AI 튜터·챗봇을 반복 개발하고, 사업이 끝나면 유지보수가 끊깁니다.</p></div>
<div class="card" style="background:var(--accent);color:var(--accent-fg)"><span class="k" style="color:inherit;opacity:.8">함께 만들면</span><h3>한 번 만들어 함께 씁니다</h3><p style="color:inherit;opacity:.9">검증된 서비스에 소규모 대학도 같은 품질로 접근하고, 여러 대학의 운영 결과가 근거로 쌓입니다.</p></div>
</div>
</div></section>

<section class="sec" id="vision"><div class="wrap">
<div class="head"><span class="eyebrow">Vision</span><h2>K-University 모델을 함께 개발·공유·확산하고,<br>글로벌 고등교육의 AI 대전환을 선도합니다.</h2></div>
<div class="grid g3">
<div class="card center"><h3>검증된 AI 서비스를<br>여러 대학이 함께 씁니다</h3></div>
<div class="card center"><h3>대학·기업·기관이<br>함께 개발하고 실증합니다</h3></div>
<div class="card center"><h3>K-University 모델을<br>국내외로 확산합니다</h3></div>
</div>
</div></section>

<section class="sec" id="consortium"><div class="wrap">
<div class="head"><span class="eyebrow">KELI 협의체</span><h2>대학·기업·기관이 함께 만드는 협의체.</h2><p class="lead">KELI 협의체는 주관기관 한림대학교와 참여기관이 「KELI 협의체 참여 협약」을 맺고, AI 교육 서비스를 공동 실증·공동 개발하고 국내외로 확산하는 협력체입니다. 참여는 협약 체결로 시작하고, 개별 과제는 과제 확인서로 정합니다.</p></div>
<div class="grid g3">
<div class="card"><span class="k">참여 주체</span><h3>국내외 대학 · 에듀테크 기업 · 유관기관</h3><p>현재 대학 <span data-stat="universities">{STATS['universities']}</span>곳, 에듀테크 기업 <span data-stat="companies">{STATS['companies']}</span>곳이 함께합니다.</p><a class="more" href="join.html#members">참여 기관 보기</a></div>
<div class="card"><span class="k">참여 방식</span><h3>공동 실증 · 공동 개발 · Marketplace 등재</h3><p>첫걸음은 실제 수업에서 함께하는 공동 실증입니다. 시범 도입은 무상 또는 협의, 정식 도입은 기관별 협의로 정합니다.</p><a class="more" href="join.html">참여 방법 · 절차</a></div>
<div class="card"><span class="k">함께 하는 일</span><h3>협약서 제4조의 협력 사항</h3><p>AI 결합 교과목·코스웨어 공동 개발, 학습데이터 표준·오픈 API 공동 정립, 교수자·학습자·행정직원 AI 역량 연수, 국제 심포지엄·매칭데이·해커톤 등 공동 행사.</p><a class="more" href="join.html#inquiry">도입 문의</a></div>
</div>
</div></section>

<section class="sec space" id="org"><div class="space-stars" aria-hidden="true"></div><div class="wrap">
<div class="head"><span class="eyebrow">조직도</span><h2>KELI 협의체의 기구와 사무국.</h2><p class="lead">총회와 운영위원회가 의결하고, 두 전문위원회가 심의하며, 주관기관 안의 KELI 사무국이 실무를 맡습니다.</p></div>
<div class="org" role="img" aria-label="조직도: 총회가 의결하고, 운영위원회가 사업을 결정하며, 기술·표준위원회와 품질·윤리위원회가 심의하고, KELI 사무국이 집행하여 참여기관(대학·에듀테크 기업·유관기관)을 지원합니다">
<div class="org-lv"><div class="org-box top"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 19c0-3.3 2.9-5.5 6.5-5.5s6.5 2.2 6.5 5.5"/><circle cx="17" cy="9" r="2.8"/><path d="M15.5 13.6c3 .2 5.5 2.2 5.5 5.4"/></svg></i><strong>총회</strong><span>전 참여기관 대표 · 연 1회</span><div class="org-tags"><b>사업계획·결산 승인</b><b>규정 제·개정</b><b>임원 선출</b></div></div></div>
<div class="org-line"><b>의결</b></div>
<div class="org-lv"><div class="org-box mid"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.5h6V4M8.5 13l2.5 2.5 4.5-5"/></svg></i><strong>운영위원회</strong><span>주관·참여기관 대표 11인 내외 · 반기 1회</span><div class="org-tags"><b>사업 우선순위</b><b>예산 심의</b><b>회원 가입·참여 종료</b></div></div></div>
<div class="org-line"><b>심의 · 보고</b></div>
<div class="org-row">
<div class="org-box"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg></i><strong>기술·표준위원회</strong><span>대학 교원 · 기업 기술책임자 · 표준 전문가</span><div class="org-tags"><b>연동 규격</b><b>학습데이터 표준</b><b>오픈 API</b><b>상호운용성</b></div></div>
<div class="org-box"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg></i><strong>품질·윤리위원회</strong><span>교육공학·평가 · 법률·개인정보 전문가</span><div class="org-tags"><b>Marketplace 등재 심사</b><b>실증 품질 기준</b><b>AI 윤리</b><b>개인정보 영향평가</b></div></div>
<div class="org-box hot"><i class="shine" aria-hidden="true"></i><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/></svg></i><strong>KELI 사무국</strong><span>주관기관 한림대학교 · AI교육혁신원 AI교육확산센터</span><div class="org-tags"><b>회원 관리</b><b>수요 발굴</b><b>매칭</b><b>실증 운영</b><b>품질·보안</b><b>교육·연수</b><b>사업화·기술이전</b><b>글로벌 확산</b><b>성과 확산·홍보</b></div></div>
</div>
<div class="org-line"><b>집행 · 지원</b></div>
<div class="org-base"><strong>참여기관</strong><span class="org-m"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 9l9.5-4.5L21.5 9 12 13.5 2.5 9z"/><path d="M6.5 11v4.5c0 1.5 2.5 3 5.5 3s5.5-1.5 5.5-3V11M21.5 9v5"/></svg></i>국내외 대학</span><span class="org-m"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4.5h6V7M3 12h18"/></svg></i>에듀테크 기업</span><span class="org-m"><i class="org-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-5 9 5H3zM5 9v8M9.5 9v8M14.5 9v8M19 9v8M3 20h18"/></svg></i>유관기관</span></div>
</div>
<p class="note" style="margin-top:16px">근거: KELI 협의체 참여 협약서 제7조(협의체의 기구) · 제8조(KELI 사무국). 각 기구의 세부 구성과 운영은 별도 규정으로 정합니다.</p>
</div></section>

<section class="sec" id="office"><div class="wrap">
<div class="grid g2" style="align-items:center;gap:48px">
<div class="head" style="margin:0"><h2>KELI 사무국.</h2><p class="lead">한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터)이 플랫폼 운영을 맡고 있습니다. 궁금한 점은 언제든 연락 주세요.</p></div>
<div class="card">
<dl class="kv"><dt>이메일</dt><dd><span class="copy">{EMAIL} <button type="button" class="btn sm ghost" data-copy="{EMAIL}">복사</button></span></dd><dt>주소</dt><dd>(24252) 강원특별자치도 춘천시 한림대학길 1 한림대학교</dd><dt>플랫폼</dt><dd><a href="https://keli-aied.org/">keli-aied.org</a></dd><dt>Instagram</dt><dd><a href="{INSTA}" target="_blank" rel="noopener">@hallym_keli</a></dd><dt>YouTube</dt><dd><a href="{YOUTUBE_KELI}" target="_blank" rel="noopener">KELI 사무국 채널</a></dd></dl>
<a class="btn" href="join.html#inquiry" style="align-self:flex-start;margin-top:8px">도입 문의</a>
</div>
</div>
</div></section>
'''
    write('about.html', 'KELI 소개', body)

def svc_source_note():
    if SERVICES_FROM_PORTAL:
        n = len([x for x in SERVICES if x.get('portal_id')])
        return (f'서비스 목록·분류·운영 상태·한 줄 설명·주소·로고·데모 영상·매뉴얼은 <a href="{PORTAL_DEMOS}" target="_blank" rel="noopener">한림 AI 교육 포털</a>에 등록된 정보를 '
                f'그대로 가져옵니다(매일 새벽 자동 갱신, <span data-svc-date>{E((SVC_LIVE or {}).get("fetched_at", ""))}</span> 기준 {n}개). '
                f'포털에 없는 HAI-Korean은 사무국이 받은 소개 자료로 더했고, 한림대학교가 개발하지 않은 외부 서비스는 목록에서 뺐습니다.')
    return 'KELI Marketplace 등재 기준 목록입니다.'

def page_services():
    cards = ''.join(svc_card(s) for s in SERVICES)
    body = crumb((None, 'HAI Ecosystems')) + f'''
<section class="hero" style="padding-top:48px"><div class="wrap">
<span class="eyebrow">HAI Ecosystems · HAI(Higher-education AI)</span>
<h1>한림대학교가 수업에서 써 온<br>AI 고등교육 서비스.</h1>
<p class="lead">직접 개발해 수업에서 검증한 뒤 KELI Marketplace에 먼저 올린 서비스입니다. 다른 대학과 기관도 도입할 수 있습니다.</p>
<div class="acts"><a class="btn" href="experience.html">HAI 체험관</a><a class="btn ghost" href="demos.html">전체 데모 영상</a><a class="btn ghost" href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI 활용 매뉴얼</a><a class="more" href="curriculum.html">수업에 결합하는 방법</a></div>
{MKT_NOTICE}
</div></section>
<section class="sec glass" style="padding-top:48px"><div class="wrap">
<div class="row" style="margin-bottom:20px">{tabs('svc', [(a[0], a[1]) for a in AREAS])}<span class="muted small"><span data-count="svc">{len(SERVICES)}개</span> 서비스</span></div>
<div class="grid g3" data-items="svc">{cards}</div>
<p class="note" style="margin-top:20px">{svc_source_note()}</p>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="grid g2" style="align-items:center;gap:48px">
<div class="head" style="margin:0"><span class="eyebrow">파트너 서비스</span><h2>에듀테크 기업의 서비스도 Marketplace에 등재됩니다.</h2><p class="lead">등재 후 대학 수업에서 효과를 검증받습니다. 첫걸음은 서비스 등재 신청입니다.</p></div>
<div class="card"><h3>등재를 원하시면</h3><p>도입 문의 폼에서 참여 유형을 "에듀테크 기업"으로 선택하고 등재 희망 서비스명을 적어 주세요. 사무국이 품질·보안 기준과 절차를 안내합니다.</p><a class="btn" href="join.html?type=company#inquiry" style="align-self:flex-start;margin-top:8px">등재 문의</a></div>
</div>
</div></section>
'''
    write('services.html', 'KELI Marketplace', body)

def svc_detail_html(s):
    """content/service_detail.json 의 보강 내용 → 상세 페이지 섹션들(숫자 · 왜 · 학습 흐름 · 과정 · 언어 · 도입 절차)"""
    d = s.get('detail') or {}
    if not d: return ''
    out = ''
    if d.get('stats'):
        out += ('<section class="sec" style="padding-top:8px"><div class="wrap"><div class="stat-grid">'
                + ''.join(f'<div class="stat"><span class="k">{E(x["k"])}</span><span class="num">{E(x["num"])}</span><p>{E(x.get("p", ""))}</p></div>' for x in d['stats'])
                + '</div></div></section>')
    if d.get('why'):
        w = d['why']
        out += (f'<section class="sec alt"><div class="wrap"><div class="head"><span class="eyebrow">WHY {E(s["name"].upper())}</span><h2>{E(w["title"])}</h2></div><div class="grid g2 svd-why">'
                + ''.join(f'<div class="card"><span class="k">{i+1:02d} · {E(x["k"])}</span><h3>{E(x["t"])}</h3><p>{E(x["p"])}</p></div>' for i, x in enumerate(w['items']))
                + '</div></div></section>')
    if d.get('flow'):
        f = d['flow']
        out += (f'<section class="sec"><div class="wrap"><div class="head"><span class="eyebrow">LEARNING FLOW</span><h2>{E(f["title"])}</h2><p class="lead">별도 프로그램 설치 없이 PC·태블릿·스마트폰 브라우저에서 같은 계정으로 이용합니다.</p></div><div class="steps svd-flow">'
                + ''.join(f'<div class="step"><span class="n">{i+1:02d}</span><strong>{E(x["t"])}</strong><p>{E(x["p"])}</p></div>' for i, x in enumerate(f['steps']))
                + '</div></div></section>')
    if d.get('tracks'):
        t = d['tracks']
        out += (f'<section class="sec alt"><div class="wrap"><div class="head"><span class="eyebrow">COURSES</span><h2>{E(t["title"])}</h2></div><div class="grid g2" style="align-items:stretch">'
                + ''.join(f'<div class="card svd-track"><span class="k">{E(x["eyebrow"])}</span><h3 style="font-size:24px">{E(x["t"])}</h3><p style="font-size:17px;color:var(--fg)">{E(x["lead"])}</p><p><b>대상</b> · {E(x["for"])}</p><ul class="svd-list">'
                          + ''.join(f'<li>{E(p)}</li>' for p in x['points']) + '</ul></div>' for x in t['items'])
                + '</div></div></section>')
    if d.get('langs'):
        l = d['langs']
        out += (f'<section class="sec"><div class="wrap"><div class="head"><span class="eyebrow">MY LANGUAGE</span><h2>{E(l["title"])}.</h2></div><dl class="kv svd-lang">'
                + ''.join(f'<dt>{E(r["k"])}</dt><dd><div class="chips">' + ''.join(f'<span class="chip">{E(v)}</span>' for v in r['v']) + '</div></dd>' for r in l['rows'])
                + '</dl>' + (f'<p class="note" style="margin-top:12px">{E(l["note"])}</p>' if l.get('note') else '')
                + (f'<p class="note">추가 예정 콘텐츠 · {E(d["next"])}</p>' if d.get('next') else '') + '</div></section>')
    if d.get('adopt'):
        a = d['adopt']
        out += (f'<section class="sec alt"><div class="wrap"><div class="head"><span class="eyebrow">FOR CAMPUS · CENTERS</span><h2>{E(a["title"])}.</h2></div><div class="steps">'
                + ''.join(f'<div class="step"><span class="n">{i+1:02d}</span><strong>{E(x["t"])}</strong><p>{E(x["p"])}</p></div>' for i, x in enumerate(a['steps']))
                + '</div>' + (f'<p class="note" style="margin-top:16px">{E(d["contact"])}. KELI 도입 문의는 사무국(033-248-3246, 3242, 3044 · contact@keliedu.org)으로 하셔도 됩니다.</p>' if d.get('contact') else '') + '</div></section>')
    return out

SVC_CONTENTS = _load_json(os.path.join(OUT, 'content', 'service_contents.json'), {})
CSS = CSS + r"""
/* 서비스 상세: 담긴 교과목·콘텐츠(2026-12-29 유은님, 매뉴얼 기준) */
.sc-box { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 0; border: 1px solid var(--line); border-radius: 18px; background: #fff; overflow: hidden; }
.sc-meta { padding: 28px; background: var(--bg2); display: flex; flex-direction: column; gap: 18px; border-right: 1px solid var(--line); }
.sc-meta .k { display: block; font-size: 13px; font-weight: 700; color: var(--accent); margin-bottom: 4px; }
.sc-meta p { margin: 0; font-size: 17px; font-weight: 700; line-height: 1.55; color: var(--fg); } .sc-meta p.ex { font-size: 15px; font-weight: 500; }
.sc-meta small { color: var(--muted); font-size: 12.5px; line-height: 1.6; margin-top: auto; }
.sc-list { list-style: none; margin: 0; padding: 20px 28px; display: flex; flex-direction: column; }
.sc-list li { position: relative; padding: 12px 0 12px 30px; border-bottom: 1px solid var(--line); font-size: 16px; line-height: 1.6; } .sc-list li:last-child { border-bottom: 0; }
.sc-list li::before { content: ""; position: absolute; left: 0; top: 17px; width: 18px; height: 18px; border-radius: 50%; background: var(--ac, var(--accent)); -webkit-mask: none; }
.sc-list li::after { content: ""; position: absolute; left: 6px; top: 21px; width: 6px; height: 9px; border: solid #fff; border-width: 0 2px 2px 0; transform: rotate(45deg); }
@media (max-width: 760px) { .sc-box { grid-template-columns: 1fr; } .sc-meta { border-right: 0; border-bottom: 1px solid var(--line); padding: 20px; } .sc-list { padding: 8px 20px; } .sc-list li { font-size: 14.5px; } .sc-meta p { font-size: 16px; } }
"""
def svc_contents_html(s):
    c = SVC_CONTENTS.get(s['slug'])
    if not c or not c.get('contents'): return ''
    lis = ''.join(f'<li>{E(x)}</li>' for x in c['contents'])
    ex = f'<div><span class="k">매뉴얼 속 예시</span><p class="ex">{E(c["example"])}</p></div>' if c.get('example') else ''
    return (f'<section class="sec"><div class="wrap"><div class="head"><h2>담긴 교과목과 콘텐츠.</h2><p class="lead">이 서비스가 어떤 교과목에 쓰이고, 안에 어떤 콘텐츠가 담겨 있는지 사용 매뉴얼을 기준으로 정리했습니다.</p></div>'
            f'<div class="sc-box" style="--ac:{area_color(s["area"])}"><div class="sc-meta"><div><span class="k">적용 교과목·분야</span><p>{E(c.get("subject", ""))}</p></div>{ex}<small>근거: {E(c.get("source", ""))}</small></div><ul class="sc-list">{lis}</ul></div></div></section>')

def page_service(s):
    area = AREA_LABEL.get(s['area'], s['area'])
    _hero = f'content/files/svc-thumb/{s["slug"]}.jpg'   # 사무국이 만든 대표 그림(분야 색·이름·핵심 기능·체험판 화면, 2026-12-29 유은님 지시)
    if os.path.exists(os.path.join(OUT, _hero)):
        shot = f'<figure class="svc-hero"><img src="{_hero}?v=20261229" width="1280" height="880" alt="{E(s["name"])} 대표 그림: {E(walk_tag(s["name"]) or s.get("one", ""))}"></figure>'
    elif s.get('img') or s.get('icon'):
        shot = f'<div class="svc" style="background:var(--bg2)">{svc_thumb(s, lazy=False)}</div>'
    else:
        shot = f'<div class="svc"><div class="thumb"><span class="word">{E(s["name"])}</span></div></div><p class="note" style="margin-top:8px">서비스 화면은 등록 예정입니다.</p>'
    links = ''
    if s['url']: links += f'<a class="more" href="{s["url"]}" target="_blank" rel="noopener">서비스 바로가기</a>'
    links += ''.join(vbtn(s['name'], v, cls='more vlink', label=('영상 보기' if len(videos_for(s['name'])) == 1 else v['label'])) for v in videos_for(s['name']))
    links += f'<a class="more" href="{s["manual"] or MANUAL_SITE}" target="_blank" rel="noopener">매뉴얼</a>'
    feats = ''.join(f'<div class="card"><h3>{E(f)}</h3></div>' for f in s['features']) if s['features'] else ('' if s.get('portal_id') else '<div class="card"><h3>핵심 기능</h3><p>사무국 확정 후 반영됩니다.</p></div>')
    usage = f'<p class="lead" style="max-width:760px">{E(s["usage"])}</p>' if s['usage'] else ''
    stages = ''.join(f'<div class="stage {STAGE_CLS[k]}{" on" if k in s["stage"] else ""}"><span class="no">{STAGE_NO[k]}</span>{v}</div>' for k, v in STAGES)
    stage_note = {'manual': f'색이 칠해진 단계가 이 서비스가 맡는 단계입니다. 출처: <a href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI 활용 매뉴얼</a>(수업의 순간마다 HAI ECOSYSTEM이 함께합니다).',
                  'office': '색이 칠해진 단계가 이 서비스가 맡는 단계입니다. HAI 활용 매뉴얼에 아직 배치되지 않은 서비스라 사무국 배치(확정 전)입니다.',
                  'none': '통합 플랫폼·진로 서비스는 특정 수업 단계에 매이지 않습니다.'}[s['stage_src']]
    status = STATUS[s['status']][0] if s['status'] else '확인 중'
    if s.get('launch_date') and s['status'] == 'soon':
        status += f' · {E(str(s["launch_date"]))} 예정'
    provider = '한림대학교 (HAI Ecosystems)'
    roles = f'<dt>대상</dt><dd>{E(" · ".join(s["roles"]))}</dd>' if s.get('roles') else ''
    src = (f'<dt>자료 출처</dt><dd>{E(s["detail"]["source"])}</dd>' if (s.get('detail') or {}).get('source') else '') + (f'<dt>등록 정보</dt><dd><a href="{PORTAL_DEMOS}" target="_blank" rel="noopener">한림 AI 교육 포털</a>에 등록된 정보를 자동으로 가져옵니다{(" (" + E((SVC_LIVE or {}).get("fetched_at", "")) + " 기준)") if SVC_LIVE else ""}.</dd>' if s.get('portal_id') else '')
    _t = next((t for t in TRY_DEMOS if t['svc'] == s['slug']), None)   # 미니 체험판이 있으면 그 자리에서 대화창, 없으면 체험관의 영상·매뉴얼 카드로
    _f = next((d for d in DEMO_ITEMS if svc_slug_of(d['name']) == s['slug']), None)
    _tr = TRIALS.get(s['slug'])
    _w = s['slug'] in WALKS
    try_btn = (f'<a class="btn" href="{E(_tr["url"])}" target="_blank" rel="noopener" data-trial="{s["slug"]}">실제 서비스 체험 ↗</a>' if _tr else '') + (
               f'<button type="button" class="btn{" ghost" if _tr else ""}" data-walk="{s["slug"]}">바로 체험하기</button>' if _w
               else (f'<button type="button" class="btn{" ghost" if _tr else ""}" data-try="{_t["svc"]}">바로 체험하기</button>' if _t
               else (f'<a class="btn{" ghost" if _tr else ""}" href="experience.html#try-{_f["id"]}">체험하기</a>' if _f else ''))) + (
               f'<button type="button" class="btn ghost" data-try="{_t["svc"]}">AI 미니 체험</button>' if (_w and _t) else '')
    siblings = [x for x in SERVICES if x['area'] == s['area'] and x['slug'] != s['slug']]
    sib = ''.join(svc_card(x) for x in siblings[:3])
    body = crumb(('services.html', 'HAI Ecosystems'), (None, s['name'])) + f'''
<section class="hero" style="padding-top:40px;padding-bottom:40px"><div class="wrap">
<span class="ac-chip svc-hero-chip" style="--ac:{area_color(s['area'])}">{E(area)}</span>
<h1>{E(s['name'])}{(' <small style="font-size:.5em;font-weight:500;color:var(--muted)">' + E(s['note']) + '</small>') if s.get('note') else ''}</h1>
<p class="lead">{E(s['head'])}</p>
<div class="acts">{try_btn}{(f'<a class="btn{" ghost" if try_btn else ""}" href="{demo_url(s["slug"])}">데모 신청하기</a>') if demo_url(s["slug"]) else ''}<a class="btn{' ghost' if (demo_url(s['slug']) or try_btn) else ''}" href="join.html?service={s['slug']}#inquiry">도입 문의</a>{links}</div>
{MKT_NOTICE}
</div></section>
<section class="sec" style="padding-top:24px"><div class="wrap">
<div class="grid g2" style="gap:48px;align-items:start">
<div>{shot}</div>
<div style="display:flex;flex-direction:column;gap:24px">
{('<p style="font-size:19px;line-height:1.8">' + E(s['desc']) + '</p>') if s['desc'].rstrip('.') != s['head'].rstrip('.') else ''}
<dl class="kv"><dt>제공</dt><dd>{provider}</dd><dt>운영 상태</dt><dd>{status}</dd>{roles}<dt>이용 방식</dt><dd>시범 도입(무상 또는 협의) → 정식 도입(유상·기관별 협의)</dd><dt>매뉴얼</dt><dd><a href="{s['manual'] or MANUAL_SITE}" target="_blank" rel="noopener">{'PDF 열기' if s['manual'] else 'HAI 활용 매뉴얼 사이트'}</a></dd>{src}</dl>
</div>
</div>
</div></section>
{svc_contents_html(s)}{('<section class="sec alt"><div class="wrap"><div class="head"><h2>핵심 기능.</h2>' + usage + '</div><div class="grid g3">' + feats + '</div></div></section>') if feats else ''}
<section class="sec"><div class="wrap">
<div class="head"><h2>수업의 어느 단계에서 쓰나요.</h2><p class="lead">설계부터 분석·개선까지 수업 6단계 중 이 서비스가 맡는 단계입니다.</p></div>
<div class="stages">{stages}</div>
<p class="note" style="margin-top:12px">{stage_note} <a href="curriculum.html">AI 융합교육과정 보기</a></p>
</div></section>
{svc_detail_html(s)}{'<section class="sec glass"><div class="wrap"><div class="row" style="margin-bottom:20px"><h2 style="font-size:28px">같은 영역의 서비스</h2><a class="more" href="services.html#' + E(s['area']) + '">' + E(area) + ' 전체</a></div><div class="grid g3">' + sib + '</div></div></section>' if sib else ''}
<section class="sec"><div class="wrap"><div class="cta"><h2>내 교과목에 적용하려면.</h2><p class="lead">사무국 상담과 시연부터 시작합니다.</p><div class="acts"><a class="btn" href="join.html?service={s['slug']}#inquiry">도입 문의</a><a class="more" href="archive.html#case">실증 사례 보기</a></div></div></div></section>
'''
    if _t: body += try_modal_html()
    if _w: body += walk_modal_html([s['slug']])
    if _tr: body = body.replace(MKT_NOTICE, trial_box(s['slug'], s['name']) + MKT_NOTICE, 1) + f'<script>{TRIAL_JS}</script>'
    write(f'service-{s["slug"]}.html', f'{s["name"]} · KELI', body, desc=s['head'])

def page_curriculum():
    cols = ''
    for k, v in STAGES:
        items = [s for s in SERVICES if k in s['stage']]
        chips = ''.join(f'<a class="chip{" src-manual" if s["stage_src"] == "manual" else ""}" href="service-{s["slug"]}.html">{E(s["name"])}</a>' for s in items) or '<span class="chip muted">배치 예정</span>'
        cols += f'<div class="flow-step {STAGE_CLS[k]}"><div class="fs-head"><span class="no">{STAGE_NO[k]}</span><span class="lb">{v}</span></div><div class="fs-list">{chips}</div></div>'
    body = crumb(('services.html', 'HAI Ecosystems'), (None, 'AI 융합교육과정')) + f'''
<section class="hero" style="padding-top:48px"><div class="wrap">
<span class="eyebrow">AI 융합교육과정</span>
<h1>수업 설계부터 평가·분석까지,<br>AI를 수업에 결합합니다.</h1>
<p class="lead">HAI Ecosystems를 교과목에 어떻게 결합하는지 보여주는 모델 페이지입니다. 연수 안내가 아니라, 어떤 단계에서 어떤 서비스를 쓰는지를 설명합니다.</p>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head"><h2>수업 6단계와 서비스.</h2><p class="lead">수업의 순간마다 어떤 HAI 서비스가 함께하는지, 단계별로 보여줍니다. 하나의 플랫폼이 전 과정을 대체하기보다 수업 목적과 단계에 따라 여러 서비스를 골라 조합하는 구조입니다.</p></div>
<div class="flow">{cols}</div>
<p class="note" style="margin-top:16px"><span class="chip src-manual" style="height:26px;font-size:12px;margin-right:6px">진한 글씨</span>는 <a href="{MANUAL_SITE}" target="_blank" rel="noopener">HAI 활용 매뉴얼</a>의 "수업의 순간마다, HAI ECOSYSTEM이 함께합니다" 배치를 그대로 옮긴 것이고, 나머지는 매뉴얼에 아직 없는 서비스를 사무국이 배치한 것(확정 전)입니다. {('매뉴얼의 ' + E(', '.join(MANUAL_NOT_IN_KELI)) + '은(는) 한림 AI 교육 포털의 KELI 서비스 목록에 없어 제외했습니다.') if MANUAL_NOT_IN_KELI else ''}</p>
</div></section>
<section class="sec"><div class="wrap">
<div class="head"><h2>AI 결합 수업 모델.</h2><p class="lead">AI 교수·조교·튜터의 활용 정도에 따라 교과목 유형을 단계로 나누고, 수업은 사전지식 → 진단 → 처방의 3단계(HTHT)로 운영합니다.</p></div>
<div class="grid g3">
<div class="card"><span class="k">사전지식</span><h3>학습자가 먼저 익힙니다</h3><p>AI 튜터·코스웨어로 기초 개념을 미리 학습합니다.</p></div>
<div class="card"><span class="k">진단</span><h3>어디서 막히는지 확인합니다</h3><p>적응형 평가와 학습데이터로 수준과 취약점을 진단합니다.</p></div>
<div class="card"><span class="k">처방</span><h3>맞춤 지원으로 완전학습</h3><p>수준에 맞는 힌트·피드백과 교수자의 개별 지도가 이어집니다.</p></div>
</div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head"><h2>운영 계획과 가이드북.</h2></div>
<div class="grid g3">
<a class="card" href="{GUIDE % 'd4ce49e79df9428abbe587634ce096ba'}" target="_blank" rel="noopener"><span class="k">PDF</span><h3>AI 융합교육 활성화를 위한 교육과정 운영 계획</h3><p>한림대학교</p></a>
<a class="card" href="{GUIDE % '7a53ea4f0683488c8d74b873e62de7fd'}" target="_blank" rel="noopener"><span class="k">PDF</span><h3>HTHT 기반 생성형 AI 결합 교과목 수업 가이드북 ver 1.5</h3><p>교육혁신센터</p></a>
<a class="card" href="{GUIDE % '29aa9e48e59f49b695c81b09c000caa6'}" target="_blank" rel="noopener"><span class="k">PDF</span><h3>교수자를 위한 AI 활용 가이드라인</h3><p>교육혁신센터</p></a>
</div>
</div></section>
<section class="sec"><div class="wrap"><div class="cta"><h2>내 교과목에 적용하려면.</h2><p class="lead">사무국 상담과 시연부터 시작합니다.</p><div class="acts"><a class="btn" href="join.html#inquiry">도입 문의</a><a class="more" href="archive.html#case">실증 사례 보기</a></div></div></div></section>
'''
    write('curriculum.html', 'AI 융합교육과정 · KELI', body)

def page_join():
    # 관심 서비스: 한림 AI 교육 포털의 서비스 목록(분류별)에서 자동 생성 — 통합 플랫폼(KELI·HAI-AI)은 제외
    svc_opts, svc_when = svc_opts_html()
    MOU = _mou_partners()
    def _mchip(m, tag='협약'): return (f'<a class="chip mou" href="{m["href"]}" title="관련 행사 보기">' if m['href'] else '<span class="chip mou">') + f'{E(m["name"])}<span class="mou-tag">{tag}</span>' + ('</a>' if m['href'] else '</span>')
    univ = ''.join(f'<span class="chip">{E(u)}</span>' for u in UNIV) + ''.join(_mchip(m) for m in MOU if m['kind'] == '대학')
    corp = ''.join(f'<span class="chip">{E(c)}</span>' for c in CORP) + ''.join(_mchip(m) for m in MOU if m['kind'] == '기업')
    inst = ''.join(_mchip(m) for m in MOU if m['kind'] == '기관')
    # 국내 / 해외 두 묶음 (2026-12-23 유은님 지시). 해외: 해외대학 · 해외기관(기업 포함), MOU 표시
    ab_u = ''.join(_mchip(m, 'MOU') for m in MOU if m['kind'] == '해외대학')
    ab_o = ''.join(_mchip(m, 'MOU') for m in MOU if m['kind'] == '해외기관')
    n_au, n_ao = sum(m['kind'] == '해외대학' for m in MOU), sum(m['kind'] == '해외기관' for m in MOU)
    n_u, n_c, n_i = len(UNIV) + sum(m['kind'] == '대학' for m in MOU), len(CORP) + sum(m['kind'] == '기업' for m in MOU), sum(m['kind'] == '기관' for m in MOU)
    def _grp(label, sub, rows):
        # 종류별 색(2026-12-27 유은님 「색깔로 구분」): 대학 파랑 · 에듀테크 기업 청록 · 기관 보라
        rows = [(h, c, col) for h, c, col in rows if c]
        if not rows: return ''
        inner = ''.join(f'<div class="mem-sub" style="--mc:{col}"><h3 class="mem-h">{h}<span class="mem-n">{c.count("class=\"chip")}곳</span></h3><div class="chips">{c}</div></div>' for h, c, col in rows)
        return f'<div class="mem-grp"><div class="mem-lab"><strong>{label}</strong><span>{sub}</span></div>{inner}</div>'
    dom_sub = f'대학 {n_u}곳 · 에듀테크 기업 {n_c}곳' + (f' · 협력 기관 {n_i}곳' if n_i else '')
    ab_sub = ' · '.join(x for x in [f'대학 {n_au}곳' if n_au else '', f'기관 {n_ao}곳' if n_ao else ''] if x)
    members = _grp('국내', dom_sub, [('대학', univ, '#1E3F8F'), ('에듀테크 기업', corp, '#0891B2'), ('협력 기관', inst, '#7C3AED')]) + _grp('해외', ab_sub, [('대학', ab_u, '#1E3F8F'), ('기업·기관', ab_o, '#7C3AED')])
    body = crumb((None, 'KELI 협의체 참여')) + f'''
<section class="hero" style="padding-top:48px"><div class="wrap">
<span class="eyebrow">KELI 협의체 참여</span>
<h1>모든 참여는<br>KELI 사무국을 통해 시작합니다.</h1>
<p class="lead">대학은 수업 도입으로, 기업은 서비스 등재로, 기관은 공동 과제 제안으로. 첫걸음은 작게 시작합니다.</p>
<div class="acts"><a class="btn" href="#inquiry">도입 문의</a></div>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="head"><h2>참여하면 이런 일이 생깁니다.</h2></div>
<div class="grid g3">
<div class="card"><span class="k">국내외 대학</span><h3>HAI 서비스를 수업에 도입하고, 시범 운영 후 정식 도입</h3><p>첫걸음: 도입 문의와 상담·시연</p></div>
<div class="card"><span class="k">에듀테크 기업</span><h3>Marketplace 등재 후 수업에서 효과 검증</h3><p>첫걸음: 서비스 등재 신청</p></div>
<div class="card"><span class="k">유관기관</span><h3>공동 연구·실증 참여, 정책·표준 근거 확보</h3><p>첫걸음: 공동 과제 제안</p></div>
</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="head"><h2>도입 절차.</h2></div>
{steps4()}
<div class="grid g2" style="margin-top:40px">
<div class="card"><div class="row"><h3>시범 도입 · 실증</h3><span class="badge">무상 또는 협의</span></div><p>실제 수업에 적용해 효과를 확인합니다.</p></div>
<div class="card"><div class="row"><h3>정식 도입</h3><span class="badge">유상 · 기관별 협의</span></div><p>교과목·범위·기간을 정해 운영하며 이용 조건은 KELI 사무국과 협의합니다.</p></div>
</div>
</div></section>

<section class="sec alt"><div class="wrap">
<div class="head"><h2>참여 유형.</h2></div>
<div class="grid g3">
<div class="card"><h3>국내외 대학</h3><p>KELI 협의체 회원으로 참여합니다.</p></div>
<div class="card"><h3>해외 대학·기관</h3><p>현지화 라이선스와 국제 프로그램으로 참여합니다.</p></div>
<div class="card"><h3>에듀테크 기업</h3><p>Marketplace 등재와 공동 개발로 참여합니다.</p></div>
</div>
</div></section>

<section class="sec" id="members"><div class="wrap">
<div class="head"><h2>함께하는 기관.</h2><p class="lead">국내 {n_u + n_c + n_i}곳{f', 해외 {n_au + n_ao}곳' if n_au + n_ao else ''}의 대학·기업·기관이 함께하고 있습니다.</p></div>
{members}
<p class="note" style="margin-top:16px">2026. 10. 기준 KELI 포털 파트너 목록입니다. <span class="mou-tag">협약</span> 표시는 행사 게시판의 협약 체결 행사에서 자동으로 더한 기관, <span class="mou-tag">MOU</span> 표시는 협약(MOU)을 맺은 해외 대학·기관입니다. 가입·탈퇴에 따라 갱신됩니다.</p>
</div></section>

<section class="sec alt" id="inquiry"><div class="wrap">
<div class="grid g2" style="gap:48px;align-items:start">
<div class="head" style="margin:0"><h2>도입·참여 문의.</h2><p class="lead">기관명·관심 서비스·적용 교과목을 적어 보내 주세요. 사무국이 이메일로 답변드립니다.</p>
{MKT_NOTICE}
<div class="card" style="margin-top:8px"><span class="k">이메일로 보내시려면</span><p><span class="copy">{EMAIL} <button type="button" class="btn sm ghost" data-copy="{EMAIL}">복사</button></span></p><p>메일 제목 앞에 [서비스 도입 문의]를 붙여 주시면 빠릅니다.</p><p>소식은 <a href="{INSTA}" target="_blank" rel="noopener">Instagram @hallym_keli</a>에서도 볼 수 있습니다.</p></div></div>
<form class="form" data-inquiry novalidate>
<div style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden" aria-hidden="true"><label>이 칸은 비워 두세요<input type="text" name="hp" tabindex="-1" autocomplete="off"></label></div>
<div class="field"><label for="f-type">참여 유형</label><select id="f-type" name="type" required><option value="">선택</option><option value="univ">국내 대학</option><option value="abroad">해외 대학·기관</option><option value="company">에듀테크 기업</option><option value="agency">유관기관</option></select><span class="msg">참여 유형을 선택해 주세요.</span></div>
<div class="grid g2" style="gap:16px">
<div class="field"><label for="f-org">기관명</label><input id="f-org" name="org" type="text" required placeholder="예) ○○대학교"><span class="msg">기관명을 입력해 주세요.</span></div>
<div class="field"><label for="f-name">담당자</label><input id="f-name" name="name" type="text" required placeholder="성명"><span class="msg">담당자 성명을 입력해 주세요.</span></div>
<div class="field"><label for="f-email">이메일</label><input id="f-email" name="email" type="email" required placeholder="name@univ.ac.kr"><span class="msg">이메일 주소를 확인해 주세요.</span></div>
<div class="field"><label for="f-tel">연락처</label><input id="f-tel" name="tel" type="tel" placeholder="선택"></div>
</div>
<div class="field"><label>관심 서비스</label><span class="hint">영역별로 골라 주세요. 여러 개를 고를 수 있습니다. 기업은 등재 희망 서비스명을 아래 내용에 적어 주세요.</span><div class="chipgrps" id="svc-opts">{svc_opts}</div><span class="hint" id="svc-src">목록은 한림 AI 교육 포털(ai.hallym.ac.kr/hallym-ai)에서 매일 자동으로 가져옵니다{(' · ' + svc_when + ' 기준') if svc_when else ''}.</span></div>
<div class="field"><label for="f-course">적용 교과목</label><input id="f-course" name="course" type="text" placeholder="예) 선형대수학 (2027-1학기, 수강 60명)"></div>
<div class="field"><label for="f-body">문의 내용</label><textarea id="f-body" name="body" rows="5" placeholder="원하시는 참여 방식, 일정, 궁금한 점을 적어 주세요."></textarea></div>
<label class="chk"><input type="checkbox" id="f-agree" required><span>개인정보 수집·이용에 동의합니다. 문의 처리 목적으로만 이용하며 처리 후 파기합니다. <a href="privacy.html">개인정보처리방침</a></span></label>
<div><button class="btn" type="submit">문의 보내기</button></div>
<div class="done"><span>접수되었습니다. 접수번호 <code></code> · 한림대학교 KELI 사무국이 입력하신 이메일로 답변드립니다. 확인 메일이 곧 도착합니다.</span></div>
<div class="fail" hidden style="padding:14px 16px;border-radius:12px;background:#fff4f2;color:#b3261e;font-size:14px"></div>
</form>
</div>
</div></section>
'''
    write('join.html', 'KELI 협의체 참여 · KELI', body)

ARCH_ICON = {'pdf': 'PDF', 'doc': '문서', 'video': '영상', 'link': '링크', 'image': '이미지'}
def arch_has_page(a):
    fs = a.get('files') or []
    return bool(a.get('body')) or len(fs) > 1 or (fs and a.get('url'))
def arch_meta(a):
    bits = [a.get('org') or '', a.get('author') or '', a.get('period') or a.get('date') or '']
    return ' · '.join(E(b) for b in bits if b)
def arch_card(a):
    href, ext = arch_href(a)
    cover = f'<img src="{E(a["cover"])}" alt="" loading="lazy">' if a.get('cover') else f'<span class="acover-ph"><span>{E(a["title"])}</span></span>'
    return (f'<a class="acard" href="{E(href)}"{ext}><span class="acover">{cover}</span>'
            f'<span class="abody"><span class="m"><span class="badge">{ARCH_ICON.get(a.get("type"), "자료")}</span></span><strong class="t">{E(a["title"])}</strong><span class="m">{arch_meta(a)}</span></span></a>')
def arch_href(a):
    """목록에서 누르면: 설명 글·첨부 여러 개 → 자료 페이지 / 외부 주소 → 새 창 / 파일 하나 → 그 파일"""
    if arch_has_page(a):
        return f'archive-{a["id"]}.html', ''
    fs = a.get('files') or []
    if a.get('url'):
        return a['url'], ' target="_blank" rel="noopener"'
    if fs:
        return fs[0]['url'], ' target="_blank" rel="noopener"'
    return 'archive.html', ''

def page_archive():
    def row(a):
        href, ext = arch_href(a)
        fs = a.get('files') or []
        extra = (f' · {E(a["author"])}' if a.get('author') else '') + (f' · 첨부 {len(fs)}' if len(fs) > 1 else '')
        return f'<a class="li" href="{E(href)}"{ext}><span><span class="badge" style="margin-right:8px">{ARCH_ICON.get(a.get("type"), "자료")}</span><span class="t">{E(a["title"])}</span><br><span class="m">{E(a.get("org", ""))}{extra}</span></span><span class="d">{E(a.get("date", ""))}</span></a>'
    for a in ARCHIVE:
        if arch_has_page(a): page_archive_detail(a)
    secs = ''
    for key, label in ARCH_CATS:
        items = [a for a in ARCHIVE if a['cat'] == key]
        rows = ''.join(row(a) for a in items) if items else '<p class="muted" style="padding:20px 4px;border-bottom:1px solid var(--line)">아직 등록된 자료가 없습니다.</p>'
        secs += f'''
<section class="sec" id="{key}" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px"><a href="archive-{key}.html" style="color:inherit">{label}</a></h2><a class="more" href="archive-{key}.html">전체 보기 · {len(items)}건</a></div><div class="list">{rows}</div>
</div></section>'''
        page_archive_cat(key, label, items, row)
    body = crumb((None, '아카이브')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap">
<span class="eyebrow">아카이브</span>
<h1>검증된 경험을<br>다음 대학의 근거로.</h1>
<p class="lead">매뉴얼과 연구 보고서, 실증 사례를 한 곳에 모았습니다.</p>
</div></section>{secs}
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<p class="note">자료는 새 창에서 열립니다. 일부 PDF는 한림 AI 교육 포털에 있습니다.</p>
</div></section>
'''
    write('archive.html', '아카이브 · KELI', body)

# 분류 안 묶음(2026-12-28 유은님): 기술 동향·연구를 인사이트처럼 자료 종류별로 나눠 본다. archive.json 의 "sub" 가 있으면 그것을, 없으면 제목으로 정한다
ARCH_SUBS = {'trend': [
    ('monthly', '월간 솔루션 분석 보고서', '매달 에듀테크 도구 하나를 골라, 기능과 수업 활용을 분석합니다.'),
    ('research', '연구 보고서', '대학 AI 교육의 수요와 운영 모델을 분석한 연구 보고서입니다.'),
    ('paper', '학술 논문', 'KELI 사무국 연구진이 학술지에 발표한 논문입니다.')]}
def arch_sub(a):
    if a.get('sub'): return a['sub']
    t = a.get('title', '')
    if t.startswith('월간 에듀테크 솔루션 분석 보고서'): return 'monthly'
    if a.get('id') == 'ai-literacy-paper' or t.startswith('[논문]') or a.get('kind') == 'paper': return 'paper'
    return 'research'
CSS = CSS + r"""
.list [hidden] { display: none !important; }
.ins-ser.arc-ser { grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 16px; } .ins-ser.arc-ser a { padding: 22px; } .ins-ser.arc-ser b { font-size: 18px; } .ins-ser a[data-tabgo] { cursor: pointer; } .ins-ser a[data-tabgo].on { border-color: var(--accent); box-shadow: inset 0 0 0 1px var(--accent); }
"""
def page_archive_cat(key, label, items, row):
    subs = [(k, l, d) for k, l, d in ARCH_SUBS.get(key, []) if any(arch_sub(a) == k for a in items)]
    if subs:
        rows = ''.join(row(a).replace('<a class="li"', f'<a class="li" data-key="{arch_sub(a)}"', 1) for a in items)
        cards = ''.join(f'<a href="#list" data-tabgo="arc|{k}"><small>{sum(1 for a in items if arch_sub(a) == k)}건</small><b>{E(l)}</b><span class="muted">{E(d)}</span></a>' for k, l, d in subs)
        body = crumb(('archive.html', '아카이브'), (None, label)) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">아카이브</span><h1>{E(label)}.</h1><p class="lead">{E(ARCH_CAT_LEAD.get(key, ''))}</p></div></section>
<section class="sec" style="padding-top:0;padding-bottom:48px"><div class="wrap narrow" style="max-width:900px"><h2 style="font-size:24px;margin-bottom:16px">자료 종류</h2><div class="ins-ser arc-ser">{cards}</div></div></section>
<section class="sec" style="padding-top:0" id="list"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:24px">전체 자료 <span class="muted small" data-count="arc">{len(items)}개</span></h2>{tabs('arc', [(k, l.replace('솔루션 분석 ', '')) for k, l, d in subs])}</div><div class="list" data-items="arc">{rows}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px"><p class="note">자료는 새 창 또는 자료 페이지에서 열립니다. 다른 분류: {' · '.join(f'<a href="archive-{k}.html">{l}</a>' for k, l in ARCH_CATS if k != key)}</p></div></section>
<script>document.querySelectorAll('[data-tabgo]').forEach(function(a){{ a.addEventListener('click',function(){{ var p=a.getAttribute('data-tabgo').split('|'), b=document.querySelector('[data-tabs="'+p[0]+'"] .tab[data-val="'+p[1]+'"]'); if(b) b.click(); document.querySelectorAll('[data-tabgo]').forEach(function(x){{ x.classList.toggle('on',x===a); }}); }}); }}); document.querySelectorAll('[data-tabs="arc"] .tab').forEach(function(t){{ t.addEventListener('click',function(){{ var v=t.getAttribute('data-val'); document.querySelectorAll('[data-tabgo]').forEach(function(x){{ x.classList.toggle('on',x.getAttribute('data-tabgo')==='arc|'+v); }}); }}); }});</script>
'''
        write(f'archive-{key}.html', f'{label} · KELI 아카이브', body)
        return
    rows = ''.join(row(a) for a in items) if items else '<p class="muted" style="padding:20px 4px;border-bottom:1px solid var(--line)">아직 등록된 자료가 없습니다.</p>'
    body = crumb(('archive.html', '아카이브'), (None, label)) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">아카이브</span><h1>{E(label)}.</h1><p class="lead">{E(ARCH_CAT_LEAD.get(key, ''))}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">{E(label)}</h2><span class="muted small">{len(items)}개 자료</span></div><div class="list">{rows}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px"><p class="note">자료는 새 창 또는 자료 페이지에서 열립니다. 다른 분류: {' · '.join(f'<a href="archive-{k}.html">{l}</a>' for k, l in ARCH_CATS if k != key)}</p></div></section>
'''
    write(f'archive-{key}.html', f'{label} · KELI 아카이브', body)

def page_archive_detail(a):
    cat = dict(ARCH_CATS).get(a.get('cat'), '아카이브')
    files = a.get('files') or []
    pdfs = [f for f in files if str(f.get('url', '')).lower().endswith('.pdf')]
    fl = ''
    if files:
        rows = ''
        for f in files:
            size = f' <span class="muted small">({E(f["size"])})</span>' if f.get('size') else ''
            rows += f'<li><a href="{E(f["url"])}" target="_blank" rel="noopener" download>{E(f["name"])}</a>{size}</li>'
        fl = file_gallery(files, a.get('body') or '') + f'<div class="art-files"><strong>자료 파일</strong><ul>{rows}</ul></div>'
    acts = ''
    if pdfs:
        size = f' ({E(pdfs[0]["size"])})' if pdfs[0].get('size') else ''
        acts += f'<a class="btn" href="#viewer">PDF 바로 보기</a><a class="btn ghost" href="{E(pdfs[0]["url"])}" download>내려받기{size}</a>'
    elif files:
        acts += f'<a class="btn" href="{E(files[0]["url"])}" target="_blank" rel="noopener" download>내려받기</a>'
    if a.get('url'):
        acts += f'<a class="btn{" ghost" if acts else ""}" href="{E(a["url"])}" target="_blank" rel="noopener">{E(a.get("url_label") or "원문 · 외부 주소")}</a>'
    cover = ''   # 사무국 결정(2026-11-03): 아카이브에 표지 그림을 쓰지 않음
    viewer = ''
    if pdfs:
        f = pdfs[0]
        viewer = (f'<section class="sec" id="viewer" style="padding-top:0"><div class="wrap"><div class="row" style="margin-bottom:12px"><h2 style="font-size:24px">본문 보기</h2>'
                  f'<a class="more" href="{E(f["url"])}" target="_blank" rel="noopener">새 창에서 열기</a></div>'
                  f'<iframe class="pdf-frame" src="{E(f["url"])}#view=FitH" title="{E(a["title"])} PDF" loading="lazy"></iframe>'
                  f'<p class="note" style="margin-top:10px">휴대전화에서는 첫 장만 보일 수 있습니다. 그럴 때는 내려받기를 눌러 주세요.</p></div></section>')
    others = [o for o in ARCHIVE if o['id'] != a['id'] and o.get('cat') == a.get('cat')]
    others_html = ''
    if others:
        rr = ''
        for o in others[:5]:
            h, ext = arch_href(o)
            rr += li_row(E(h), o['title'], [(ARCH_ICON.get(o.get('type'), '자료'), '')], E(o.get('org', '')) + ((' · ' + E(o['author'])) if o.get('author') else ''), E(o.get('date', '')), ext)
        others_html = f'<div class="list">{rr}</div>'
    meta = arch_meta(a) + ((' · ' + E(a['date'])) if a.get('period') and a.get('date') else '')
    article = f'<article class="art">{html_body(a["body"])}</article>' if a.get('body') else ''
    body = crumb(('archive.html', '아카이브'), (f'archive-{a.get("cat", "")}.html', cat), (None, a['title'])) + f'''
<section class="hero" style="padding-top:40px;padding-bottom:40px"><div class="wrap"><div class="arch-hero">
{cover}
<div class="arch-info"><span class="eyebrow">아카이브 · {E(cat)}</span><h1 data-fit="22" style="font-size:clamp(26px,3.6vw,38px)">{headline(a["title"])}</h1>{share_btn()}
<p class="muted">{meta}</p>
<div class="acts">{acts}</div></div>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
{article}
{fl}
</div></section>
{viewer}
<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">{E(cat)}의 다른 자료</h2><a class="more" href="archive-{E(a.get("cat", ""))}.html">전체 보기</a></div>
{others_html or '<p class="muted small">다른 자료가 없습니다.</p>'}
</div></section>
'''
    write(f'archive-{a["id"]}.html', f'{a["title"]} · KELI 아카이브', body, desc=(_inner_text(html_body(a['body']))[:150] if a.get('body') else f'{cat} · {a.get("org", "")}'))

def page_news_hub():
    pr = ''.join(pr_row(it, summary=False) for it in PRESS_ALL[:3])
    ev = ''.join(li_row(ev_href(it), it['title'], [(E((it.get('badges') or ['행사'])[0]), '')], ' · '.join(E(x) for x in (it.get('when'), it.get('place')) if x), E((it.get('start') or '')[:10].replace('-', '.')), f' data-ev="{it["id"]}"') for it in FEED_ITEMS[:3])
    nt = ''.join(li_row(f'notice-{n["id"]}.html', n['title'], n_badges(n), E(n.get('summary') or ''), E(n.get('date', ''))) for n in NOTICES[:3])
    body = crumb((None, '소식')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">소식</span><h1>소식.</h1></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">공지사항</h2><a class="more" href="notice.html">전체 보기</a></div><div class="list">{nt}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">행사</h2><a class="more" href="events.html">전체 보기</a></div><div class="list" data-events="rows" data-pages="{FEED_IDS}">{ev}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">인사이트</h2><a class="more" href="insight.html">전체 보기</a></div>
<div class="ins-grid">{''.join(ins_card(x) for x in INS_POSTS[:3])}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">영상</h2><a class="more" href="videos.html">전체 보기</a></div>
<div class="grid g2 vids" data-videos="hub">{''.join(vid_card(v) for v in (VIDEOS_KELI + VIDEOS_REL)[:2])}</div>
<p class="note" style="margin-top:12px">썸네일을 누르면 이 자리에서 바로 재생됩니다. 출처: 한림대학교 유튜브(@HALLYMNEWS).</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">뉴스레터</h2><a class="more" href="newsletter.html">지난 호 보기</a></div>
<form class="form" data-demo="nl" style="padding:24px;gap:12px" novalidate>
<div class="field"><label for="nl-email">KELI 소식을 이메일로 받아 보세요</label><div style="display:flex;gap:8px;flex-wrap:wrap"><input id="nl-email" type="email" placeholder="이메일 주소" required style="flex:1;min-width:200px"><button class="btn" type="submit">구독하기</button></div><span class="msg">이메일 주소를 확인해 주세요.</span></div>
<div class="done"><span>구독 신청이 접수되었습니다. 확인 메일의 링크를 누르면 구독이 완료됩니다. (접수번호 <code></code>)</span></div>
</form>
<div class="row" style="margin:32px 0 16px"><h3 style="font-size:20px">보도자료</h3><a class="more" href="newsletter.html#press">전체 보기</a></div>
<div class="list" data-press="rows" data-pages="{PRESS_IDS}">{pr}</div>
</div></section>
'''
    write('news.html', '소식 · KELI', body)

_IMG_RE = re.compile(r'\.(png|jpe?g|gif|webp|svg|avif)(\?.*)?$', re.I)
def is_image_file(f):
    return bool(_IMG_RE.search(str(f.get('url', '')) or '')) or bool(_IMG_RE.search(str(f.get('name', '')) or ''))

def thumb_for(url):
    """content/files/.../x.jpg 와 같은 자리의 thumb/x.jpg 가 있으면 그것을 목록용 작은 그림으로 쓴다."""
    u = url or ''
    if '/' not in u or u.startswith('http'): return u
    d, b = u.rsplit('/', 1); cand = f'{d}/thumb/{b}'
    return cand if os.path.exists(os.path.join(OUT, cand)) else u

def album_images(files, body=''):
    return [f for f in (files or []) if is_image_file(f) and (f.get('url') or '') not in (body or '')]

def file_gallery(files, body=''):
    """첨부 가운데 그림 파일(png · jpg · gif · webp · svg)은 목록 위에 바로 보여 준다. 본문에 이미 넣은 그림은 다시 보여 주지 않는다.
    8장 이상이면 사진첩(앨범)형 격자로, 작은 그림(thumb/)이 있으면 그것을 쓰고 누르면 원본이 열린다."""
    imgs = album_images(files, body)
    if not imgs:
        return ''
    album = len(imgs) >= 8
    def cap(f):
        c = f.get('caption') or ''
        if not c and not album: c = re.sub(r"\.[^.]+$", "", f["name"])
        return f'<figcaption>{E(c)}</figcaption>' if c else ''
    figs = ''.join(f'<figure class="art-fig gal-item"><a href="{E(f["url"])}" target="_blank" rel="noopener"><img src="{E(thumb_for(f["url"]))}" data-full="{E(f["url"])}" alt="{E(f.get("caption") or f["name"])}" loading="lazy"></a>{cap(f)}</figure>' for f in imgs)
    return f'<div class="gallery{" one" if len(imgs) == 1 else ""}{" album" if album else ""}">{figs}</div>'

def notice_files(n):
    fs = n.get('files') or []
    if not fs:
        return ''
    imgs = album_images(fs, n.get('body') or '')
    album = len(imgs) >= 8
    rest = [f for f in fs if not (album and f in imgs)]
    items = ''.join(f'<li><a href="{E(f["url"])}" target="_blank" rel="noopener" download>{E(f["name"])}</a>{(" <span class=\"muted small\">(" + E(f["size"]) + ")</span>") if f.get("size") else ""}</li>' for f in rest)
    if album:
        items = f'<li><span class="muted">사진 {len(imgs)}장 — 위 갤러리에서 누르면 크게 볼 수 있고, 크게 본 화면의 "원본 새 창"으로 내려받을 수 있습니다.</span></li>' + items
    return file_gallery(fs, n.get('body') or '') + '<div class="art-files"><strong>첨부파일</strong><ul>' + items + '</ul></div>'

def page_notice():
    rows = ''
    for n in NOTICES:
        link = f'<p style="margin-top:8px"><a class="more" href="{E(n["link"])}">관련 페이지</a></p>' if n.get('link') else ''
        pin = '<span class="badge live" style="margin-right:8px">고정</span>' if n.get('pinned') else ''
        summ = f'<br><span class="m">{E(n["summary"])}</span>' if n.get('summary') else ''
        rows += li_row(f'notice-{n["id"]}.html', n['title'], n_badges(n), E(n.get('summary') or ''), E(n.get('date', '')), f' id="{n["id"]}" data-key="{_NOTICE_KEY.get(n["cat"], n["cat"])}"')   # 목록은 글 페이지로 연결(2026. 12. 9. 유은님: 본문은 글 페이지 화면으로 통일)
        page_notice_detail(n)
    body = crumb(('news.html', '소식'), (None, '공지사항')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">공지사항</span><h1>공지사항.</h1><p class="lead">제목을 누르면 본문을 볼 수 있습니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:20px">{tabs('ntc', NOTICE_CATS)}</div>
<div class="list" data-items="ntc">{rows}</div>
</div></section>
'''
    write('notice.html', '공지사항 · KELI', body)

def page_notice_detail(n):
    others = ''.join(li_row(f'notice-{o["id"]}.html', o['title'], n_badges(o), E(o.get('summary') or ''), E(o.get('date', ''))) for o in NOTICES if o['id'] != n['id'])
    link = f'<p><a class="btn ghost sm" href="{E(n["link"])}">관련 페이지</a></p>' if n.get('link') else ''
    body = crumb(('news.html', '소식'), ('notice.html', '공지사항'), (None, n['title'])) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap" style="max-width:1160px">
<span class="eyebrow">공지사항 · {E(n["cat"])}</span><h1 data-fit="22" style="font-size:clamp(26px,3.2vw,40px)">{headline(n["title"])}</h1>{share_btn()}
{('<p class="lead" data-fit="14" style="margin:4px auto 0;font-size:clamp(15px,1.6vw,19px)">' + E(n['summary']) + '</p>') if n.get('summary') else ''}<p class="muted">{E(n.get("date", ""))} · KELI 사무국</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<article class="art">{html_body(n["body"])}</article>
{notice_files(n)}{link}
</div></section>
<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">다른 공지</h2><a class="more" href="notice.html">전체 보기</a></div>
<div class="list">{others}</div>
</div></section>
'''
    write(f'notice-{n["id"]}.html', f'{n["title"]} · KELI 공지사항', body, desc=(n.get('summary') or _inner_text(html_body(n['body'])))[:150])

def page_events():
    rows = ''.join(ev_row(it) for it in FEED_ITEMS)
    upcoming = [it for it in FEED_ITEMS if ev_status(it)[0] != 'ended']
    body = crumb(('news.html', '소식'), (None, '행사')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">행사</span><h1>국제 심포지엄, 데모데이, 매칭데이.</h1><p class="lead">예정된 행사가 등록되면 가장 위에 보이고, 참가 신청을 바로 할 수 있습니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="empty" style="margin-bottom:28px" data-ev-empty{"" if not upcoming else " hidden"}>지금 예정된 행사가 없습니다. 지난 행사는 아래에서 볼 수 있습니다.</div>
<div class="list" data-events="list" data-pages="{FEED_IDS}">{rows}</div>
<p class="note" style="margin-top:16px">{FEED_NOTE} 원문은 각 행사 페이지의 "원문 보기"로 열 수 있습니다.</p>
</div></section>
'''
    write('events.html', '행사 · KELI', body)

SHARE_ICON = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>'
def share_btn(url=''):
    """게시글 주소 복사 단추(2026. 12. 9.). url 이 없으면 지금 페이지 주소"""
    return f'<div class="share-row"><button type="button" class="share-btn" data-share{(' data-url="' + E(url) + '"') if url else ''} aria-label="이 글 주소 복사">{SHARE_ICON}<span>주소 복사</span></button></div>'

_HL_PART = re.compile(r'(?:에서|으로|에게|부터|까지|와의|과의|로서|으로서|은|는|을|를|와|과|에|로|의|및)$')
_HL_NOT = re.compile(r'(?:결과|효과|학과|성과|교과|통과|부과|초과|회의|주의|논의|정의|강의|협의|합의|건의|문의|토의|의의|모의|경로|진로|과로)$')

def headline(t):
    """글 제목(헤드라인) 줄바꿈 규칙(2026. 12. 9. 유은님): 쉼표·마침표·물음표·느낌표 뒤에서 줄을 바꾸고 각 줄은 한 줄로.
    구두점이 없는 긴 줄은 가운데에 가까운 조사 뒤를 후보(.hl-b)로 표시해 두고, 최소 크기로도 넘칠 때만 그 자리에서 바꾼다"""
    t = (t or '').strip()
    segs, cur, depth = [], '', 0
    i = 0
    while i < len(t):
        c = t[i]; cur += c
        if c in '([{「『“‘<《': depth += 1
        elif c in ')]}」』”’>》' and depth: depth -= 1
        nxt = t[i + 1] if i + 1 < len(t) else ''
        prev = t[i - 1] if i else ''
        nn = t[i + 2] if i + 2 < len(t) else ''
        if depth == 0 and c == ' ' and nxt in '—–' and len(cur.strip()) >= 8:
            segs.append(cur.strip()); cur = ''
        if depth == 0 and c in ',.?!…:' and nxt == ' ' and nn not in '([' and not (c == '.' and prev.isdigit()) and len(cur.strip()) >= 8:
            segs.append(cur.strip()); cur = ''
        i += 1
    if cur.strip(): segs.append(cur.strip())
    out = []
    for sg in segs:
        words = sg.split(' ')
        best, bd, pos = None, None, 0
        if len(words) >= 3:
            total = len(sg)
            for k, w in enumerate(words[:-1]):
                pos += len(w) + 1
                pre = ' '.join(words[:k + 1])
                bal = sum(pre.count(o) - pre.count(c) for o, c in ('()', '[]', '「」', '『』', '“”', '‘’', '《》', '<>'))
                if _HL_PART.search(w) and not _HL_NOT.search(w) and not re.search(r'[()\[\]]', w) and bal == 0:
                    d = abs(pos - total / 2)
                    if d < total * 0.3 and (bd is None or d < bd): best, bd = k, d
        if best is None:
            out.append(title_nb(sg))
        else:
            out.append(title_nb(' '.join(words[:best + 1])) + '<span class="hl-b"></span> ' + title_nb(' '.join(words[best + 1:])))
    return '<br>'.join(out)

def title_nb(t):
    """제목 속 「낱말(약어)」을 한 덩어리로 묶어 괄호가 다음 줄로 떨어지지 않게 한다"""
    return re.sub(r'(\S+\([^()\s]{1,20}\))', r'<span style="white-space:nowrap">\1</span>', E(t))

EV_FACTS = {k: v for k, v in _load_json(os.path.join(CONTENT, 'event_facts.json'), {}).items() if isinstance(v, dict)}
def page_feed_event(it):
    k, t = ev_status(it)
    posted = it.get('posted') or (it.get('start') or '')[:10].replace('-', '.')
    files = ''.join(f'<a class="li" href="{f["url"]}" target="_blank" rel="noopener"><span><span class="badge" style="margin-right:8px">파일</span><span class="t">{E(f["name"])}</span></span><span class="d">내려받기</span></a>' for f in it.get('files', []))
    others = ''.join(li_row(ev_href(o), o['title'], [(E((o.get('badges') or ['행사'])[0]), '')], ' · '.join(E(x) for x in (o.get('when'), o.get('place')) if x), E((o.get('start') or '')[:10].replace('-', '.'))) for o in FEED_ITEMS if o['id'] != it['id'])
    closed = k == 'ended'
    dis = ' disabled' if closed else ''
    body_html = restyle(it.get('body_html'), 'event') or f'<div class="art"><p class="art-lead">{E(it.get("summary") or "")}</p></div>'
    # 이 행사 페이지를 '관련 페이지'로 둔 공지(행사 사진·결과 보고 등)를 자동으로 잇는다
    rel = ''.join(f'<a class="li" href="notice-{n["id"]}.html"><span><span class="badge" style="margin-right:8px">{E(n["cat"])}</span><span class="t">{E(n["title"])}</span></span><span class="d">{E(n.get("date", ""))}</span></a>' for n in NOTICES if (n.get('link') or '') == ev_href(it))
    related = f'<div class="head" style="margin-top:40px"><h2>관련 소식.</h2></div><div class="list">{rel}</div>' if rel else ''
    fx = EV_FACTS.get(str(it['id'])) or {}
    _st = it.get('start') or ''
    _wd = re.search(r'\(([월화수목금토일])\)', it.get('when') or '')
    tile = (f'<div class="ev-date"><span class="y">{_st[:4]}</span><b>{int(_st[5:7])}. {int(_st[8:10])}.</b><span class="w">{_wd.group(1) + "요일" if _wd else ""}</span></div>') if len(_st) >= 10 else ''
    _when = re.sub(r'^\d{4}\.\d{1,2}\.\d{1,2}\([^)]*\)\s*', '', it.get('when') or '') if ' ~ ' not in (it.get('when') or '') else (it.get('when') or '')
    places = [x.strip() for x in (it.get('place') or '').split(' / ') if x.strip()]
    rows = (f'<dt>시간</dt><dd>{E(_when)}</dd>' if _when else '') + (f'<dt>장소</dt><dd>{"<br>".join(E(x) for x in places)}</dd>' if places else '') + (f'<dt>함께한 곳</dt><dd>{E(fx["who"])}</dd>' if fx.get('who') else '') + (f'<dt>형태</dt><dd>{E(fx["kind"])}</dd>' if fx.get('kind') else '')
    pts = ''.join(f'<li>{E(x)}</li>' for x in fx.get('points') or [])
    _photos = it.get('photos') or [{'src': m, 'caption': ''} for m in re.findall(r'<img src="([^"]+)"', it.get('body_html') or '')] or ([{'src': it['thumb'], 'caption': ''}] if it.get('thumb') else [])
    gal = ''.join(f'<figure><img src="{E(ph["src"])}" alt="{E(ph.get("caption") or it["title"])}" loading="lazy">' + (f'<figcaption>{E(ph["caption"])}</figcaption>' if ph.get('caption') else '') + '</figure>' for ph in _photos[:4])
    one = fx.get('one') or (it.get('summary') or '')
    body = crumb(('news.html', '소식'), ('events.html', '행사'), (None, it['title'])) + f'''
<section class="hero" style="padding-top:40px;padding-bottom:28px"><div class="wrap narrow" style="max-width:900px">
<span class="eyebrow">KELI 행사{(" · " + E(fx["kind"])) if fx.get("kind") else ""}</span>
<h1 data-fit="22" style="font-size:clamp(26px,3.4vw,42px)">{headline(it['title'])}</h1>{share_btn()}
<p class="lead" style="margin-top:6px">{E(one)}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="ev-card">{tile}<div class="ev-info"><div class="ev-st">{ev_badge(it)}</div><dl>{rows}</dl></div></div>
{('<div class="ev-pts"><h2>이런 자리였습니다</h2><ul>' + pts + '</ul></div>') if pts else ''}
{('<div class="ev-gal' + (' one' if len(_photos[:4]) == 1 else '') + '">' + gal + '</div>') if gal else ''}
<details class="ev-more"><summary>원문 전체 보기</summary>{body_html}<p class="note">출처: AI교육확산센터 소식 · <a href="{it['url']}" target="_blank" rel="noopener">원문 열기</a> · 게시일 {E(posted)}</p></details>
{related}
{('<div class="head" style="margin-top:40px"><h2>첨부파일.</h2></div><div class="list">' + files + '</div>') if files else ''}
</div></section>
'''
    if not closed:
        body += f'''<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="head"><h2>참가 신청.</h2><p class="lead">{'이 행사는 접수가 마감되었습니다. 다음 행사에서는 같은 양식으로 신청합니다.' if closed else '아래 양식으로 신청하면 접수번호와 확인 메일을 받습니다.'}</p></div>
<form class="form" data-demo="evt" novalidate>
<div class="field"><label for="e-type">참가 대상</label><select id="e-type"{dis}><option>교원·교육관계자</option><option>기업·기관</option><option>정부·공공</option><option>학생</option></select></div>
<div class="grid g2" style="gap:16px">
<div class="field"><label for="e-name">성명</label><input id="e-name" type="text"{dis} placeholder="국문"></div>
<div class="field"><label for="e-org">소속</label><input id="e-org" type="text"{dis} placeholder="기관명"></div>
<div class="field"><label for="e-email">이메일</label><input id="e-email" type="email"{dis} placeholder="1인 1신청 · 중복 신청은 자동으로 막힙니다"></div>
<div class="field"><label for="e-tel">연락처</label><input id="e-tel" type="tel"{dis}></div>
</div>
<div class="field"><label>관심 분야</label><div class="chips"><span class="chip">AI 코스웨어</span><span class="chip">학습분석·교육 데이터</span><span class="chip">대학 행정·학생지원 AI</span><span class="chip">전공 특화 LLM</span><span class="chip">국제협력·공동연구</span></div></div>
<div>{'<button class="btn disabled" type="button" disabled>접수 마감</button>' if closed else '<button class="btn" type="submit">참가 신청</button>'}</div>
<div class="done"><span>신청이 접수되었습니다. 접수번호 <code></code> · 확인 메일을 보내 드립니다. (시연 화면)</span></div>
</form>
</div></section>
'''
    body += f'''<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:26px">다른 행사</h2><a class="more" href="events.html">전체 보기</a></div><div class="list">{others}</div>
</div></section>
'''
    write(ev_href(it), f'{it["title"]} · KELI', body)

def page_newsletter():
    rows = ''.join(pr_row(it) if pr_key(it) == 'hallym' else pr_row(it).replace('<a ', '<a hidden ', 1) for it in PRESS_ALL)   # 기본 탭은 한림대학교
    _n = {k: len([x for x in PRESS_ALL if pr_key(x) == k]) for k, _ in PRESS_TABS}
    _n['all'] = len(PRESS_ALL)
    press_tabs = '<div class="tabs" role="group" aria-label="보도자료 출처" data-press-tabs>' + ''.join(f'<button type="button" class="tab" data-val="{k}" aria-pressed="{"true" if k == "hallym" else "false"}">{v} <span class="tab-n" data-n>{_n[k]}</span></button>' for k, v in [('all', '전체')] + PRESS_TABS) + '</div>'
    body = crumb(('news.html', '소식'), (None, '뉴스레터')) + f'''
<section class="hero" style="padding-top:48px"><div class="wrap"><span class="eyebrow">뉴스레터</span><h1>KELI 소식을<br>이메일로 받아 보세요.</h1><p class="lead">새 서비스, 행사, 보도자료를 발행호마다 정리해 보냅니다. 언제든 해지할 수 있습니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<form class="form" data-demo="nl" novalidate>
<div class="grid g2" style="gap:16px">
<div class="field"><label for="n-email">이메일</label><input id="n-email" type="email" required placeholder="name@univ.ac.kr"><span class="msg">이메일 주소를 확인해 주세요.</span></div>
<div class="field"><label for="n-org">소속 (선택)</label><input id="n-org" type="text" placeholder="기관명"></div>
</div>
<label class="chk"><input type="checkbox" id="n-agree" required><span>뉴스레터 수신과 개인정보 수집·이용에 동의합니다. <a href="privacy.html">개인정보처리방침</a></span></label>
<div><button class="btn" type="submit">구독하기</button></div>
<div class="done"><span>구독 신청이 접수되었습니다. 확인 메일의 링크를 누르면 구독이 완료됩니다. (접수번호 <code></code>)</span></div>
</form>
</div></section>
<section class="sec alt" id="press"><div class="wrap narrow" style="max-width:900px">
<div class="row press-head" style="margin-bottom:16px;gap:16px;flex-wrap:wrap"><div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><h2 style="font-size:28px">보도자료</h2>{press_tabs}</div><span class="muted small" data-press-count>{len([x for x in PRESS_ALL if pr_key(x) == 'hallym'])}건</span></div>
<div class="list" data-press="list" data-pages="{PRESS_IDS}">{rows}</div>
<p class="note" style="margin-top:16px">{PRESS_NOTE}</p>
</div></section>
'''
    write('newsletter.html', '뉴스레터 · KELI', body)

def page_press(it):
    files = ''.join(f'<a class="li" href="{f["url"]}" target="_blank" rel="noopener"><span><span class="badge" style="margin-right:8px">파일</span><span class="t">{E(f["name"])}</span></span><span class="d">내려받기</span></a>' for f in it.get('files', []))
    others = ''.join(li_row(pr_href(o), o['title'], [('한림대학교', '')], E(o.get('category') or ''), E(o.get('date') or '')) for o in PRESS_ITEMS if o['id'] != it['id'])
    body = crumb(('news.html', '소식'), ('newsletter.html#press', '보도자료'), (None, it['title'])) + f'''
<section class="hero" style="padding-top:40px;padding-bottom:32px"><div class="wrap">
<span class="eyebrow">보도자료{(" · " + E(it["category"])) if it.get("category") else ""}</span>
<h1 data-fit="22" style="font-size:clamp(28px,3.4vw,44px)">{headline(it['title'])}</h1>{share_btn()}
<p class="lead">{E(it.get('date') or '')} · 한림대학교 커뮤니케이션팀 · {E(it['source_note']) if it.get('manual') else f'<a href="{it["url"]}" target="_blank" rel="noopener">원문 보기</a>'}</p>
</div></section>
<section class="sec" style="padding-top:8px"><div class="wrap narrow" style="max-width:900px">
{restyle(it.get('body_html'), 'press') or '<div class="art"><p class="art-lead">' + E(it.get('summary') or '') + '</p></div>'}
{('<div class="head" style="margin-top:40px"><h2>첨부파일.</h2></div><div class="list">' + files + '</div>') if files else ''}
<p class="note" style="margin-top:28px">출처: 한림대학교 홍보 보도자료. 본문과 사진의 저작권은 한림대학교에 있습니다.</p>
</div></section>
<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">다른 보도자료</h2><a class="more" href="newsletter.html#press">전체 보기</a></div><div class="list">{others}</div>
</div></section>
'''
    write(pr_href(it), f'{it["title"]} · KELI', body)

def page_demos():
    secs = ''
    for cat in DEMO_CATS:
        items = [d for d in DEMO_ITEMS if d.get('category') == cat]
        secs += f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="walk-grp grp-h" style="--ac:{area_color(_area_key(cat))}"><strong>{E(cat)}</strong><span>{len(items)}개 서비스</span></div>
<div class="grid g3 vids fgrid">{''.join(follow_card(d, 'demo') for d in items)}</div>
</div></section>'''
    _c = (DRIVE_DEMOS.get('common') or [])
    _big = (f'<button type="button" class="btn" data-vmodal="{E(_c[0]["embed"])}" data-vtitle="한림대학교 AI 교육 서비스 한눈에 보기">▶ 서비스 전체 소개 영상</button>' if _c else '')
    body = crumb(('services.html', 'HAI Ecosystems'), (None, '전체 데모 영상')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">HAI Ecosystems · 데모 영상</span><h1>서비스를 먼저<br>영상으로 봅니다.</h1><p class="lead">한림 AI 교육 포털에 등록된 서비스별 데모 영상을 한곳에 모았습니다. 썸네일을 누르면 이 자리에서 바로 재생됩니다.</p>
<div class="acts">{_big}<a class="btn{' ghost' if _big else ''}" href="experience.html">HAI 체험관</a><a class="btn ghost" href="services.html">서비스 목록</a><a class="btn ghost" href="{PORTAL_DEMOS}" target="_blank" rel="noopener">한림 AI 교육 포털</a><a class="more" href="join.html#inquiry">도입 문의</a></div>{MKT_NOTICE}</div></section>{secs}
<section class="sec" style="padding-top:0"><div class="wrap"><p class="note">{DEMO_NOTE} 영상 저작권은 한림대학교에 있습니다.</p></div></section>
'''
    body += f'<script>{TRIAL_JS}</script>'
    write('demos.html', '전체 데모 영상 · KELI', body)

# ------------------------------------------------------------------ 나에게 맞는 HAI 찾기(전공박람회 체험 이벤트의 온라인판 · 개인정보 받지 않음)
FINDER_Q = [
    {'who': 'eumi', 'q': '안녕하세요! 저는 이음이예요. 먼저, 어떤 분이신가요?', 'opts': [
        ('학생이에요', {'student': 3}), ('교수자예요', {'prof': 3}), ('연구자·대학원생이에요', {'research': 3, 'student': 1}), ('직원(행정)이에요', {'staff': 3})]},
    {'who': 'irumi', 'q': '저는 이루미! 요즘 가장 도움받고 싶은 일은 무엇인가요?', 'opts': [
        ('수업 내용을 더 잘 이해하고 싶어요', {'understand': 3}), ('문제 풀이·코딩을 연습하고 싶어요', {'practice': 3}), ('진로·나에게 맞는 길이 궁금해요', {'career': 3}),
        ('수업·강의를 더 잘 운영하고 싶어요', {'teach': 3}), ('연구·협업 상대를 찾고 싶어요', {'collab': 3}), ('일을 더 빨리 처리하고 싶어요', {'work': 3})]},
    {'who': 'eumi', 'q': '관심 있는 분야를 하나 골라 주세요.', 'opts': [
        ('수학·공학', {'math': 2}), ('프로그래밍·보안', {'code': 2}), ('의학·보건', {'med': 2}), ('과학수사·융합', {'forensic': 2}), ('인문·사회·교육', {'human': 2}), ('특별히 없어요', {'any': 1})]},
    {'who': 'irumi', 'q': '어떤 방식으로 배우거나 일할 때 가장 신나나요?', 'opts': [
        ('궁금한 걸 바로 묻고 답을 듣기', {'chat': 2}), ('직접 풀어 보고 피드백 받기', {'feedback': 2}), ('팀으로 함께 토론·프로젝트', {'team': 2}), ('데이터로 확인하고 분석하기', {'data': 2})]},
    {'who': 'eumi', 'q': '마지막! AI에게 가장 바라는 한 가지는?', 'opts': [
        ('정답보다 스스로 생각하게 돕는 힌트', {'hint': 2}), ('빠른 요약·정리', {'summary': 2}), ('나에게 맞춘 추천', {'recommend': 2}), ('기록이 쌓여 성장이 보이는 것', {'growth': 2})]},
]
# 서비스별 특징 태그(점수 계산용)
FINDER_TAGS = {
    'hai-tutor': 'student prof understand chat hint human any', 'hai-mathtutor': 'student understand practice math feedback hint',
    'hai-coder': 'student practice code feedback hint growth', 'hai-security': 'student practice code feedback',
    'hai-fist': 'student understand practice forensic team', 'hai-sync': 'student understand summary chat any',
    'hai-mate': 'prof student teach chat understand', 'hai-forum': 'prof student teach team human',
    'hai-pbl': 'prof student teach team collab', 'hai-check': 'prof teach practice feedback data growth',
    'hai-lens': 'prof teach data growth', 'hai-lrs': 'prof staff data growth teach',
    'hai-research': 'research prof collab recommend data', 'hai-way': 'student career recommend growth',
    'hai-bdpi': 'student career recommend', 'hai-gpt': 'student prof research staff chat summary work any',
    'hai-llm': 'prof research staff chat summary work', 'hai-epilearn': 'student prof med understand data',
    'hai-medlearn-x': 'student prof med understand practice', 'hai-docs': 'staff work summary',
    'lxp': 'student recommend growth understand',
}
FINDER_TYPES = {   # 2번 질문(필요한 일)에 따라 유형 이름
    'understand': ('탐구형 러너', '궁금한 건 끝까지 파고드는 당신! AI 튜터와 함께라면 수업이 훨씬 또렷해져요.'),
    'practice': ('도전형 챌린저', '직접 풀고 고치며 실력이 느는 당신! 힌트와 피드백을 주는 AI 코스웨어가 딱이에요.'),
    'career': ('미래 설계자', '나에게 맞는 길을 찾는 당신! 진단과 추천으로 다음 걸음을 함께 그려 봐요.'),
    'teach': ('수업 디자이너', '더 좋은 수업을 고민하는 당신! 수업 운영과 분석을 돕는 AI가 든든한 조교가 되어 줄 거예요.'),
    'collab': ('연구 탐험가', '함께할 사람과 아이디어를 찾는 당신! 연구 매칭과 협업 도구를 추천해요.'),
    'work': ('스마트 일잘러', '시간을 아끼고 싶은 당신! 문서와 업무를 빠르게 처리하는 AI를 추천해요.'),
}
def finder_data():
    svc = {}
    for x in SERVICES:
        if x['slug'] not in FINDER_TAGS: continue
        vs = videos_for(x['name'])
        svc[x['slug']] = {'name': x['name'], 'one': (x.get('head') if (x.get('one') or '').endswith('…') else x.get('one')) or x.get('head') or '', 'page': f'service-{x["slug"]}.html',
                          'video': (vs[0]['embed'] if vs else ''), 'demo': demo_url(x['slug']), 'tags': FINDER_TAGS[x['slug']].split(),
                          'try': x['slug'] if any(t['svc'] == x['slug'] for t in TRY_DEMOS) else '', 'soon': x.get('status') == 'soon'}
    return json.dumps({'q': [{'who': q['who'], 'q': q['q'], 'opts': [[a, w] for a, w in q['opts']]} for q in FINDER_Q],
                       'types': {k: list(v) for k, v in FINDER_TYPES.items()}, 'svc': svc}, ensure_ascii=False)
FINDER_JS = r"""(function(){
  var box=document.querySelector('.finder'); if(!box) return; var D=window.KELI_FINDER, st=box.querySelector('.fd-stage'), bar=box.querySelector('.fd-bar i'), step=0, ans=[];
  var AV={eumi:'media/mascot/eumi.png', irumi:'media/mascot/irumi.png'}, NM={eumi:'이음이', irumi:'이루미'};
  function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function start(){ step=0; ans=[]; show(); }
  function show(){ bar.style.width=(step/D.q.length*100)+'%'; var q=D.q[step];
    st.innerHTML='<div class="fd-q"><img src="'+AV[q.who]+'" alt="" class="fd-av"><div class="fd-bubble"><span class="fd-who">'+NM[q.who]+' · 질문 '+(step+1)+'/'+D.q.length+'</span><p>'+esc(q.q)+'</p></div></div><div class="fd-opts">'+q.opts.map(function(o,i){ return '<button type="button" class="fd-opt" data-i="'+i+'">'+esc(o[0])+'</button>'; }).join('')+'</div>'+(step?'<button type="button" class="fd-back">← 이전 질문</button>':'');
    var f=st.querySelector('.fd-opt'); if(f&&step) f.focus(); }
  function result(){ bar.style.width='100%'; var w={}; ans.forEach(function(a){ for(var k in a) w[k]=(w[k]||0)+a[k]; });
    var need=Object.keys(D.q[1].opts[ans.idx1][1])[0], ty=D.types[need]||['HAI 탐험가',''];
    var list=Object.keys(D.svc).map(function(k){ var s=D.svc[k], sc=0; s.tags.forEach(function(t){ sc+=(w[t]||0); }); if(s.soon) sc-=0.5; if(s.try) sc+=0.3; return {k:k,s:s,sc:sc}; }).sort(function(a,b){ return b.sc-a.sc; }).slice(0,3);
    st.innerHTML='<div class="fd-res"><div class="fd-q"><img src="'+AV.irumi+'" alt="" class="fd-av"><div class="fd-bubble"><span class="fd-who">이루미 · 결과</span><p>당신은 <b>'+esc(ty[0])+'</b> 유형이에요!</p><p class="small">'+esc(ty[1])+'</p></div></div>'
      +'<div class="fd-picks">'+list.map(function(x,i){ var s=x.s; return '<div class="fd-pick"><span class="fd-rank">'+'추천 '+(i+1)+'</span><strong><a href="'+s.page+'">'+esc(s.name)+'</a></strong>'+(s.soon?' <span class="badge soon">준비 중</span>':'')+'<span class="small muted">'+esc(s.one)+'</span><div class="vbtns">'
        +(s.try?'<button type="button" class="btn sm" data-try="'+s.try+'">바로 체험하기</button>':'')
        +(s.video?'<button type="button" class="btn '+(s.try?'ghost ':'')+'sm" data-vmodal="'+esc(s.video)+'" data-vtitle="'+esc(s.name)+' · 영상'+'"'+'>'+'▶ 영상 보기'+'</button>':'')
        +(s.demo?'<a class="btn sm btn-demo" href="'+s.demo+'">데모 신청</a>':'')
        +'<a class="btn ghost sm" href="'+s.page+'">서비스 소개</a></div></div>'; }).join('')+'</div>'
      +'<div class="fd-end"><button type="button" class="btn ghost sm fd-again">다시 하기</button><a class="more" href="services.html">전체 서비스 보기</a></div></div>';
    try{ if(window.KELI_API&&navigator.sendBeacon) navigator.sendBeacon(window.KELI_API+'/api/hit', new Blob([JSON.stringify({t:'click',p:location.pathname,x:'finder:'+need+':'+list.map(function(x){return x.k;}).join(',')})],{type:'text/plain'})); }catch(e){} }
  st.addEventListener('click', function(e){ var o=e.target.closest('.fd-opt');
    if(o){ var i=+o.getAttribute('data-i'); ans[step]=D.q[step].opts[i][1]; if(step===1) ans.idx1=i; step++; if(step<D.q.length) show(); else result(); return; }
    if(e.target.closest('.fd-back')){ step=Math.max(0,step-1); ans.length=step; show(); return; }
    if(e.target.closest('.fd-again')){ start(); } });
  box.querySelector('.fd-start').addEventListener('click', function(){ box.classList.add('on'); start(); });
})();"""
def finder_html():
    return f"""<div class="finder"><div class="fd-intro"><div class="fd-duo"><img src="media/mascot/eumi.png" alt="이음이"><img src="media/mascot/irumi.png" alt="이루미"></div>
<div><span class="eyebrow" style="display:block;text-align:left;margin:0 0 4px">Hi, AI</span><h3>나에게 맞는 HAI 찾기</h3><p class="small muted">이음이·이루미의 질문 5개에 답하면, 나에게 맞는 HAI 유형과 추천 서비스 3개를 1분 만에 알려 드려요. 이름·학번 같은 개인정보는 묻지 않아요.</p>
<button type="button" class="btn fd-start">시작하기</button></div></div>
<div class="fd-bar" aria-hidden="true"><i></i></div><div class="fd-stage" aria-live="polite"></div></div>
<script>window.KELI_FINDER={finder_data()};</script><script>{FINDER_JS}</script>"""

# ------------------------------------------------------------------ 바로 체험 = 단계별 따라 해 보기(매뉴얼 화면 + 이음이·이루미 안내)
WALKS = {k: v for k, v in (_load_json(os.path.join(CONTENT, 'walkthroughs.json'), {}).get('items') or {}).items() if v.get('steps')}
from mocks import MOCKS, MK_CSS   # 실제로 눌리고 입력되는 체험용 화면(목업)이 있는 서비스는 그 화면으로 바꾼다
for _k, _steps in MOCKS.items():
    if _k in WALKS: WALKS[_k] = dict(WALKS[_k], steps=_steps)
def walk_data(only=None):
    out = {}
    for x in SERVICES:
        w = WALKS.get(x['slug'])
        if not w or (only and x['slug'] not in only): continue
        vs = videos_for(x['name']); tr = TRIALS.get(x['slug'])
        out[x['slug']] = {'name': x['name'], 'steps': w['steps'], 'manual': w.get('manual') or x.get('manual') or '', 'page': f'service-{x["slug"]}.html',
                          'video': (vs[0]['embed'] if vs else ''), 'demo': demo_url(x['slug']), 'trial': (tr['url'] if tr else ''),
                          'ai': x['slug'] if any(t['svc'] == x['slug'] for t in TRY_DEMOS) else ''}
    return out
# 체험관 「바로 체험」 카드 (2026-12-26 유은님: 눈에 잘 띄고 서비스별로 또렷이 구분되게)
# - 화면 캡처 대신 서비스마다 다른 색 표지 + 서비스 이름 + 짧은 한글 설명(HAI Ecosystems 서비스 브로슈어 2026 목차 표기)
# - 전체 보기에서는 분야 제목 줄로 묶어 보여 준다(분야 탭을 누르면 그 분야 제목과 카드만)
WALK_PAL = ['#0B5CFF', '#7C3AED', '#0E9F6E', '#D97706', '#0891B2', '#E11D48', '#4F46E5', '#0F766E', '#C2410C', '#9333EA', '#2563EB', '#059669']
WALK_TAG = {'HAI-MathTutor': 'AI 수학 튜터', 'HAI-Tutor': '강의자료 기반 AI 조교', 'HAI-Mate': '예습·복습 문제 생성', 'HAI-Sync': 'AI 요약 노트·퀴즈',
            'HAI-Forum': '참여형 화상수업', 'HAI-Check': 'AI 적응형 진단평가', 'HAI-Coder': 'AI 코딩 코스웨어', 'HAI-Security': '보안 실습 코스웨어',
            'HAI-Fist': '과학수사 AI 코스웨어', 'LXP': '학습 경험 플랫폼', 'HAI-BDPI': '한국형 다차원 성격검사', 'HAI-Lens': 'AI 강의 분석·코칭',
            'HAI-PBL': '프로젝트 수업(PBL)', 'HAI-EpiLearn': '사회의학 AI 코스웨어', 'HAI-MedLearnX': '의학교육 콘텐츠 생성', 'HAI-Research': 'AI 연구자 매칭',
            'HAI-Way': 'AI 진로 설계', 'HAI-Docs': 'AI 행정 지원', 'HAI-GPT': '멀티 LLM 생성형 AI', 'HAI-LRS': '학습데이터 분석', 'SmartLEAD': '통합 학습 플랫폼',
            'HAI-Korean': '한국어 교육 코스웨어', 'HAI-Tag': 'KELI 서비스 이용 분석'}
def walk_tag(name):
    return WALK_TAG.get(name) or WALK_TAG.get(re.sub(r'\(.*?\)', '', name).strip()) or ''
def walk_card(x, i=0):
    w = WALKS[x['slug']]; ai = any(t['svc'] == x['slug'] for t in TRY_DEMOS)
    soon = '<span class="walk-soon">준비 중</span>' if x.get('status') == 'soon' else ''
    tag = walk_tag(x['name'])
    return (f'<div class="walk-card" data-key="{E(x["area"])}" style="--ac:{area_color(x["area"])}">'
            f'<button type="button" class="walk-cover" data-walk="{x["slug"]}" aria-label="{E(x["name"])} 직접 해 보기">'
            f'<span class="walk-n">미션 {len(w["steps"])}개</span>{soon}<strong class="walk-name">{E(x["name"])}</strong>'
            + (f'<span class="walk-tag">{E(tag)}</span>' if tag else '') + '</button>'
            f'<div class="walk-body"><span class="walk-lead">{E(w.get("lead") or x.get("head") or x.get("one") or "")}</span>'
            f'<div class="vbtns"><button type="button" class="btn sm" data-walk="{x["slug"]}">직접 해 보기</button>'
            + (f'<button type="button" class="btn ghost sm" data-try="{x["slug"]}">AI 미니 체험</button>' if ai else '')
            + f'<a class="more" href="service-{x["slug"]}.html">서비스 소개</a></div></div></div>')
def walk_grid_html():
    out, i = '', 0
    for a in AREAS:
        xs = [x for x in SERVICES if x['area'] == a[0] and x['slug'] in WALKS]
        if not xs: continue
        out += f'<div class="walk-grp" data-grp data-key="{E(a[0])}"><strong>{E(a[1])}</strong><span>{len(xs)}개 서비스</span></div>'
        for x in xs:
            out += walk_card(x, i); i += 1
    rest = [x for x in SERVICES if x['slug'] in WALKS and x['area'] not in {a[0] for a in AREAS}]
    for x in rest:
        out += walk_card(x, i); i += 1
    return out
def walk_modal_html(only=None):
    return f"""<div class="walk-modal" hidden role="dialog" aria-modal="true" aria-labelledby="walk-title"><div class="try-bg" data-wclose></div><div class="walk-panel">
<div class="try-head"><div><span class="walk-sub">바로 체험 · 직접 해 보기</span><h2 id="walk-title">직접 해 보기</h2></div><button type="button" class="vmodal-x" data-wclose aria-label="닫기">&times;</button></div>
<div class="walk-main"><div class="walk-shotwrap"><div class="walk-shot"><img alt="" draggable="false"><div class="walk-ui"></div><button type="button" class="walk-hot" hidden></button><span class="walk-miss" hidden aria-hidden="true">✕</span><span class="walk-type" hidden></span></div>
<div class="walk-tools"><button type="button" class="walk-zoomb" aria-pressed="false">🔍 확대</button><a class="walk-big" href="#" target="_blank" rel="noopener">원본 ↗</a></div></div>
<div class="walk-side"><div class="walk-dots"></div><div class="fd-q"><img src="media/mascot/eumi.png" alt="" class="fd-av walk-av"><div class="fd-bubble" aria-live="polite"><span class="fd-who walk-step"></span><p class="walk-h"></p><p class="small walk-t"></p><div class="walk-opts" hidden></div><button type="button" class="walk-hint" hidden>💡 힌트 보기</button></div></div>
<div class="walk-end" hidden></div>
<div class="walk-nav"><button type="button" class="btn ghost sm walk-prev">← 이전</button><button type="button" class="btn sm walk-next">다음 →</button></div>
<p class="try-foot" style="padding:0;margin-top:10px">화면 출처: 각 서비스의 사용 매뉴얼(매뉴얼 화면과 순서를 그대로 따라 만든 체험용이며 입력한 내용은 저장되거나 전송되지 않아요) <a class="walk-orig" href="#" target="_blank" rel="noopener" hidden>매뉴얼 원본 보기 ↗</a></p></div></div>
</div></div>
<script>window.KELI_WALK={json.dumps(walk_data(only), ensure_ascii=False).replace('</', '<\\/')};</script><script>{WALK_JS}</script>"""
WALK_JS = r"""(function(){
  var m=document.querySelector('.walk-modal'); if(!m) return; var D=window.KELI_WALK||{}, cur=null, i=0, last=null, S=[], busy=false, tmr=null, tmr2=null, keepUi=false;
  var q=function(s){ return m.querySelector(s); };
  var main=q('.walk-main'), shot=q('.walk-shot'), img=q('.walk-shot img'), ui=q('.walk-ui'), hot=q('.walk-hot'), miss=q('.walk-miss'), typ=q('.walk-type'), big=q('.walk-big'), zb=q('.walk-zoomb'), orig=q('.walk-orig'), dots=q('.walk-dots'), h=q('.walk-h'), t=q('.walk-t'), sn=q('.walk-step'), av=q('.walk-av'), opts=q('.walk-opts'), hint=q('.walk-hint'), end=q('.walk-end'), prev=q('.walk-prev'), next=q('.walk-next'), tt=q('#walk-title'), bub=q('.walk-side .fd-bubble');
  // 「…」로 묶은 이름(단추·알림 이름)은 줄 중간에서 끊지 않는다(2026-12-27 유은님 줄바꿈 기준)
  (function(){ var busy2=false; function kq(){ if(busy2||h.querySelector('span')) return; var tx=h.textContent; if(tx.indexOf('왼쪽 메뉴')>=0&&ui.querySelector('.mk-side')&&getComputedStyle(ui.querySelector('.mk-side')).flexDirection==='row'){ tx=tx.replace('왼쪽 메뉴','위쪽 메뉴'); if(tx.indexOf('「')<0){ busy2=true; h.textContent=tx; busy2=false; return; } } if(tx.indexOf('「')<0) return; busy2=true; h.innerHTML=tx.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c];}).replace(/「[^」]{1,30}」[을를이가은는의에과와도로]?/g,function(m){return '<span style="white-space:nowrap">'+m+'</span>';}); busy2=false; }
    if(window.MutationObserver) new MutationObserver(kq).observe(h,{childList:true,characterData:true,subtree:true}); })();
  function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function kind(s){ return s.ui?'ui':(s.hot?'tap':(s.q?'quiz':'view')); }
  function each(sel,fn){ if(!sel) return; Array.prototype.forEach.call(ui.querySelectorAll(sel),fn); }
  function place(){ var s=cur&&D[cur].steps[i]; if(!s||!s.hot||s.ui||!img.offsetWidth){ hot.hidden=true; return; }
    var W=img.offsetWidth, H=img.offsetHeight, x=img.offsetLeft+s.hot[0]*W, y=img.offsetTop+s.hot[1]*H, w=(s.hot[2]-s.hot[0])*W, hh=(s.hot[3]-s.hot[1])*H, mn=40;
    typ.style.left=x+'px'; typ.style.top=Math.max(img.offsetTop, y+hh/2-18)+'px'; typ.style.maxWidth=Math.max(140, img.offsetLeft+W-x-4)+'px'; typ.style.minWidth=Math.min(Math.max(w,140), Math.max(140, img.offsetLeft+W-x-4))+'px';
    if(w<mn){ x-=(mn-w)/2; w=mn; } if(hh<mn){ y-=(mn-hh)/2; hh=mn; }
    hot.style.left=x+'px'; hot.style.top=y+'px'; hot.style.width=w+'px'; hot.style.height=hh+'px'; hot.hidden=false; }
  function who(){ return (i%2?'이루미':'이음이'); }
  function goalEl(){ var g=ui.querySelector('[data-goal]'); if(!g) return null; return g.tagName==='FORM'?g:(g.matches('input')?(g.closest('label')||g):g); }
  function showHint(){ var z=S[i], s=D[cur].steps[i]; z.hint=true; hint.hidden=true;
    if(s.ui){ var g=goalEl(); if(g){ g.classList.add('mk-hint'); if(g.scrollIntoView) g.scrollIntoView({block:'center',inline:'nearest'}); } t.textContent='힌트: 반짝이는 곳을 써 보세요.'; }
    else { shot.classList.add('hinted'); t.textContent='힌트: 반짝이는 곳을 눌러 보세요.'; if(hot.scrollIntoView) hot.scrollIntoView({block:'nearest',inline:'nearest'}); } }
  function render(){ clearInterval(tmr); clearTimeout(tmr2); busy=false; var w=D[cur], n=w.steps.length, done=(i>=n);
    dots.innerHTML=w.steps.map(function(s,k){ var z=S[k]||{}; return '<button type="button" class="'+(z.ok?'ok ':'')+(z.star?'star ':'')+(k===i?'on':'')+'" data-k="'+k+'" aria-label="'+(k+1)+'단계'+(z.ok?' 성공':'')+'"></button>'; }).join('')+'<span class="'+(done?'on':'')+'">🎉</span>';
    miss.hidden=true; typ.hidden=true; opts.hidden=true; opts.innerHTML=''; hint.hidden=true; shot.classList.toggle('fin',done); q('.walk-tools').hidden=done||!!(D[cur].steps[i]&&D[cur].steps[i].ui); orig.hidden=true;
    if(done){ hot.hidden=true; shot.classList.remove('play','solved','hinted','ui'); main.classList.remove('uimode'); ui.innerHTML=''; var ms=0, ok=0, stars=0; w.steps.forEach(function(s,k){ if(kind(s)!=='view'){ ms++; if(S[k]&&S[k].ok){ ok++; if(S[k].star) stars++; } } });
      av.src='media/mascot/irumi.png'; sn.textContent='이루미 · 완료!'; h.textContent=w.name+' 체험을 마쳤어요!'; var EN=document.documentElement.lang==='en'; t.textContent=(ms?((EN?(ok+' of '+ms+' missions done'+(stars?' · '+stars+' without hints '+new Array(stars+1).join('★'):'')):('미션 '+ms+'개 중 '+ok+'개 성공'+(stars?' · 힌트 없이 '+stars+'개 '+new Array(stars+1).join('★'):'')))+'\n'):'')+'이제 직접 써 볼 차례예요.'; next.hidden=true;
      end.innerHTML=(w.trial?'<a class="btn sm" href="'+esc(w.trial)+'" target="_blank" rel="noopener">실제 서비스 체험 ↗</a>':'')+(w.ai?'<button type="button" class="btn sm" data-try="'+w.ai+'">AI 미니 체험</button>':'')+(w.video?'<button type="button" class="btn ghost sm" data-vmodal="'+esc(w.video)+'" data-vtitle="'+esc(w.name)+' · 영상'+'"'+'>'+'▶ 영상 보기'+'</button>':'')+(w.demo?'<a class="btn sm btn-demo" href="'+w.demo+'">데모 신청</a>':'')+(w.manual?'<a class="btn ghost sm" href="'+esc(w.manual)+'" target="_blank" rel="noopener">매뉴얼(PDF)</a>':'')+'<a class="btn ghost sm" href="'+w.page+'">서비스 소개</a><button type="button" class="btn ghost sm walk-again">처음부터</button>';
      var L=EN?{h:'What you tried',ok:'Done',sk:'Skipped',re:'Revisit',nx:'Next step',nt:'Watch the video or read the manual, then request a demo.',m:'missions',st:'without hints'}:{h:'오늘 해 본 것',ok:'성공',sk:'건너뜀',re:'다시 보기',nx:'다음 단계',nt:'영상과 매뉴얼로 더 살펴본 뒤 데모를 신청해 보세요.',m:'미션',st:'힌트 없이'};
      ui.innerHTML='<div class="walk-recap"><div class="wr-head"><div><small>'+esc(w.name)+'</small><b>'+L.h+'</b></div><div class="wr-score"><span><b>'+ok+'</b>/'+ms+' '+L.m+'</span>'+(stars?'<span>'+(EN?'★ '+stars+' '+L.st:L.st+' ★'+stars)+'</span>':'')+'</div></div><ol class="wr-list">'+w.steps.map(function(s,k){ var z=S[k]||{}, v=(kind(s)==='view'); return '<li class="'+(z.ok||v?'ok':'')+'"><span class="wr-n">'+(z.ok||v?'✓':(k+1))+'</span><span class="wr-t">'+esc(s.title)+(z.star?' <i>★</i>':'')+(!z.ok&&!v?' <em>'+L.sk+'</em>':'')+'</span><button type="button" class="wr-go walk-goto" data-k="'+k+'">'+L.re+'</button></li>'; }).join('')+'</ol><div class="wr-next"><b>'+L.nx+'</b><span>'+L.nt+'</span></div></div>';
      shot.classList.add('ui'); main.classList.add('uimode');
      end.hidden=false; prev.disabled=false; return; }
    var s=w.steps[i], z=S[i]||(S[i]={}), k=kind(s), open=(k==='view'||z.ok), isUi=(k==='ui');
    shot.classList.toggle('ui',isUi); main.classList.toggle('uimode',isUi); if(s.img) big.href=s.img; if(isUi&&s.img){ orig.href=s.img; orig.hidden=false; }
    if(isUi){ if(!keepUi){ ui.innerHTML=s.ui; shot.scrollTop=0; shot.classList.remove('zoom'); each('input[data-ro]',function(x){ x.value=''; var un=function(){ x.removeAttribute('readonly'); }; x.addEventListener('pointerdown',un); x.addEventListener('focus',un); }); setTimeout(function(){ each('input[data-ro]',function(x){ if(x.hasAttribute('readonly')) x.value=''; }); },300); } }
    else { ui.innerHTML=''; if(img.getAttribute('src')!==s.img){ img.src=s.img; img.onload=function(){ setTimeout(showGoal,60); }; } img.alt=s.title; }
    shot.classList.toggle('play',!open&&k==='tap'); shot.classList.toggle('solved',!!z.ok&&k==='tap'); shot.classList.toggle('hinted',!!z.hint&&!z.ok&&k==='tap');
    av.src=(i%2?'media/mascot/irumi.png':'media/mascot/eumi.png');
    if(open){ sn.textContent=who()+' · '+(i+1)+'/'+n+'단계'+(z.ok?' · 성공! '+(z.star?'★':''):''); h.textContent=s.title; t.textContent=(s.text||'')+(isUi&&z.ok?'\n화면은 계속 눌러 볼 수 있어요.':''); next.textContent=(i===n-1?'완료 →':'다음 →'); next.className='btn sm walk-next'; each('.mk-hint',function(x){ x.classList.remove('mk-hint'); }); }
    else { sn.textContent=who()+' · 미션 '+(i+1)+'/'+n; h.textContent=(k==='quiz'?s.q.ask:(s['do']||'화면에서 눌러 보세요.')); t.textContent=(k==='quiz'?'알맞은 것을 골라 보세요.':(z.hint?(isUi?'힌트: 반짝이는 곳을 써 보세요.':'힌트: 반짝이는 곳을 눌러 보세요.'):(isUi?'실제로 눌리고 입력되는 화면이에요. 직접 해 보세요.':'화면에서 직접 찾아 눌러 보세요.'))); next.textContent='건너뛰기'; next.className='btn ghost sm walk-next';
      if(k==='tap'){ hint.hidden=!!z.hint; hot.setAttribute('aria-label', s['do']||'여기를 누르세요'); }
      else if(k==='ui'){ hint.hidden=!!z.hint; if(z.hint){ var g=goalEl(); if(g) g.classList.add('mk-hint'); } }
      else { opts.hidden=false; opts.innerHTML=s.q.opts.map(function(o,j){ return '<button type="button" class="btn ghost sm" data-o="'+j+'">'+esc(o)+'</button>'; }).join(''); } }
    end.hidden=true; next.hidden=false; prev.disabled=(i===0); place(); if(!keepUi&&!open) setTimeout(showGoal,120); }
  // 미션이 시작되면 눌러야 할 곳이 체험 화면 안에 보이도록 그 자리까지 내려 준다(휴대폰에서 잘리지 않게, 2026-12-27 유은님)
  function showGoal(){ var st=D[cur].steps[i]; if(!st) return; var el=st.ui?goalEl():(hot.hidden?null:hot); if(!el) return; var sc=el.parentElement; while(sc&&sc!==shot){ var oy=getComputedStyle(sc).overflowY; if((oy==='auto'||oy==='scroll')&&sc.scrollHeight>sc.clientHeight+1) break; sc=sc.parentElement; } var hs=el.closest('.mk-side'); if(hs&&hs.scrollWidth>hs.clientWidth) hs.scrollLeft=Math.max(0,el.offsetLeft-(hs.clientWidth-el.offsetWidth)/2); if(!sc) sc=shot; var sr=sc.getBoundingClientRect(), gr=el.getBoundingClientRect(), d=gr.bottom-(sr.bottom-14); if(d>0) sc.scrollTop+=Math.max(0,Math.min(d, gr.top-sr.top-14));
    var hx=el.parentElement; while(hx&&hx!==shot){ var ox=getComputedStyle(hx).overflowX; if((ox==='auto'||ox==='scroll')&&hx.scrollWidth>hx.clientWidth+1&&!hx.classList.contains('mk-side')) break; hx=hx.parentElement; } if(hx&&hx!==shot){ var hr=hx.getBoundingClientRect(), g2=el.getBoundingClientRect(), dx=g2.right-(hr.right-10); if(dx>0) hx.scrollLeft+=Math.max(0,Math.min(dx, g2.left-hr.left-10)); } }
  function fin(keep){ var z=S[i]; z.ok=true; z.star=!z.hint&&!z.miss; keepUi=!!keep; render(); keepUi=false; if(!ui.contains(document.activeElement)) next.focus(); }
  function solve(){ var s=D[cur].steps[i], z=S[i]; if(z.ok||busy) return;
    if(s.type){ busy=true; var k=0; typ.textContent=''; typ.hidden=false; shot.classList.remove('hinted'); tmr=setInterval(function(){ k++; typ.textContent=s.type.slice(0,k); if(k>=s.type.length){ clearInterval(tmr); setTimeout(function(){ fin(); }, 700); } }, 45); }
    else fin(); }
  function missed(e){ var z=S[i]; z.miss=(z.miss||0)+1; var r=shot.getBoundingClientRect(); miss.style.left=(e.clientX-r.left+shot.scrollLeft)+'px'; miss.style.top=(e.clientY-r.top+shot.scrollTop)+'px'; miss.hidden=true; void miss.offsetWidth; miss.hidden=false;
    bub.classList.remove('shake'); void bub.offsetWidth; bub.classList.add('shake');
    if(z.miss>=2&&!z.hint){ z.hint=true; shot.classList.add('hinted'); hint.hidden=true; t.textContent='힌트: 반짝이는 곳을 눌러 보세요.'; } else if(!z.hint) t.textContent='앗, 거기가 아니에요. 다시 찾아볼까요?'; }
  // ---- 체험용 화면(목업): 요소에 적힌 대로 실제로 반응한다
  function reveal(sel){ var lastEl=null; each(sel,function(x){ x.hidden=false; lastEl=x; }); if(lastEl&&lastEl.scrollIntoView) lastEl.scrollIntoView({block:'nearest'}); }
  function act(el,val){ var a, z=S[i], goal=el.hasAttribute('data-goal');
    if((a=el.getAttribute('data-req'))){ var rq=ui.querySelector(a); each('[data-need]',function(x){ x.hidden=true; }); if(rq&&!String(rq.value||'').trim()){ reveal('[data-need]'); rq.focus(); return; } }   // 먼저 써야 하는 칸: data-req="칸"
    if((a=el.getAttribute('data-allon'))){ var miss2=false; each('[data-need]',function(x){ x.hidden=true; }); each(a,function(g){ if(!g.querySelector('.on')) miss2=true; }); if(miss2){ reveal('[data-need]'); return; } }   // 묶음마다 하나씩 골라야 함: data-allon="묶음들"
    if((a=el.getAttribute('data-check'))){ var cp=a.split('|'), grp=ui.querySelector(cp[0]), pick=-1; if(grp) Array.prototype.forEach.call(grp.children,function(c,k){ if(c.classList.contains('on')) pick=k; });   // 고른 답 확인: data-check="묶음|정답 번호(0부터, any=아무거나)"
      each('[data-need],[data-right],[data-wrong]',function(x){ x.hidden=true; }); if(pick<0){ reveal('[data-need]'); return; } reveal((cp[1]==='any'||pick===+cp[1])?'[data-right]':'[data-wrong]'); }
    if(el.hasAttribute('data-on')) Array.prototype.forEach.call(el.parentNode.children,function(c){ c.classList.toggle('on',c===el); });
    if((a=el.getAttribute('data-filter'))){ var n=0; each('[data-cat]',function(x){ var ok=(a==='all'||x.getAttribute('data-cat')===a); x.hidden=!ok; if(ok) n++; }); each('[data-empty]',function(x){ x.hidden=n>0; }); each('[data-search]',function(x){ x.value=''; }); }
    if((a=el.getAttribute('data-set'))){ var p=a.split('|'); each(p[0],function(x){ x.textContent=p[1]; }); }
    each(el.getAttribute('data-clear'),function(c){ if(c.getContext){ c.getContext('2d').clearRect(0,0,c.width,c.height); c._len=0; } });
    if((a=el.getAttribute('data-step'))){ each('[data-stepper]>*',function(x,k){ x.classList.toggle('on',k<=+a); }); }
    each(el.getAttribute('data-hide'),function(x){ x.hidden=true; });
    if(val!=null) each(el.getAttribute('data-echo'),function(x){ x.textContent=val; });
    reveal(el.getAttribute('data-show-now'));
    function done(){ reveal(el.getAttribute('data-show')); if(goal&&z&&!z.ok) fin(true); }
    var w=el.getAttribute('data-wait'); if(w){ busy=true; reveal(w); tmr2=setTimeout(function(){ each(w,function(x){ x.hidden=true; }); busy=false; done(); },1100); } else done(); }
  ui.addEventListener('submit',function(e){ var f=e.target.closest('form[data-form]'); if(!f) return; e.preventDefault(); if(busy) return; var inp=f.querySelector('[data-in]'), v=(inp.value||'').trim(), sample=f.getAttribute('data-sample')||'';
    function go(v){ inp.value=''; if(f._used){ var more=f.getAttribute('data-more'), box=ui.querySelector(f.getAttribute('data-log')||'x-none'); if(box&&more){ box.insertAdjacentHTML('beforeend','<div class="mk-msg me"><div class="mk-bub"></div></div><div class="mk-msg ai"><span class="mk-av">AI</span><div class="mk-bub mk-demo"></div></div>'); var bs=box.querySelectorAll('.mk-bub'); bs[bs.length-2].textContent=v; bs[bs.length-1].textContent=more; box.lastChild.scrollIntoView({block:'nearest'}); } return; }
      f._used=true; each(f.getAttribute('data-note'),function(x){ x.hidden=(v===sample); }); act(f,v); }
    if(!v&&sample){ busy=true; var k=0; tmr=setInterval(function(){ k++; inp.value=sample.slice(0,k); if(k>=sample.length){ clearInterval(tmr); busy=false; setTimeout(function(){ go(sample); },350); } },28); } else if(v) go(v); });
  ui.addEventListener('input',function(e){ var si=e.target.closest('[data-search]'); if(!si) return; var v=si.value.trim().toLowerCase(), n=0; each('[data-cat]',function(x){ var ok=!v||x.textContent.toLowerCase().indexOf(v)>=0; x.hidden=!ok; if(ok) n++; }); each('[data-empty]',function(x){ x.hidden=n>0; }); each('[data-filter]',function(x){ x.classList.toggle('on',x.getAttribute('data-filter')==='all'); });
    if(si.hasAttribute('data-goal')&&S[i]&&!S[i].ok){ clearTimeout(tmr2); if(v) tmr2=setTimeout(function(){ fin(true); },900); } });
  function uiClick(e){ if(busy) return; var gg=e.target.closest('[data-go]'); if(gg){ i=+gg.getAttribute('data-go'); render(); return; } var tg=e.target.closest('[data-tg]'); if(tg){ var ton=tg.classList.toggle('on'), sm=tg.querySelector('small'); if(sm) sm.textContent=ton?'ON':'OFF'; return; }
    var fl=e.target.closest('[data-fill]'); if(fl){ var f=ui.querySelector('form[data-form]'), inp=f&&f.querySelector('[data-in]'); if(inp){ inp.value=fl.getAttribute('data-fill'); inp.focus(); } return; }
    var el=e.target.closest('[data-on],[data-filter],[data-set],[data-show],[data-hide],[data-step],[data-check],[data-req],[data-allon],[data-clear],[data-goal]'); if(el&&ui.contains(el)&&el.tagName!=='FORM'&&!el.matches('input,textarea,select,label,canvas')){ act(el,null); if(S[i]&&!S[i].ok) setTimeout(showGoal,80); } }
  // 손글씨 칸: canvas[data-draw] 에 손가락·마우스로 그린다(목표면 조금 그렸을 때 성공)
  var pen=null;
  ui.addEventListener('pointerdown',function(e){ var c=e.target.closest('canvas[data-draw]'); if(!c) return; e.preventDefault(); var r=c.getBoundingClientRect(), d=window.devicePixelRatio||1; if(!c._ok){ c.width=r.width*d; c.height=r.height*d; c._ok=true; c._len=0; }
    var g=c.getContext('2d'); g.setTransform(d,0,0,d,0,0); g.lineWidth=3; g.lineCap='round'; g.lineJoin='round'; g.strokeStyle='#111827'; pen={c:c,g:g,x:e.clientX-r.left,y:e.clientY-r.top}; try{ c.setPointerCapture(e.pointerId); }catch(_){} });
  ui.addEventListener('pointermove',function(e){ if(!pen) return; var r=pen.c.getBoundingClientRect(), x=e.clientX-r.left, y=e.clientY-r.top; pen.g.beginPath(); pen.g.moveTo(pen.x,pen.y); pen.g.lineTo(x,y); pen.g.stroke(); pen.c._len+=Math.abs(x-pen.x)+Math.abs(y-pen.y); pen.x=x; pen.y=y; });
  function penUp(){ if(!pen) return; var c=pen.c; pen=null; each('[data-drawhint]',function(x){ x.hidden=true; }); if(c.hasAttribute('data-goal')&&c._len>40&&S[i]&&!S[i].ok) fin(true); }
  ui.addEventListener('pointerup',penUp); ui.addEventListener('pointercancel',penUp);
  function open(k, from){ if(!D[k]) return; cur=k; i=0; S=[]; last=from; tt.textContent=D[k].name; m.hidden=false; document.body.style.overflow='hidden'; shot.classList.remove('zoom'); zb.setAttribute('aria-pressed','false'); zb.textContent='🔍 확대'; render(); q('.vmodal-x').focus();
    try{ if(window.KELI_API&&navigator.sendBeacon) navigator.sendBeacon(window.KELI_API+'/api/hit', new Blob([JSON.stringify({t:'click',p:location.pathname,x:'walk:'+k})],{type:'text/plain'})); }catch(e){} }
  function close(){ clearInterval(tmr); clearTimeout(tmr2); ui.innerHTML=''; m.hidden=true; document.body.style.overflow=''; if(last) last.focus(); }
  img.addEventListener('load', place); window.addEventListener('resize', function(){ if(!m.hidden) place(); });
  document.addEventListener('click', function(e){ var b=e.target.closest('[data-walk]'); if(b){ e.preventDefault(); open(b.getAttribute('data-walk'), b); return; }
    if(m.hidden) return; if(e.target.closest('[data-wclose]')){ close(); return; }
    var gt=e.target.closest('.walk-goto'); if(gt&&!busy){ i=+gt.getAttribute('data-k'); render(); return; }
    if(ui.contains(e.target)){ uiClick(e); return; }
    if(e.target.closest('.walk-hot')){ solve(); return; }
    if(e.target===img&&shot.classList.contains('play')&&!busy){ missed(e); return; }
    if(e.target.closest('.walk-hint')){ showHint(); return; }
    var o=e.target.closest('.walk-opts [data-o]'); if(o){ var s=D[cur].steps[i], z2=S[i]; if(+o.getAttribute('data-o')===s.q.ans){ z2.ok=true; z2.star=!z2.miss; render(); next.focus(); } else { z2.miss=(z2.miss||0)+1; o.disabled=true; o.classList.add('no'); t.textContent='아쉬워요, 다시 골라 볼까요?'; bub.classList.remove('shake'); void bub.offsetWidth; bub.classList.add('shake'); } return; }
    if(e.target.closest('.walk-zoomb')){ var on=!shot.classList.contains('zoom'); shot.classList.toggle('zoom',on); zb.setAttribute('aria-pressed',String(on)); zb.textContent=on?'🔍 축소':'🔍 확대'; place(); if(on&&!hot.hidden&&S[i]&&(S[i].hint||S[i].ok)&&hot.scrollIntoView) hot.scrollIntoView({block:'center',inline:'center'}); return; }
    if(e.target.closest('.walk-next')){ if(busy) return; i++; render(); return; } if(e.target.closest('.walk-prev')){ if(i>0&&!busy){ i--; render(); } return; }
    if(e.target.closest('.walk-again')){ i=0; S=[]; render(); return; } var d=e.target.closest('.walk-dots button'); if(d&&!busy){ i=+d.getAttribute('data-k'); render(); return; }
    if(e.target.closest('[data-try],[data-vmodal]')){ close(); } });
  document.addEventListener('keydown', function(e){ if(m.hidden) return; if(e.key==='Escape'){ close(); return; } if(busy||/^(INPUT|TEXTAREA|SELECT)$/.test((e.target&&e.target.tagName)||'')) return; if(e.key==='ArrowRight'&&i<D[cur].steps.length){ i++; render(); } else if(e.key==='ArrowLeft'&&i>0){ i--; render(); } });
})();"""

def try_modal_html():
    return f'''<div class="try-modal" hidden role="dialog" aria-modal="true" aria-labelledby="try-title"><div class="try-bg" data-tclose></div><div class="try-panel">
<div class="try-head"><div><span class="try-sub">미니 체험판 · 실제 서비스와 다릅니다</span><h2 id="try-title">체험</h2></div><button type="button" class="vmodal-x" data-tclose aria-label="닫기">&times;</button></div>
<div class="try-log" aria-live="polite"></div>
<div class="try-samples"></div>
<form class="try-form"><textarea rows="2" maxlength="2000" placeholder="여기에 입력하세요 (Enter 보내기 · Shift+Enter 줄바꿈)" aria-label="체험 입력"></textarea><button type="submit" class="btn sm">보내기</button></form>
<p class="try-foot">개인정보를 입력하지 마세요 · 체험용 축소판의 답변은 틀릴 수 있습니다</p>
</div></div>
<script>window.KELI_TRY={json.dumps({t["svc"]: {"name": t["name"], "what": t["what"], "samples": t["samples"]} for t in TRY_DEMOS}, ensure_ascii=False)};</script>
<script>{TRY_JS}</script>
'''

def page_experience():
    secs = ''
    for cat in DEMO_CATS:
        items = [d for d in DEMO_ITEMS if d.get('category') == cat]
        secs += (f'<div class="walk-grp grp-h" style="--ac:{area_color(_area_key(cat))};margin-top:32px"><strong>{E(cat)}</strong><span>{len(items)}개 서비스</span></div>'
                 f'<div class="grid g3 vids fgrid">{"".join(follow_card(d) for d in items)}</div>')
    body = crumb(('services.html', 'HAI Ecosystems'), (None, 'HAI 체험관')) + f"""
<section class="hero" style="padding-top:48px;padding-bottom:36px"><div class="wrap"><span class="eyebrow">HAI Ecosystems · 체험관</span><h1>로그인 없이,<br>브라우저에서 바로 체험합니다.</h1>
<p class="lead">이음이·이루미와 함께 나에게 맞는 HAI를 찾고, 미니 체험판과 영상·매뉴얼로 바로 써 봅니다.</p>
<div class="acts"><a class="btn" href="#find">나에게 맞는 HAI 찾기</a><a class="btn ghost" href="#try">바로 체험</a><a class="btn ghost" href="#real">실제 서비스 체험{'' if TRIALS else ' <span class="badge soon later">추후 공개</span>'}</a><a class="btn ghost" href="#follow">전체 데모 영상 및 데모 신청</a><a class="more" href="services.html">서비스 목록</a></div>{MKT_NOTICE}</div></section>
<section class="sec" id="find" style="padding-top:8px"><div class="wrap narrow" style="max-width:980px">
<div class="row" style="margin-bottom:14px"><h2 style="font-size:28px">나에게 맞는 HAI 찾기</h2><span class="muted small">질문 5개 · 1분</span></div>
{finder_html()}
</div></section>
<section class="sec" id="try" style="padding-top:0"><div class="wrap">
<div class="row" style="margin-bottom:8px"><h2 style="font-size:28px">바로 체험</h2><span class="muted small">직접 해 보기 <span data-count="walk">{len(WALKS)}개</span></span></div>
<p class="note" style="margin:0 0 18px">이음이·이루미가 내는 미션에 따라, 서비스 화면에서 단추를 누르고 글을 입력하며 직접 써 봅니다. 화면은 서비스 매뉴얼·소개자료에 실린 화면을 본떠 다시 만든 체험용이라 실제 서비스와 연결되어 있지 않고, 입력한 내용은 저장되거나 전송되지 않습니다. 「AI 미니 체험」이 있는 서비스는 KELI 사무국이 만든 체험용 축소판으로 핵심 기능을 직접 써 볼 수 있습니다(실제 서비스와 다르며, 개인정보는 입력하지 마세요).</p>
<div class="row" style="margin-bottom:20px">{tabs('walk', [(a[0], a[1]) for a in AREAS if any(x['area'] == a[0] and x['slug'] in WALKS for x in SERVICES)])}</div>
<div class="grid g3 walk-grid" data-items="walk">{walk_grid_html() or '<div class="empty">직접 해 보기를 준비하고 있습니다.</div>'}</div>
</div></section>
<section class="sec" id="real" style="padding-top:0"><div class="wrap">
<div class="row" style="margin-bottom:8px"><h2 style="font-size:28px">실제 서비스 체험{'' if TRIALS else ' <span class="badge soon later">추후 공개</span>'}</h2><span class="muted small">{(str(len(TRIALS)) + '개 서비스') if TRIALS else '준비 중'}</span></div>
<p class="note" style="margin:0 0 18px">개발 기업이 제공한 체험 계정이나 체험 링크로 실제 서비스를 직접 써 봅니다. 체험 계정은 여러 사람이 함께 쓰므로 개인정보나 중요한 자료를 올리지 마세요.</p>
{('<div class="grid g3 trial-grid">' + ''.join(f'<div class="trial-card"><strong class="t"><a href="{svc_page_of(x["name"])}">{E(x["name"])}</a></strong><span class="small muted">{E(x.get("one") or "")}</span>{trial_box(x["slug"], x["name"])}</div>' for x in SERVICES if x["slug"] in TRIALS) + '</div>') if TRIALS else '<div class="empty">기업별 체험 계정을 준비하고 있습니다. 준비되는 대로 이곳과 각 서비스 페이지에 열어 드립니다.</div>'}
</div></section>
<section class="sec alt" id="follow"><div class="wrap">
<div class="row" style="margin-bottom:4px"><h2 style="font-size:28px">전체 데모 영상 및 데모 신청</h2><span class="muted small">{len(DEMO_ITEMS)}개 서비스</span></div>
<p class="note" style="margin:0">영상으로 사용 흐름을 보고, 매뉴얼(PDF)로 화면을 따라가 본 뒤, Marketplace에서 데모를 신청해 직접 써 보세요.</p>
{secs}
<p class="note" style="margin-top:24px">{DEMO_NOTE} 영상과 매뉴얼의 저작권은 한림대학교와 각 개발 기업에 있습니다.</p>
</div></section>
{try_modal_html()}
{walk_modal_html()}
<script>{TRIAL_JS}</script>
"""
    write('experience.html', 'HAI 체험관 · KELI', body, desc='HAI Ecosystems 체험관 — 로그인 없이 브라우저에서 AI 교육 서비스의 핵심 기능을 미니 체험판으로 써 보고, 모든 서비스를 영상과 매뉴얼로 따라 해 봅니다.')

TRY_JS = r"""(function(){
  var m=document.querySelector('.try-modal'); if(!m) return; var log=m.querySelector('.try-log'), ta=m.querySelector('textarea'), form=m.querySelector('.try-form'), sm=m.querySelector('.try-samples'), tt=m.querySelector('#try-title');
  var cur=null, msgs=[], busy=false, last=null;
  function esc(s){ return String(s||'').replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function fmt(t){ var parts=String(t||'').split('```'); return parts.map(function(p,i){ if(i%2){ return '<pre><code>'+esc(p.replace(/^[a-zA-Z]*\n/,''))+'</code></pre>'; } return esc(p).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\n/g,'<br>'); }).join(''); }
  function add(role, html){ var d=document.createElement('div'); d.className='try-msg '+role; d.innerHTML=html; log.appendChild(d); log.scrollTop=log.scrollHeight; return d; }
  function open(svc, from){ var t=(window.KELI_TRY||{})[svc]; if(!t) return; cur=svc; msgs=[]; last=from; tt.textContent=t.name+' · '+t.what; log.innerHTML='';
    add('bot', esc(t.name+' 미니 체험판입니다. 아래 예시를 누르거나 직접 입력해 보세요.'));
    sm.innerHTML=t.samples.map(function(x){ return '<button type="button" class="chip">'+esc(x.split('\n')[0].slice(0,40))+(x.length>40||x.indexOf('\n')>-1?'…':'')+'</button>'; }).join('');
    [].forEach.call(sm.querySelectorAll('button'), function(b,i){ b.addEventListener('click', function(){ send(t.samples[i]); }); });
    m.hidden=false; document.body.style.overflow='hidden'; setTimeout(function(){ ta.focus(); }, 50);
    try{ if(window.KELI_API&&navigator.sendBeacon) navigator.sendBeacon(window.KELI_API+'/api/hit', new Blob([JSON.stringify({t:'click',p:location.pathname,x:'try:'+svc})],{type:'text/plain'})); }catch(e){} }
  function close(){ m.hidden=true; document.body.style.overflow=''; if(last) last.focus(); }
  function send(text){ text=String(text||'').trim(); if(!text||busy||!cur) return; busy=true; ta.value=''; add('me', fmt(text)); msgs.push({role:'user',content:text});
    var w=add('bot wait','<span class="dots"><i></i><i></i><i></i></span>');
    if(!window.KELI_API){ w.className='try-msg bot'; w.innerHTML='지금은 체험 서버에 연결할 수 없어요. 잠시 뒤에 다시 해 주세요.'; busy=false; return; }
    fetch(window.KELI_API+'/api/try',{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify({svc:cur,messages:msgs.slice(-8)})})
      .then(function(r){ return r.json().catch(function(){ return {}; }).then(function(j){ return {ok:r.ok, status:r.status, j:j}; }); })
      .then(function(x){ w.className='try-msg bot';
        if(x.ok&&x.j.answer){ w.innerHTML=fmt(x.j.answer); msgs.push({role:'assistant',content:x.j.answer}); }
        else { msgs.pop(); w.innerHTML=esc((x.status===404||x.status===401)?'미니 체험판을 준비하고 있어요. 조금만 기다려 주세요.':(x.j.error||'잠시 뒤에 다시 해 주세요.')); } })
      .catch(function(){ msgs.pop(); w.className='try-msg bot'; w.innerHTML='연결이 원활하지 않아요. 잠시 뒤에 다시 해 주세요.'; })
      .then(function(){ busy=false; log.scrollTop=log.scrollHeight; }); }
  document.addEventListener('click', function(e){ var b=e.target.closest('[data-try]'); if(b){ e.preventDefault(); open(b.getAttribute('data-try'), b); return; } if(e.target.closest('[data-tclose]')) close(); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape'&&!m.hidden) close(); });
  form.addEventListener('submit', function(e){ e.preventDefault(); send(ta.value); });
  ta.addEventListener('keydown', function(e){ if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){ e.preventDefault(); send(ta.value); } });
})();"""


# ------------------------------------------------------------------ 인사이트(연구회·칼럼 연재) — 옛 플랫폼 칼럼 게시판 이관(2026-11-27)
INSIGHT = _load_json(os.path.join(OUT, 'content', 'insight.json'), {'series': [], 'posts': []})
INS_SERIES = {s['id']: s for s in INSIGHT.get('series', [])}
def _ins_prepare(x):
    """관리자 화면에서 PDF만 올린 글: 배포할 때 쪽마다 그림(pNN.jpg)으로 펼치고, 표지가 없으면 첫 화면을 잘라 cover.jpg 로 쓴다."""
    if x.get('pages') or not (x.get('pdf') or {}).get('url'):
        return x
    import subprocess, tempfile, urllib.request
    try:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        url = x['pdf']['url']; d_rel = f'content/files/insight/{x["id"]}'; d = os.path.join(OUT, d_rel); os.makedirs(d, exist_ok=True)
        tmp = tempfile.mkdtemp()
        src = os.path.join(tmp, 'in.pdf')
        if url.startswith('http'):
            urllib.request.urlretrieve(url, src)
        else:
            shutil.copy(os.path.join(OUT, url), src)
        info = subprocess.run(['pdfinfo', src], capture_output=True, text=True, timeout=60).stdout
        w, h = [float(v) for v in info.split('Page size:')[1].split('pts')[0].split(' x ')]
        width = 1100 if h > w else 1400
        subprocess.run(['pdftoppm', '-r', f'{width / w * 72:.2f}', '-png', src, os.path.join(tmp, 'pg')], check=True, timeout=600)
        pages = []; k = 0
        for f in sorted(os.listdir(tmp)):
            if not f.startswith('pg'): continue
            im = Image.open(os.path.join(tmp, f)).convert('RGB')
            if not x.get('cover') and not pages:
                cv = im.crop((0, 0, im.width, min(im.height, im.width))); cv.thumbnail((800, 800)); cv.save(os.path.join(d, 'cover.jpg'), quality=84)
                x['cover'] = f'{d_rel}/cover.jpg'
            for y in range(0, im.height, 2000):
                k += 1; c = im.crop((0, y, im.width, min(im.height, y + 2000))); fn = f'p{k:02d}.jpg'
                c.save(os.path.join(d, fn), quality=82, optimize=True, progressive=True); pages.append({'src': f'{d_rel}/{fn}', 'w': c.width, 'h': c.height})
        x['pages'] = pages
        shutil.rmtree(tmp, ignore_errors=True)
        print('insight: rendered', x['id'], len(pages), 'images')
    except Exception as e:
        print('insight: render failed', x.get('id'), e)
    return x
INS_POSTS = sorted([_ins_prepare(x) for x in INSIGHT.get('posts', []) if x.get('published', True) is not False], key=lambda x: (x.get('date', '').replace('-', '.')), reverse=True)
INSIGHT['series'] = [s for s in INSIGHT.get('series', []) if any(p['series'] == s['id'] for p in INS_POSTS)]
for _s in INSIGHT['series']: _s.setdefault('short', _s['name']); _s.setdefault('lead', ''); _s.setdefault('org', ''); _s.setdefault('cats', [])
CSS = CSS + r"""
.ins-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr)); gap: 22px; }
.ins-card { display: flex; flex-direction: column; gap: 10px; color: inherit; }
.ins-card:hover { text-decoration: none; }
.ins-card .ic { aspect-ratio: 1 / 1; border-radius: 14px; overflow: hidden; border: 1px solid var(--line); background: var(--bg2); box-shadow: 0 6px 20px rgba(0,0,0,.08); transition: transform .25s, box-shadow .25s; }
.ins-card:hover .ic { transform: translateY(-4px); box-shadow: 0 16px 36px rgba(0,0,0,.16); }
.ins-card .ic img { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
.ins-card .t { font-weight: 700; line-height: 1.4; }
.ins-card .m { font-size: 13px; color: var(--muted); }
.ins-ser { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 18px; }
.ins-ser a { display: flex; flex-direction: column; gap: 8px; padding: 24px; border: 1px solid var(--line); border-radius: 18px; color: inherit; background: var(--bg); }
.ins-ser a:hover { text-decoration: none; border-color: #0a5bd8; }
.ins-ser b { font-size: 20px; } .ins-ser small { color: var(--muted); }
.ins-read { display: flex; flex-direction: column; align-items: center; margin: 8px 0 24px; }
.ins-read img { display: block; width: 100%; max-width: 820px; height: auto; }
.ins-read.wide img { max-width: 1000px; }
.ins-acts { display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0 4px; justify-content: center; }
.ins-nav { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; } .ins-nav a { padding: 14px 16px; border: 1px solid var(--line); border-radius: 12px; color: inherit; font-size: 14px; } .ins-nav a small { display: block; color: var(--muted); } .ins-nav .nx { text-align: right; }
@media (max-width: 600px) { .ins-nav { grid-template-columns: 1fr; } .ins-nav .nx { text-align: left; } }
"""
def ins_card(x):
    ser = INS_SERIES.get(x['series'], {})
    return (f'<a class="ins-card" href="insight-{x["id"]}.html" data-key="{E(x.get("cat", ""))}"><span class="ic"><img src="{E(x.get("cover", ""))}" alt="" loading="lazy"></span>'
            f'<span class="m"><span class="badge" style="margin-right:6px">{E(x.get("cat", ""))}</span>{E(ser.get("short", ""))}</span><span class="t">{E(x["title"])}</span><span class="m">{E(x["date"])}</span></a>')

INS_CONTACT = '참여 대학의 연구회·교수 칼럼 연재를 기다립니다. 기고 문의: KELI 사무국 +82 033-248-3246, 3242, 3044 / contact@keliedu.org'

def page_insight():
    sers = ''.join(f'<a href="insight-{s["id"]}.html"><small>연재 · {sum(1 for x in INS_POSTS if x["series"] == s["id"])}편</small><b>{E(s["name"])}</b><span class="muted">{E(s["lead"])}</span><small>{E(s["org"])}</small></a>' for s in INSIGHT.get('series', []))
    cats = []
    for x in INS_POSTS:
        if x.get('cat') and x['cat'] not in cats: cats.append(x['cat'])
    body = crumb(('news.html', '소식'), (None, '인사이트')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">인사이트</span><h1>인사이트.</h1>
<p class="lead">KELI 참여 대학 교수진의 연구회·칼럼 연재와 AI에듀테크센터의 분석 보고서입니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><h2 style="font-size:24px;margin-bottom:16px">연재</h2><div class="ins-ser">{sers}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="row" style="margin-bottom:20px"><h2 style="font-size:24px">최신 글</h2>{tabs('ins', [(c, c) for c in cats])}</div>
<div class="ins-grid" data-items="ins">{''.join(ins_card(x) for x in INS_POSTS)}</div>
<p class="note" style="margin-top:24px">{INS_CONTACT}</p>
</div></section>
'''
    write('insight.html', '인사이트 · KELI', body, desc='KELI 참여 대학 교수진의 연구회·칼럼 연재와 글로컬대학30 AI에듀테크센터의 AI 튜터 분석 보고서')
    for s in INSIGHT.get('series', []):
        items = [x for x in INS_POSTS if x['series'] == s['id']]
        tb = tabs('ins', [(c, c) for c in s.get('cats', [])]) if len(s.get('cats', [])) > 1 else ''
        others = ' · '.join(f'<a href="insight-{o["id"]}.html">{E(o["name"])}</a>' for o in INSIGHT.get('series', []) if o['id'] != s['id'])
        body = crumb(('news.html', '소식'), ('insight.html', '인사이트'), (None, s['name'])) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">인사이트 · 연재</span><h1>{E(s["name"])}.</h1><p class="lead">{E(s["lead"])}</p><p class="muted">{E(s["org"])}</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="row" style="margin-bottom:20px"><h2 style="font-size:24px">글 {len(items)}편</h2>{tb}</div>
<div class="ins-grid" data-items="ins">{''.join(ins_card(x) for x in items)}</div>
<p class="note" style="margin-top:24px">다른 연재: {others} · <a href="insight.html">인사이트 전체</a></p>
</div></section>
'''
        write(f'insight-{s["id"]}.html', f'{s["name"]} · KELI 인사이트', body, desc=s['lead'][:150])
    for x in INS_POSTS: page_insight_post(x)

def page_insight_post(x):
    ser = INS_SERIES.get(x['series'], {})
    same = [o for o in INS_POSTS if o['series'] == x['series']]
    i = same.index(x)
    prv = same[i + 1] if i + 1 < len(same) else None
    nxt = same[i - 1] if i > 0 else None
    wide = any(p['w'] > p['h'] for p in x.get('pages') or [])
    imgs = ''.join(f'<img src="{E(p["src"])}" width="{p["w"]}" height="{p["h"]}" alt="{E(x["title"])} ({k + 1}/{len(x.get("pages") or [])})" loading="{"eager" if k == 0 else "lazy"}">' for k, p in enumerate(x.get('pages') or []))
    links = ''.join(f'<a class="btn ghost sm" href="{E(l["url"])}" target="_blank" rel="noopener">{E(l["label"])}</a>' for l in x.get('links', []))
    vids = x.get('videos') or []
    vsec = ''
    if vids:
        vt = x.get('videos_title') or f'영상 {len(vids)}편'
        figs = ''.join(f'<figure class="ins-vid"><video controls preload="none" playsinline poster="{E(v["poster"])}" controlsList="nodownload" title="{E(v["title"])}"><source src="{E(v["src"])}" type="video/mp4"></video>'
                       f'<figcaption><span class="n">{k + 1:02d}</span><b>{E(v["title"])}</b><small>{E(v.get("who", ""))}</small></figcaption></figure>' for k, v in enumerate(vids))
        vsec = (f'<section class="sec" id="videos" style="padding-top:8px"><div class="wrap"><h2 class="ins-h">{E(vt)}</h2>'
                + (f'<p class="lead" style="text-align:center;max-width:820px;margin:0 auto 24px">{E(x["videos_lead"])}</p>' if x.get('videos_lead') else '') + f'<div class="ins-vids">{figs}</div></div></section>')
        links = f'<a class="btn ghost sm" href="#videos">{E(vt)} 보기</a>' + links
    nav = (f'<a href="insight-{prv["id"]}.html"><small>이전 글</small>{E(prv["title"])}</a>' if prv else '<span></span>') + (f'<a class="nx" href="insight-{nxt["id"]}.html"><small>다음 글</small>{E(nxt["title"])}</a>' if nxt else '<span></span>')
    body = crumb(('news.html', '소식'), ('insight.html', '인사이트'), (f'insight-{x["series"]}.html', ser.get('short', '')), (None, x['title'])) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:24px"><div class="wrap narrow" style="max-width:900px">
<span class="eyebrow">{E(ser.get("name", ""))} · {E(x.get("cat", ""))}</span><h1 data-fit="22" style="font-size:clamp(26px,4vw,38px)">{headline(x["title"])}</h1>{share_btn()}
<p class="lead" style="margin-top:4px">{E(x.get("lead", ""))}</p><p class="muted">{E(x["date"])} · {E(ser.get("org", ""))}</p>
<div class="ins-acts"><a class="btn sm" href="{E(x["pdf"]["url"])}" target="_blank" rel="noopener">PDF 원본 보기</a><a class="btn ghost sm" href="{E(x["pdf"]["url"])}" download="{E(x["pdf"]["name"])}">내려받기 ({E(x["pdf"]["size"])})</a>{links}</div>
</div></section>
{vsec}<section class="sec" style="padding-top:8px"><div class="wrap">{'<h2 class="ins-h">보고서 본문</h2>' if vids else ''}
{f'<div class="ins-read{" wide" if wide else ""}">{imgs}</div>' if imgs else '<iframe class="pdf-frame" src="' + E(x['pdf']['url']) + '#view=FitH" title="' + E(x['title']) + '" loading="lazy"></iframe>'}
<p class="note" style="max-width:900px;margin:0 auto">글자가 작게 보이면 「PDF 원본 보기」로 크게 볼 수 있습니다. 인용할 때는 출처({E(ser.get("name", ""))})를 밝혀 주세요.</p>
</div></section>
<section class="sec alt"><div class="wrap narrow" style="max-width:900px"><div class="ins-nav">{nav}</div>
<p style="margin-top:16px"><a class="more" href="insight-{x["series"]}.html">{E(ser.get("name", ""))} 전체 보기</a></p></div></section>
'''
    write(f'insight-{x["id"]}.html', f'{x["title"]} · KELI 인사이트', body, desc=(x.get('lead') or x['title'])[:150])

def page_videos():
    keli = ''.join(vid_card(v) for v in VIDEOS_KELI) or '<div class="empty">아직 KELI 영상이 없습니다.</div>'
    rel = ''.join(vid_card(v) for v in VIDEOS_REL)
    body = crumb(('news.html', '소식'), (None, '영상')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:40px"><div class="wrap"><span class="eyebrow">영상</span><h1>KELI를 영상으로.</h1><p class="lead">국제 심포지엄 실시간 녹화부터 HAI Ecosystems 소개까지, 한림대학교 유튜브의 KELI 영상을 이 자리에서 바로 봅니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">KELI 영상</h2><span class="muted small">{len(VIDEOS_KELI)}건</span></div>
<div class="grid g2 vids" data-videos="keli">{keli}</div>
</div></section>
<section class="sec alt"><div class="wrap narrow" style="max-width:900px">
<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">관련 영상</h2><span class="muted small">HAI Ecosystems · 에듀테크 소프트랩 {len(VIDEOS_REL)}건</span></div>
<div class="grid g2 vids" data-videos="related">{rel}</div>
<p class="note" style="margin-top:16px">{VIDEO_NOTE} <a href="{VIDEOS.get("source", "https://www.youtube.com/@HALLYMNEWS")}" target="_blank" rel="noopener">채널 바로가기</a></p>
</div></section>
{extra_videos_html()}'''
    write('videos.html', '영상 · KELI', body)

def extra_videos_html():
    out = ''
    if False and DEMODAY:   # 데모데이 시연 영상은 사이트에 싣지 않음
        out += ('<section class="sec alt" id="demoday"><div class="wrap narrow" style="max-width:900px">'
                f'<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">데모데이 시연 영상</h2><span class="muted small">HAI Ecosystems 개발 기업 시연 {len(DEMODAY)}건</span></div>'
                '<div class="grid g2">' + ''.join(f'<div>{_mp4_player(m["mp4"][0], m["title"])}<p style="margin-top:6px"><a class="more" href="{legacy_href(m)}">자료 보기 ›</a></p></div>' for m in DEMODAY) + '</div></div></section>')
    for i, (vs, ttl, sub, anchor) in enumerate(((VIDEOS_SEMINAR, '한림지식공유세미나', '한림대학교 교수진의 AI·융합 연구 강연', 'seminar'),)):
        if not vs: continue
        out += (f'<section class="sec{"" if i % 2 == 0 else " alt"}" id="{anchor}"><div class="wrap narrow" style="max-width:900px">'
                f'<div class="row" style="margin-bottom:16px"><h2 style="font-size:28px">{ttl}</h2><span class="muted small">{E(sub)} {len(vs)}건</span></div>'
                f'<div class="grid g2 vids">{"".join(vid_card(v) for v in vs)}</div></div></section>')
    return out

# ------------------------------------------------------------------ 구 KELI 플랫폼 보관 자료(old-keli/, scripts/backup_old_platform.py 로 백업)
LEGACY_DIR = os.path.join(OUT, 'old-keli')
LEGACY_ORDER = ['notice', 'news', 'newsletter', 'column-khighedu', 'column-humanities', 'solution-data', 'edu-ai', 'edu-learner', 'edu-professor', 'edu-corporate',
                'archive-business', 'archive-technic', 'archive-policy', 'archive-guidebook', 'seminar', 'partner-video']
def _legacy_items():
    out = []
    if not os.path.isdir(LEGACY_DIR): return out
    for b in os.listdir(LEGACY_DIR):
        bd = os.path.join(LEGACY_DIR, b)
        if not os.path.isdir(bd): continue
        for sq in os.listdir(bd):
            mp = os.path.join(bd, sq, 'meta.json')
            if os.path.exists(mp):
                m = _load_json(mp, {}); m['dir'] = f'old-keli/{b}/{sq}'
                vp = os.path.join(bd, sq, 'view.html')
                m['mp4'] = list(dict.fromkeys(re.findall(r'/page/keli/demoday/([\w.-]+)\.mp4', open(vp, encoding='utf-8').read()))) if os.path.exists(vp) else []
                m['mp4'] = [x for x in m['mp4'] if os.path.exists(os.path.join(LEGACY_DIR, 'demoday', x + '.mp4'))]
                if m.get('title'): out.append(m)
    return sorted(out, key=dkey, reverse=True)
LEGACY = _legacy_items()
def legacy_href(m): return f'legacy-{m["board"]}-{m["seq"]}.html'
def _legacy_body(m):
    import sys as _sys
    if os.path.join(OUT, 'scripts') not in _sys.path: _sys.path.insert(0, os.path.join(OUT, 'scripts'))
    from fetch_events import clean_html as _ch
    b = m.get('body_html') or ''
    for im in m.get('images') or []:
        b = b.replace(im['src'], f'{m["dir"]}/{im["file"]}')
    b = re.sub(r'<iframe[^>]+youtube[^>]*>\s*</iframe>', '', b, flags=re.S)
    b = _ch(b, 'https://keliedu.org')
    b = re.sub(r'(src|href)="https://keliedu\.org/(old-keli/[^"]+)"', r'\1="\2"', b)
    return b
def page_legacy():
    if not LEGACY: return
    labels = {}
    for m in LEGACY: labels[m['board']] = m.get('board_label') or m['board']
    for m in LEGACY:
        vids = ''.join(f'<div class="vid" data-vid="{y}" data-embed="https://www.youtube-nocookie.com/embed/{y}?autoplay=1&amp;rel=0"><button type="button" class="vid-play" aria-label="영상 재생"><img src="https://i.ytimg.com/vi/{y}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span></button><div class="vid-body"><a class="more" href="https://www.youtube.com/watch?v={y}" target="_blank" rel="noopener">YouTube에서 보기</a></div></div>' for y in m.get('youtube') or [])
        files = ''.join(f'<a class="li" href="{m["dir"]}/{E(f["file"])}" target="_blank" rel="noopener"><span class="t">{E(f["name"])}</span><span class="d">{E(_fmt_bytes(f.get("size", 0)))}</span></a>' for f in m.get('files') or [])
        body = crumb(('archive.html', '아카이브'), ('legacy.html', '구 KELI 플랫폼 자료'), (None, m['title'][:40])) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap narrow" style="max-width:900px"><span class="eyebrow">구 KELI 플랫폼 · {E(labels[m["board"]])}</span><h1 style="font-size:clamp(26px,3.6vw,36px);text-wrap:balance">{E(m["title"])}</h1><p class="muted">{E((m.get("date") or "").replace("-", "."))} · 구 KELI 플랫폼(keliedu.org)에서 옮겨 보관한 글</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px"><article class="art">
{('<div class="grid g1 vids" style="margin-bottom:24px">' + vids + '</div>') if vids else ''}
{''.join(_mp4_player(x, m['title']) for x in m.get('mp4') or [])}
{_legacy_body(m)}
{('<h2 class="art-h">첨부파일</h2><div class="list">' + files + '</div>') if files else ''}
<div class="art-note">※ 이 글은 구 KELI 플랫폼이 닫혀도 볼 수 있도록 원문과 첨부파일을 그대로 옮겨 보관한 것입니다. 내용은 게시 당시 기준입니다.<br>· 문의: KELI 사무국 +82 033-248-3246, 3242, 3044 / contact@keliedu.org</div>
</article><p style="margin-top:24px"><a class="more" href="legacy.html#{m["board"]}">‹ 목록으로</a></p></div></section>'''
        write(legacy_href(m), f'{m["title"][:60]} · 구 KELI 플랫폼 자료', body, desc=(m.get('body_text') or m['title'])[:150])
    secs = ''
    for b in LEGACY_ORDER + sorted(set(labels) - set(LEGACY_ORDER)):
        its = [m for m in LEGACY if m['board'] == b]
        if not its: continue
        rows = ''.join(f'<a class="li" href="{legacy_href(m)}"><span><span class="t">{E(m["title"])}</span>{("<span class=badge style=margin-left:8px>영상</span>") if m.get("youtube") else ""}{("<span class=badge style=margin-left:8px>첨부 " + str(len(m["files"])) + "</span>") if m.get("files") else ""}</span><span class="d">{E((m.get("date") or "").replace("-", "."))}</span></a>' for m in its)
        secs += f'<div class="head" id="{b}" style="margin-top:40px"><h2>{E(labels[b])}</h2><span class="muted small">{len(its)}건</span></div><div class="list">{rows}</div>'
    body = crumb(('archive.html', '아카이브'), (None, '구 KELI 플랫폼 자료')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap narrow" style="max-width:900px"><span class="eyebrow">아카이브</span><h1>구 KELI 플랫폼 자료.</h1><p class="lead">구 KELI 플랫폼(keliedu.org/keli)에 올라 있던 공지·뉴스·칼럼·자료·영상을 원문 그대로 옮겨 보관했습니다. 구 플랫폼이 닫혀도 여기서 볼 수 있습니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="chips">{"".join(f'<a class="chip" href="#{b}">{E(labels[b])}</a>' for b in LEGACY_ORDER if b in labels)}</div>
{secs}
<p class="note" style="margin-top:24px">총 {len(LEGACY)}건 · 2026. 11. 12. 백업. 정리된 아카이브(실증 사례집·기술 동향·매뉴얼)는 <a href="archive.html">아카이브</a>에서 볼 수 있습니다.</p>
</div></section>'''
    write('legacy.html', '구 KELI 플랫폼 자료 · KELI 아카이브', body, desc='구 KELI 플랫폼(keliedu.org)의 공지·뉴스·칼럼·자료·영상을 원문 그대로 보관한 아카이브.')
def _mp4_player(x, title):
    return (f'<figure class="art-fig"><video controls preload="metadata" playsinline poster="old-keli/demoday/{x}.jpg" controlsList="nodownload" style="width:100%;aspect-ratio:16/9;background:#000;border-radius:16px" title="{E(title)}">'
            f'<source src="old-keli/demoday/{x}.mp4" type="video/mp4"></video><figcaption>{E(title)} — 데모데이 시연 영상</figcaption></figure>')
DEMODAY = [m for m in LEGACY if m.get('mp4')]
def _fmt_bytes(b):
    try: b = int(b)
    except Exception: return ''
    return f'{b / 1048576:.1f} MB' if b > 1048576 else f'{max(1, round(b / 1024))} KB'

def search_index():
    idx = [(f'service-{s["slug"]}.html', s['name'], s['one'] + ' · ' + AREA_LABEL.get(s['area'], s['area'])) for s in SERVICES]
    idx += [('about.html', 'KELI 소개', '정의 · 비전 · 구조 · 사무국'), ('services.html', 'HAI Ecosystems', f'서비스 {len(SERVICES)}'), ('curriculum.html', 'AI 융합교육과정', '수업 6단계와 서비스'), ('join.html', 'KELI 협의체 참여', '도입 절차 · 이용 방식 · 참여 기관 · 문의'), ('archive.html', '아카이브', '사례집 · 기술 동향 · 매뉴얼'), ('notice.html', '공지사항', '소식'), ('events.html', '행사', '심포지엄 · 데모데이 · 매칭데이'), ('newsletter.html', '뉴스레터', '구독')]
    idx += [(ev_href(it), it['title'], '행사 · ' + (it.get('when') or '')) for it in FEED_ITEMS]
    idx += [(pr_href(it), it['title'], ('언론 보도 · ' if it.get('src') == 'unn' else '보도자료 · ') + (it.get('date') or '')) for it in PRESS_ALL]
    idx += [('videos.html', v['title'], '영상 · ' + (v.get('published') or v.get('published_text') or '')) for v in VIDEO_ITEMS]
    idx += [(f'videos.html#{v["group"]}', v['title'], '영상 · ' + (v.get('date') or '')) for v in VIDEOS_EXTRA]
    idx += [(f'demos.html#demo-{d["id"]}', d['name'] + ' 데모 영상' + (' (' + d['audience'] + ')' if d.get('audience') else ''), '데모 영상 · ' + d.get('category', '')) for d in DEMO_ITEMS]
    idx += [(arch_href(a)[0], a['title'], '아카이브 · ' + dict(ARCH_CATS).get(a.get('cat'), '')) for a in ARCHIVE]
    idx += [(f'notice-{n["id"]}.html', n['title'], '공지사항 · ' + n['cat'] + ' · ' + n.get('date', '')) for n in NOTICES]
    return idx

def build_kb():
    """챗봇 지식: 사이트의 사실만 모은 짧은 조각들(국문 + 가능하면 영문). 서버(/api/chat)가 질문과 맞는 조각을 골라 답에 쓴다."""
    chunks = []
    def add(id_, title, text, url, lang='ko'):
        chunks.append({'id': id_, 'title': title, 'text': re.sub(r'\s+', ' ', _inner_text(text)).strip(), 'url': url, 'lang': lang})
    add('about', 'KELI 소개', 'KELI(K-University AI EdTech and Learning Initiative)는 한림대학교가 개발하고 수업에서 검증한 AI 교육 서비스 HAI Ecosystems를 국내외 대학·기관·기업에 제공하고, 함께 실증하고 확산하는 고등교육 AI 공유 플랫폼. 주관: 한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터). 운영 사이클: 발견 → 연결 → 실증 → 확산. 조직: 총회, 운영위원회, 기술·표준위원회, 품질·윤리위원회, KELI 사무국. 참여 주체: 국내 대학, 해외 대학·기관, 에듀테크 기업, 유관기관.', SITE_URL + 'about.html')
    add('about-en', 'About KELI', 'KELI (K-University AI EdTech and Learning Initiative) is a higher-education AI sharing platform: Hallym University provides HAI Ecosystems, AI education services it developed and validated in real classes, to universities, institutions and companies in Korea and abroad, which test and scale them together. Run by the KELI Secretariat (Center for AI Education Advancement, Hallym University). Cycle: discover → connect → validate → scale.', SITE_URL + 'en.html', 'en')
    add('contact', 'KELI 사무국 연락처', f'한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터). 전화 +82 033-248-3246, 3242, 3044, 이메일 {EMAIL}, 주소 (24252) 강원특별자치도 춘천시 한림대학길 1 한림대학교, Instagram @hallym_keli, 사이트 {SITE_URL}. 메일 제목 앞에 [서비스 도입 문의]를 붙이면 빠름.', SITE_URL + 'join.html#inquiry')
    add('join', 'KELI 협의체 참여·도입 절차', '도입 4단계: 1 문의(도입 문의 폼 또는 이메일로 기관명·관심 서비스·적용 교과목) → 2 상담·시연(사무국이 무상 시연·적용 방법 안내) → 3 시범 도입(실제 수업에 적용해 효과 확인, 무상 또는 협의) → 4 정식 도입(교과목·범위·기간을 정해 운영, 유상·기관별 협의). 에듀테크 기업은 도입 문의 폼에서 참여 유형을 "에듀테크 기업"으로 선택하고 등재 희망 서비스명을 적으면 Marketplace 등재 절차를 안내.', SITE_URL + 'join.html')
    add('members', '참여 기관', f'참여 대학({len(UNIV)}): {", ".join(UNIV)}. 참여 에듀테크 기업({len(CORP)}): {", ".join(CORP)}. 홈 숫자: AI 교육 서비스 {svc_stat()[0]}, 참여 기관 {STATS["universities"] + STATS["companies"]}, AI 결합 강좌 {LIVE["courses"]}.', SITE_URL + 'join.html#members')
    add('stages', '수업 6단계와 서비스', '수업 6단계: 01 설계, 02 콘텐츠 생성, 03 수업·상호작용, 04 실습·학습, 05 평가, 06 분석·개선. ' + ' / '.join(f'{v}: ' + ', '.join(x['name'] for x in SERVICES if k in x['stage']) for k, v in STAGES), SITE_URL + 'curriculum.html')
    for x in SERVICES:
        feats = (' 핵심 기능: ' + ', '.join(x['features'])) if x.get('features') else ''
        roles = (' 대상: ' + '·'.join(x['roles'])) if x.get('roles') else ''
        add('svc-' + x['slug'], x['name'], f'{x["name"]} — {x["one"]}. 분류: {AREA_LABEL.get(x["area"], x["area"])}. 운영 상태: {STATUS[x["status"]][0] if x.get("status") else "확인 중"}.{roles} {x.get("desc") or x.get("head") or ""}{feats}' + (f' 서비스 주소: {x["url"]}' if x.get('url') else ''), SITE_URL + f'service-{x["slug"]}.html')
    for it in FEED_ITEMS[:12]:
        add('ev-' + str(it['id']), it['title'], f'행사 · {it.get("when") or ""} · {it.get("place") or ""}. {(it.get("summary") or "")[:400]}', SITE_URL + ev_href(it))
    for n in NOTICES[:10]:
        add('ntc-' + n['id'], n['title'], f'공지사항({n["cat"]}, {n.get("date", "")}). {n.get("summary") or ""} {_inner_text(html_body(n["body"]))[:500]}', SITE_URL + f'notice-{n["id"]}.html')
    for a in ARCHIVE[:40]:
        add('arc-' + str(a['id']), a['title'], f'아카이브 · {dict(ARCH_CATS).get(a.get("cat"), "")} · {a.get("org", "")} {a.get("author", "")} {a.get("date", "")}. {_inner_text(html_body(a["body"]))[:300] if a.get("body") else ""}', SITE_URL + arch_href(a)[0])
    add('menu', '사이트 메뉴', 'KELI 소개(비전 · KELI 협의체 · 조직도) / Marketplace(HAI Ecosystems 서비스, 전체 데모 영상, 수업에 결합하는 방법) / KELI 협의체 참여(참여 방법·절차, 참여 기관, 도입 문의) / 아카이브(' + ' · '.join(l for _, l in ARCH_CATS) + ') / 소식(공지사항, 행사, 영상, 뉴스레터·보도자료) / ENG(영문 소개) / 검색.', SITE_URL)
    for f in BOT.get('faq') or []:
        u = SITE_URL + (f.get('url') or '')
        if f.get('q_ko') and f.get('a_ko'): add('faq-' + hashlib.md5(f['q_ko'].encode('utf-8')).hexdigest()[:8], f['q_ko'], f['a_ko'], u)
        if f.get('q_en') and f.get('a_en'): add('faq-en-' + hashlib.md5(f['q_en'].encode('utf-8')).hexdigest()[:8], f['q_en'], f['a_en'], u if f.get('url') else SITE_URL + 'en.html', 'en')
    json.dump({'site': SITE_URL, 'built': LIVE.get('fetched_at', ''), 'chunks': chunks}, open(os.path.join(OUT, 'assets', 'kb.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    pub = {k: v for k, v in BOT.items() if k in ('enabled', 'greeting_ko', 'greeting_en', 'quick_ko', 'quick_en', 'faq')}
    json.dump(pub, open(os.path.join(OUT, 'assets', 'chatbot.json'), 'w', encoding='utf-8'), ensure_ascii=False)

def page_search():
    idx = search_index()
    json.dump([{'h': h, 't': t, 'd': d} for h, t, d in idx], open(os.path.join(OUT, 'assets', 'search.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    rows = ''.join(f'<a class="li" href="{h}" data-q="{E((t + " " + d).lower())}"><span class="t">{E(t)}</span><span class="d">{E(d)}</span></a>' for h, t, d in idx)
    body = crumb((None, '검색')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap"><h1>검색.</h1></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow" style="max-width:900px">
<div class="field" style="margin-bottom:24px"><label for="q">검색어</label><input id="q" type="search" placeholder="예) 수학, 진단평가, 참여"><span class="hint"><span id="rc"></span></span></div>
<div class="list" id="results">{rows}</div>
</div></section>
'''
    write('search.html', '검색 · KELI', body)

ONE_EN = {'keli': 'Higher-education AI sharing platform', 'hai-ai': 'Integrated portal for AI services', 'hai-fist': 'AI courseware for forensic science', 'hai-mate': 'AI tutor for course operation',
          'hai-mathtutor': 'AI math tutor', 'hai-sync': 'AI learning partner', 'hai-tutor': 'Course-specific intelligent tutor with RAG, developed at Hallym University',
          'lxp': 'AI-based learning experience platform (LXP)', 'hai-forum': 'Active-learning platform', 'hai-bdpi': 'Personality assessment', 'hai-check': 'AI adaptive assessment platform',
          'hai-coder': 'AI coding courseware', 'hai-security': 'Network security courseware', 'hai-lens': 'AI lecture analysis system', 'hai-pbl': 'PBL collaboration platform',
          'hai-research': 'AI researcher matching', 'hai-way': 'AI career design platform', 'hai-gpt': 'Generative AI platform with multi-LLM chatbots for all university members',
          'hai-lrs': 'Learning data analytics infrastructure', 'smartlead': 'Integrated platform for lectures, attendance, assignments, exams and notices',
          'hai-llm': 'Generative AI for universities: ask, compare and create documents', 'hai-epilearn': 'AI courseware for social medicine at the College of Medicine',
          'hai-medlearn-x': 'AI medical education platform', 'hai-docs': 'AI administration platform', 'hai-tag': 'KELI service usage, read through data'}
def page_en():
    svc = ''.join(f'<a class="svc" href="service-{s["slug"]}.html" data-key="{E(s["area"])}"><div class="thumb cover"><span class="cv-k">{E(AREA_EN.get(s["area"], s["area"]))}</span><strong class="cv-name">{E(s["name"])}</strong></div><div class="body"><p>{E(ONE_EN.get(s["slug"], ""))}</p></div></a>' for s in SERVICES)
    body = f'''
<section class="hero"><div class="wrap"><span class="eyebrow">K-University AI EdTech and Learning Initiative</span><h1 class="en">A higher-education AI ecosystem,<br>built together by universities.</h1><p class="lead">KELI is a national-level shared platform. Hallym University develops and classroom-tests AI education services — HAI (Higher-education AI) Ecosystems — and provides them to universities and institutions in Korea and abroad.</p><div class="acts"><a class="btn" href="#contact">Contact us</a><a class="more" href="index.html" lang="ko">한국어</a></div></div></section>
<section class="sec alt"><div class="wrap"><div class="head"><h2>What KELI offers.</h2></div><div class="grid g3">
<div class="card"><h3>HAI Ecosystems</h3><p>19 AI education services developed and classroom-tested by Hallym University, from course design to assessment and analytics.</p></div>
<div class="card"><h3>KELI Marketplace</h3><p>An online portal to browse services and request adoption.</p></div>
<div class="card"><h3>Pilot and training support</h3><p>One-semester pilot operation, faculty training and an effectiveness report.</p></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>How to join.</h2><p class="lead">Every participation starts with the KELI Secretariat. First step: an inquiry and a demo.</p></div>
<div class="steps"><div class="step"><span class="n">1</span><strong>Inquiry</strong><p>Email the secretariat with your institution, service of interest and target course.</p></div><div class="step"><span class="n">2</span><strong>Consultation & demo</strong><p>Free demonstration and guidance.</p></div><div class="step"><span class="n">3</span><strong>Pilot</strong><p>One-semester trial in a real course.</p></div><div class="step"><span class="n">4</span><strong>Adoption</strong><p>Subscription or license agreed with the secretariat.</p></div></div>
<div class="grid g3" style="margin-top:32px"><div class="card"><h3>Universities</h3><p>Join as a KELI consortium member.</p></div><div class="card"><h3>Overseas universities & institutions</h3><p>Localised licence and international programmes.</p></div><div class="card"><h3>EdTech companies</h3><p>Marketplace listing and co-development.</p></div></div>
</div></section>
<section class="sec alt"><div class="wrap"><div class="head"><h2>Services.</h2></div><div class="grid g4">{svc}</div></div></section>
<section class="sec" id="contact"><div class="wrap"><div class="cta"><h2>Contact the KELI Secretariat.</h2><p class="lead">Center for AI Education Advancement, Hallym University</p><div class="acts"><span class="copy">{EMAIL} <button type="button" class="btn sm ghost" data-copy="{EMAIL}">Copy</button></span></div><p class="note">Please start your subject line with [Service inquiry]. 1 Hallymdaehak-gil, Chuncheon, Gangwon State, 24252, Republic of Korea. Follow us on <a href="{INSTA}" target="_blank" rel="noopener">Instagram @hallym_keli</a>.</p></div></div></section>
'''
    html_ = doc('en.html', 'KELI — English', body, desc='KELI is a national-level shared AI platform for higher education led by Hallym University.')
    open(os.path.join(OUT, 'en.html'), 'w', encoding='utf-8').write(nb(html_.replace('<html lang="ko">', '<html lang="en">'), en=True))

# ------------------------------------------------------------------ KELI 앱(PWA): 설치 안내 화면 · 앱 정보(manifest) · 서비스 워커 · 오프라인 화면 (2026-12-11 유은님 지시)
APP_SHORTCUTS = [('HAI 체험관', 'experience.html'), ('HAI Ecosystems', 'services.html'), ('소식', 'news.html'), ('도입 문의', 'join.html#inquiry')]
ANDROID_MIN = '안드로이드 8.0 이상'
def app_apk_block():
    # 안드로이드 설치 파일(APK): CI(pages.yml)가 릴리스 android-latest 에서 content/files/app/ 로 받아 둔다 (2026-12-30 유은님 지시)
    apk = os.path.join(BASE, 'content/files/app/KELI-android.apk')
    if not os.path.exists(apk): return ''
    meta = _load_json(os.path.join(BASE, 'content/files/app/KELI-android.json'), {}) or {}
    mb = os.path.getsize(apk) / 1048576
    ver = meta.get('version') or ''
    info = '<span class="sep">·</span>'.join(f'<span>{E(x)}</span>' for x in [f'버전 {ver}' if ver else '', f'{mb:.1f} MB', (str(meta.get('built')) + ' 빌드') if meta.get('built') else '', ANDROID_MIN] if x)
    debug = (meta.get('kind') or 'debug') != 'release'
    note = ('<p class="apk-note"><span>※</span><span>구글 플레이 등록 전에 쓰는 시험판입니다.<br>새 판이 설치되지 않으면, 기존 KELI 앱을 지운 뒤 다시 설치합니다.</span></p>' if debug else
            '<p class="apk-note"><span>※</span><span>구글 플레이 등록 전에 바로 설치하는 판입니다. 새 판은 덮어서 설치하면 됩니다.</span></p>')
    v = meta.get('code') or int(os.path.getmtime(apk))
    return f'''<div class="apk-card" id="app-apk">
<div class="apk-top"><img src="assets/img/app/icon-512.png" alt="" width="72" height="72"><div><span class="apk-k">안드로이드 설치 파일(APK)</span><h2>KELI 앱을 바로 설치합니다.</h2><p class="apk-i">{info}</p></div>
<a class="btn apk-btn" href="content/files/app/KELI-android.apk?v={v}" download="KELI-android.apk" data-ev="apk_download">APK 내려받기</a></div>
<ol class="apk-steps"><li><b>내려받기</b>휴대폰에서 <i>「APK 내려받기」를</i> 누릅니다.</li><li><b>파일 열기</b>알림이나 <i>「내 파일 › 다운로드」에서</i> <i>「KELI-android.apk」를</i> 엽니다.</li><li><b>설치 허용</b><i>「출처를 알 수 없는 앱」</i> 창이 뜨면, <i>「설정」에서</i> <i>이 브라우저를</i> 허용합니다.</li><li><b>설치</b><i>「설치」를</i> 누릅니다. Play 프로텍트 창이 뜨면, <i>「세부정보 › 무시하고 설치」를</i> 누릅니다.</li></ol>
{note}</div>'''

def page_app():
    body = crumb((None, 'KELI 앱')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap">
<img class="app-hero-ic" src="assets/img/app/icon-512.png" alt="KELI 앱 아이콘" width="112" height="112">
<span class="eyebrow">KELI 앱</span><h1>KELI를 휴대폰 앱으로.</h1>
<p class="lead">KELI 플랫폼을 홈 화면에 설치하면 앱 창으로 열리고, 아래 탭 메뉴로 서비스·체험관·소식을 바로 오갈 수 있습니다. 한 번 본 화면은 인터넷이 끊겨도 다시 열립니다.</p>
<div class="chips" style="justify-content:center;margin-top:20px"><button type="button" class="btn" data-app-install>지금 설치하기</button></div>
<p class="muted small" data-app-state hidden style="margin-top:12px">지금 KELI 앱으로 보고 있습니다.</p>
</div></section>
<section class="sec" style="padding-top:8px"><div class="wrap narrow" style="max-width:900px">
{app_apk_block()}
{'<div class="head" style="margin-top:48px"><h2>홈 화면에 추가하기.</h2><p class="lead">설치 파일 없이 브라우저에서 바로 홈 화면에 추가할 수도 있습니다. 아이폰은 이 방법을 씁니다.</p></div>' if app_apk_block() else ''}
<div class="grid g2" style="gap:24px;align-items:start">
<div class="card" id="app-ios" style="padding:28px"><h3 style="margin-top:0">아이폰·아이패드 (Safari)</h3><ol class="app-steps"><li>Safari로 keli-aied.org를 엽니다.</li><li>아래쪽 가운데 공유 버튼(네모에 위쪽 화살표)을 누릅니다.</li><li>「홈 화면에 추가」를 누르고, 이름이 KELI인지 확인한 뒤 「추가」를 누릅니다.</li></ol></div>
<div class="card" id="app-android" style="padding:28px"><h3 style="margin-top:0">안드로이드 (Chrome·삼성 인터넷)</h3><ol class="app-steps"><li>Chrome이나 삼성 인터넷으로 keli-aied.org를 엽니다.</li><li>화면 위쪽의 「KELI 앱」 띠에서 「설치」를 누르거나, 이 화면의 「지금 설치하기」를 누릅니다.</li><li>띠가 안 보이면 오른쪽 위 메뉴(⋮)에서 「앱 설치」 또는 「홈 화면에 추가」를 누릅니다.</li></ol></div>
</div>
<div class="row" style="margin-top:40px;gap:28px;align-items:center;flex-wrap:wrap;justify-content:flex-start">
<img class="app-qr" src="assets/img/app/qr-app.svg" alt="KELI 앱 설치 화면 QR 코드" width="168" height="168">
<div style="flex:1;min-width:240px"><h3 style="margin:0 0 8px">PC에서 보고 있다면</h3><p class="muted" style="margin:0">휴대폰 카메라로 QR 코드를 찍으면 이 화면이 열립니다. PC의 Chrome·Edge에서는 주소창 오른쪽의 설치 아이콘으로 PC 앱처럼 설치할 수도 있습니다.</p></div>
</div>
<div class="head" style="margin-top:48px"><h2>스토어 앱.</h2><p class="lead">구글 플레이와 앱스토어 등록을 준비하고 있습니다. 등록되면 이곳에 바로가기를 올립니다.</p></div>
<div class="chips"><span class="store-badge">Google Play · 준비 중</span><span class="store-badge">App Store · 준비 중</span></div>
</div></section>
'''
    write('app.html', 'KELI 앱 설치', body, desc='KELI 플랫폼을 휴대폰 홈 화면에 앱으로 설치하는 방법(아이폰·안드로이드·PC)과 스토어 앱 안내.')

def write_feed():
    """새 소식 알림함·푸시 알림용 최신 글 목록(assets/feed.json). k = 글마다 바뀌지 않는 열쇠"""
    import datetime as _dt
    today = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).date()
    def d(x): t = dkey(x); return f'{t[0]:04d}.{t[1]:02d}.{t[2]:02d}' if t[0] else ''
    out = []
    for n in NOTICES:
        out.append({'k': f'n:{n["id"]}', 'kind': '공지', 'title': n['title'], 'date': d(n), 'href': f'notice-{n["id"]}.html'})
    for it in FEED_ITEMS:
        out.append({'k': f'e:{it["id"]}', 'kind': '행사', 'title': it['title'], 'date': d({'date': it.get('posted') or it.get('start')}), 'href': ev_href(it)})
    for it in PRESS_ALL:
        u = it.get('src') == 'unn'
        out.append({'k': f'p:{it["id"]}', 'kind': ('언론 보도' if u else '보도자료'), 'title': it['title'], 'date': d(it), 'href': pr_href(it), **({'ext': 1} if u else {})})
    for x in INS_POSTS:
        out.append({'k': f'i:{x["id"]}', 'kind': '인사이트', 'title': x['title'], 'date': d(x), 'href': f'insight-{x["id"]}.html'})
    for v in VIDEOS_KELI:
        a = v.get('age_days'); vd = (today - _dt.timedelta(days=int(a))).strftime('%Y.%m.%d') if isinstance(a, (int, float)) else ''
        out.append({'k': f'v:{v["id"]}', 'kind': '영상', 'title': v['title'], 'date': vd, 'href': v.get('url') or 'videos.html', 'ext': 1})
    out = [x for x in out if x['date']]
    out.sort(key=lambda x: x['date'], reverse=True)
    json.dump({'built': BUILD, 'items': out[:30]}, open(os.path.join(OUT, 'assets', 'feed.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def write_app_files():
    man = {'id': '/', 'name': 'KELI 플랫폼 · 한림대학교', 'short_name': 'KELI', 'lang': 'ko', 'dir': 'ltr',
           'description': '한림대학교가 수업에서 검증한 AI 교육 서비스 HAI Ecosystems를 대학·기관과 함께 쓰는 고등교육 AI 공유 플랫폼',
           'start_url': '/?app=1', 'scope': '/', 'display': 'standalone', 'display_override': ['standalone', 'minimal-ui'], 'orientation': 'any',
           'background_color': '#ffffff', 'theme_color': '#ffffff', 'categories': ['education', 'productivity'],
           'icons': [{'src': 'assets/img/app/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
                     {'src': 'assets/img/app/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                     {'src': 'assets/img/app/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
           'shortcuts': [{'name': n, 'url': '/' + u, 'icons': [{'src': 'assets/img/app/icon-192.png', 'sizes': '192x192'}]} for n, u in APP_SHORTCUTS]}
    json.dump(man, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    core = ['/', '/offline.html', '/services.html', '/experience.html', '/news.html', '/app.html',
            f'/assets/site.css?v={CSS_V}', f'/assets/site.js?v={JS_V}', '/assets/img/keli-logo.png', '/assets/img/app/icon-192.png']
    sw = r'''/* KELI 앱 서비스 워커 — gen/gen2.py 가 배포마다 새로 쓴다 (2026-12-11)
   화면(HTML)·자료(JSON): 인터넷 먼저, 안 되면 저장본 → 그래도 없으면 오프라인 안내
   그림·글꼴·CSS·JS: 저장본 먼저 보여 주고 뒤에서 새로 받아 둠 */
const V = 'keli-__BUILD__';
const CORE = __CORE__;
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => null)))).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('keli-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
const SKIP = /\/(admin\.html|api\/|cert\/)/;
async function trim(c, max) { const ks = await c.keys(); for (let i = 0; i < ks.length - max; i++) await c.delete(ks[i]); }
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || SKIP.test(u.pathname)) return;
  const page = r.mode === 'navigate';
  if (page || u.pathname.endsWith('.json') || u.pathname.endsWith('build.txt')) {
    e.respondWith(fetch(r).then(res => { if (res.ok && !u.pathname.endsWith('build.txt')) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp).then(() => trim(c, 400))); } return res; })
      .catch(() => caches.match(r, { ignoreSearch: page }).then(m => m || (page ? caches.match('/offline.html') : Response.error()))));
    return;
  }
  e.respondWith(caches.match(r).then(m => {
    const net = fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); } return res; }).catch(() => m || Response.error());
    return m || net;
  }));
});
'''.replace('__BUILD__', BUILD).replace('__CORE__', json.dumps(core))
    open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
    body = '''<section class="hero" style="padding-top:72px;padding-bottom:72px"><div class="wrap">
<img class="app-hero-ic" src="assets/img/app/icon-192.png" alt="" width="112" height="112">
<span class="eyebrow">오프라인</span><h1>인터넷에 연결되어 있지 않습니다.</h1>
<p class="lead">이 화면은 아직 저장되지 않았습니다. 연결되면 다시 시도해 주세요. 한 번 열어 본 화면은 연결이 없어도 열립니다.</p>
<div class="chips" style="justify-content:center;margin-top:20px"><button type="button" class="btn" onclick="location.reload()">다시 시도</button><a class="btn ghost" href="index.html">홈으로</a></div>
</div></section>'''
    open(os.path.join(OUT, 'offline.html'), 'w', encoding='utf-8').write(nb(doc('offline.html', 'KELI · 오프라인', body)))

def page_privacy():
    """개인정보처리방침 — 새 플랫폼이 실제로 받는 것(도입·참여 문의 양식)만 담는다. 회원가입·로그인 없음."""
    T = '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>구분</th><th>수집 항목</th><th>목적</th><th>보유 기간</th></tr></thead><tbody>'
    T += '<tr><td>도입·참여 문의(필수)</td><td>기관명, 성명, 이메일</td><td>문의 접수 확인, 회신, 서비스 도입·협의체 참여 상담</td><td rowspan="2">접수일로부터 1년 뒤 자동 파기(문의자가 삭제를 요청하면 즉시 파기)</td></tr>'
    T += '<tr><td>도입·참여 문의(선택)</td><td>연락처, 관심 서비스, 적용 교과목, 문의 내용</td><td>상담 내용 파악과 회신</td></tr>'
    T += '<tr><td>자동 생성 정보</td><td>문의를 보낸 화면 주소, 기기 종류, 접속 국가</td><td>스팸·악용 방지, 문의 경로 파악</td><td>문의 기록과 함께 파기</td></tr></tbody></table></div>'
    U = '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>수탁자</th><th>위탁 업무</th></tr></thead><tbody>'
    U += '<tr><td>FormSubmit (formsubmit.co)</td><td>문의 내용을 사무국 메일(contact@keliedu.org)로 전달, 접수 확인 메일 발송</td></tr>'
    U += '<tr><td>Cloudflare, Inc.</td><td>문의 기록 보관 서버(관리자 문의함), 방문 통계 집계</td></tr>'
    U += '<tr><td>GitHub, Inc.</td><td>사이트 게시(개인정보는 저장하지 않음)</td></tr></tbody></table></div>'
    body = crumb((None, '개인정보처리방침')) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap narrow" style="max-width:900px"><span class="eyebrow">Privacy Policy</span><h1 style="font-size:clamp(28px,4vw,40px)">개인정보처리방침</h1><p class="lead">한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터)은 KELI 플랫폼(keli-aied.org)에서 필요한 최소한의 개인정보만 받고, 「개인정보 보호법」에 따라 안전하게 처리합니다.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow"><article class="art">
<div class="art-sum"><span class="k">한눈에 보기</span><ul class="art-ul">
<li>회원가입·로그인 없이 이용합니다 — 개인정보는 도입·참여 문의를 보낼 때만 받습니다</li>
<li>받는 것은 기관명·성명·이메일(필수)과 연락처·문의 내용(선택)이며, 문의 회신에만 씁니다</li>
<li>문의 기록은 1년 뒤 자동으로 지우고, 방문 통계는 쿠키 없이 개인을 알아볼 수 없는 방식으로 셉니다</li></ul></div>
<h2 class="art-h">1. 처리하는 개인정보와 목적·보유 기간</h2>{T}
<p>문의 양식의 "개인정보 수집·이용 동의"에 체크한 경우에만 접수하며, 동의하지 않으면 문의를 보낼 수 없습니다. 이 경우 contact@keliedu.org로 직접 메일을 보내 문의하실 수 있습니다.</p>
<h2 class="art-h">2. 개인정보의 제3자 제공</h2><p>KELI 사무국은 문의자의 개인정보를 제3자에게 제공하지 않습니다. 다만 법령에 따라 요구되는 경우는 예외로 합니다.</p>
<h2 class="art-h">3. 개인정보 처리의 위탁</h2><p>원활한 문의 접수와 회신을 위해 아래와 같이 처리 업무를 위탁합니다. 수탁자의 서버는 국외(미국 등)에 있을 수 있으며, 문의를 보내는 시점에 암호화된 통신(HTTPS)으로 전송됩니다.</p>{U}
<h2 class="art-h">4. 개인정보의 파기</h2><ul class="art-ul"><li>보유 기간(접수일로부터 1년)이 지난 문의 기록은 관리자 서버에서 자동으로 지웁니다.</li><li>문의자가 삭제를 요청하거나 처리 목적이 끝난 문의는 사무국이 관리자 문의함에서 바로 지웁니다.</li><li>사무국 메일함에 전달된 문의 메일도 같은 기준으로 지웁니다.</li></ul>
<h2 class="art-h">5. 방문 통계와 쿠키</h2><ul class="art-ul"><li>KELI 플랫폼은 쿠키를 쓰지 않습니다.</li><li>어떤 페이지를, 어디서 와서(유입 경로), 어떤 기기로 봤는지만 집계합니다. IP 주소는 저장하지 않고, 날마다 바뀌는 해시값으로 방문자 수만 셉니다. 이 값으로는 개인을 알아볼 수 없습니다.</li><li>통계 기록은 400일 뒤 자동으로 지웁니다. 브라우저의 "추적 안 함(Do Not Track)"을 켜면 집계하지 않습니다.</li><li>챗봇(이음이·이루미)에 입력한 질문은 답변을 만드는 데에만 쓰고 저장하지 않습니다. 언어 설정만 이용자 브라우저에 남습니다.</li></ul>
<h2 class="art-h">6. 정보주체의 권리와 행사 방법</h2><p>문의자는 언제든지 자신의 개인정보 열람·정정·삭제·처리정지를 요구할 수 있습니다. contact@keliedu.org로 접수번호(예: KELI-261111-001)와 함께 요청하시면 지체 없이 처리하고 결과를 알려 드립니다.</p>
<h2 class="art-h">7. 개인정보의 안전성 확보 조치</h2><ul class="art-ul"><li>관리자 문의함은 로그인한 사무국 담당자만 볼 수 있습니다.</li><li>모든 전송은 암호화(HTTPS)되며, 스팸 방지를 위해 같은 곳에서 1분에 5번까지만 접수합니다.</li></ul>
<h2 class="art-h">8. 개인정보 보호 담당</h2><dl class="art-kv"><dt>담당 부서</dt><dd>한림대학교 KELI 사무국(AI교육혁신원 AI교육확산센터)</dd><dt>연락처</dt><dd>+82 033-248-3246, 3242, 3044 / contact@keliedu.org</dd><dt>개인정보 보호책임자</dt><dd>한림대학교 개인정보 보호책임자(한림대학교 개인정보처리방침에 따름)</dd></dl>
<p>개인정보 침해에 대한 신고·상담은 개인정보침해신고센터(privacy.kisa.or.kr, 국번 없이 118), 개인정보분쟁조정위원회(www.kopico.go.kr, 1833-6972), 대검찰청(www.spo.go.kr, 1301), 경찰청(ecrm.police.go.kr, 182)에 하실 수 있습니다.</p>
<h2 class="art-h">9. 처리방침의 변경</h2><p>이 처리방침은 2026년 11월 12일부터 적용합니다. 내용이 바뀌면 시행 7일 전에 이 화면과 공지사항으로 알립니다.</p>
</article></div></section>
'''
    write('privacy.html', '개인정보처리방침 · KELI', body, desc='한림대학교 KELI 플랫폼 개인정보처리방침 — 도입·참여 문의 양식으로 받는 개인정보의 항목, 목적, 보유 기간, 위탁, 파기, 방문 통계 방식.')

def page_policy(fname, title, en):
    body = crumb((None, title)) + f'''
<section class="hero" style="padding-top:48px;padding-bottom:32px"><div class="wrap"><span class="eyebrow">{en}</span><h1>{title}.</h1></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow"><div class="card"><p>현행 keliedu.org/keli에 게시된 {title} 원문을 그대로 이관합니다. 도입 문의·행사 참가·뉴스레터 구독 폼으로 수집하는 항목(기관명·성명·이메일·연락처)과 보존 기간을 반영해 개정합니다.</p><p class="note">원문 확정 전 임시 안내입니다. 문의: {EMAIL}</p></div></div></section>
'''
    write(fname, f'{title} · KELI', body)

# ------------------------------------------------------------------ 실행
def main():
    # OUT은 git 저장소. 루트의 *.html만 지우고 다시 만들며, assets/·media/·content/·cert/ 등은 보존한다.
    for f in os.listdir(OUT):
        if f.endswith('.html'): os.remove(os.path.join(OUT, f))
    os.makedirs(os.path.join(OUT, 'assets', 'img', 'services'), exist_ok=True)
    write_stats_files()
    open(os.path.join(OUT, 'assets', 'site.css'), 'w', encoding='utf-8').write(CSS)
    open(os.path.join(OUT, 'assets', 'site.js'), 'w', encoding='utf-8').write(JS + '\n' + open(os.path.join(BASE, 'gen', 'chat.js'), encoding='utf-8').read() + '\n' + open(os.path.join(BASE, 'gen', 'track.js'), encoding='utf-8').read())
    shutil.copy(os.path.join(BASE, 'gen', 'admin.js'), os.path.join(OUT, 'assets', 'admin.js'))
    shutil.copy(os.path.join(BASE, 'gen', 'templates.js'), os.path.join(OUT, 'assets', 'templates.js'))
    if os.path.isdir(IMG_SRC):   # 서비스 화면 이미지 원본이 있는 작업 환경에서만 복사(저장소에는 이미 들어 있음)
        for s in SERVICES:
            if s['img']:
                src = os.path.join(IMG_SRC, 'services' if s['img'].endswith('.jpg') else '', s['img'])
                if os.path.exists(src): shutil.copy(src, os.path.join(OUT, 'assets', 'img', 'services', s['img']))
    _leaf = '/mnt/user-data/attachments/b9bbc33e-fd1f-5ee5-a71b-6bf5eaebf405/74220322-image.png'
    if os.path.exists(_leaf):
        from PIL import Image
        im = Image.open(_leaf).convert('RGB')
        im.thumbnail((1600, 1600)); im.save(os.path.join(OUT, 'assets', 'img', 'keli-leaflet.jpg'), quality=82, optimize=True)
    elif not os.path.exists(os.path.join(OUT, 'assets', 'img', 'keli-leaflet.jpg')):
        print('warning: assets/img/keli-leaflet.jpg missing')

    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(nb(doc('index.html', 'KELI 플랫폼', page_index())))
    if not os.environ.get('CI'):
        open(os.path.join(OUT, 'index.artifact.html'), 'w', encoding='utf-8').write(nb(doc('index.html', 'KELI 플랫폼', page_index(), skeleton=False)))
    page_about(); page_services()
    for s in SERVICES: page_service(s)
    page_curriculum(); page_join(); page_archive(); page_news_hub(); page_notice(); page_events()
    for it in FEED_ITEMS: page_feed_event(it)
    for it in PRESS_ITEMS: page_press(it)
    page_videos(); page_insight(); page_demos(); page_experience()   # 구 플랫폼 백업(old-keli)은 사이트에 싣지 않고 별도 보관(2026-11-12 유은님 지시)
    page_newsletter(); page_search(); page_en(); build_kb()
    page_privacy()
    page_admin(); page_app(); write_app_files(); write_feed()
    open(os.path.join(OUT, 'assets', 'build.txt'), 'w').write(BUILD)
    n = write_sitemap()
    # 글로컬대학30 AI 튜터 분석 보고서: 아카이브에서 인사이트로 옮김(2026-12-27 유은님 지시). 옛 주소는 새 글로 바로 넘긴다
    _moved = {'glocal': 'insight-glocal.html', 'amx5uv27o': 'insight-glocal-202611.html', 'o126': 'insight-glocal-202610.html', 'o114': 'insight-glocal-202609.html',
              'o115': 'insight-glocal-202608.html', 'o78': 'insight-glocal-202606.html', 'o116': 'insight-glocal-202607.html', 'amy0t6ths': 'insight-glocal-202612.html'}
    for _o, _n in _moved.items():
        open(os.path.join(OUT, f'archive-{_o}.html'), 'w', encoding='utf-8').write(
            f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>인사이트로 옮겼습니다 · KELI</title>'
            f'<link rel="canonical" href="{_n}"><meta http-equiv="refresh" content="0; url={_n}"></head><body><p><a href="{_n}">인사이트로 옮겼습니다. 여기를 누르세요.</a></p></body></html>')
    # 우리가 개발하지 않은 외부 서비스(HAI-GPT·SmartLEAD·LXP)는 목록에서 뺌(2026-12-29 유은님 지시). 옛 서비스 주소는 서비스 목록으로 넘긴다
    for _sl in ('hai-gpt', 'smartlead', 'lxp'):
        if not any(x['slug'] == _sl for x in SERVICES):
            open(os.path.join(OUT, f'service-{_sl}.html'), 'w', encoding='utf-8').write(
                '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>AI 서비스 · KELI</title>'
                '<link rel="canonical" href="services.html"><meta http-equiv="refresh" content="0; url=services.html"></head><body><p><a href="services.html">AI 서비스 목록으로 이동합니다.</a></p></body></html>')
    print('pages', len([f for f in os.listdir(OUT) if f.endswith('.html')]), 'sitemap urls', n)

if __name__ == '__main__':
    main()
