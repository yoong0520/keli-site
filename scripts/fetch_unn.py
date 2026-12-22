#!/usr/bin/env python3
"""한국대학신문(news.unn.net)과 교수신문(www.kyosu.net)에서 '한림대 KELI' · '한림대 켈리' 로 검색한 기사를 모아 assets/unn.live.json 에 기록한다.
- 교수신문 기사는 id 앞에 k 를 붙이고(k213256) source 를 '교수신문'으로 적는다 (2026-12-04 유은님 지시).

- 검색 결과(요약형 목록)에서 제목 · 요약(리드) · 날짜 · 기자 · 분류 · 썸네일을 읽는다 (POST /news/articleList.html).
- 검색은 본문까지 찾아 주기 때문에, 제목이나 요약에 KELI 또는 켈리가 들어간 기사만 남긴다(사무국이 숨기기로 추가 조정).
- 기사 본문은 신문사 저작물이므로 가져오지 않는다. 사이트에는 제목 · 요약 · 사진 1장 · 출처(기자명)만 보여 주고 원문으로 연결한다.
- 대표 사진은 기사 페이지의 첫 사진을 media/unn/<idxno>.jpg 로 내려받고, 없으면 목록 썸네일을 쓴다.
- 실패하면 기존 파일을 그대로 둔다(배포는 계속 진행).
"""
import json, re, sys, os, html, datetime, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from media import localize

BASE = 'https://news.unn.net'
LIST = BASE + '/news/articleList.html'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'unn.live.json')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36', 'Accept-Language': 'ko', 'Referer': BASE + '/'}
from press_terms import TERMS, relevant, in_period   # 모든 출처 공통 검색어(scripts/press_terms.py)

import time
def _retry(fn, tries=4):
    for i in range(tries):
        try:
            return fn()
        except Exception as e:
            if i == tries - 1:
                raise
            time.sleep(2 + 3 * i)

def post(url, data):
    def go():
        req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), headers=dict(UA, **{'Content-Type': 'application/x-www-form-urlencoded'}))
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.read().decode('utf-8', 'ignore')
    return _retry(go)

def get(url):
    def go():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
            return r.read().decode('utf-8', 'ignore')
    return _retry(go)

def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def parse_list(h):
    out = []
    for li in re.findall(r'<li class="clearfix">(.*?)</li>', h, flags=re.S):
        m = re.search(r'<h4 class="titles"><a href="/news/articleView\.html\?idxno=(\d+)"[^>]*>(.*?)</a>', li, flags=re.S)
        if not m:
            continue
        lead = re.search(r'<p class="lead[^"]*">(.*?)</p>', li, flags=re.S)
        by = [text(x) for x in re.findall(r'<em>(.*?)</em>', li, flags=re.S)]
        th = re.search(r'<img src="([^"]+)"', li)
        date = ''
        for b in by:
            d = re.match(r'(\d{4})\.(\d{2})\.(\d{2})', b)
            if d:
                date = f'{d.group(1)}.{d.group(2)}.{d.group(3)}'
        out.append({'id': m.group(1), 'title': text(m.group(2)), 'summary': text(lead.group(1)) if lead else '', 'category': by[0] if by else '',
                    'reporter': by[1] if len(by) > 1 else '', 'date': date, 'url': f'{BASE}/news/articleView.html?idxno={m.group(1)}', 'thumb_small': th.group(1) if th else ''})
    return out

def total_of(h):
    m = re.search(r'total=(\d+)', h)
    return int(m.group(1)) if m else 0

# ------------------------------------------------------------------ 교수신문(www.kyosu.net) — 같은 엔디소프트 기사 시스템
KYOSU = 'https://www.kyosu.net'
KY_UA = dict(UA, Referer=KYOSU + '/')
KY_TERMS = TERMS   # 공통 검색어 전체(2026-12-23). 교수신문은 낱말 하나(KELI·켈리)로 찾아야 잘 나온다(2026-12-04)
KY_KEEP = re.compile(r'KELI', re.I)
KY_KEEP2 = re.compile(r'(?<![가-힣])켈리.{0,40}(한림|AI|교육|대학|플랫폼|얼라이언스)|(한림|AI|교육|대학|플랫폼|얼라이언스).{0,40}(?<![가-힣])켈리', re.S)   # '케켈리제' 같은 인명은 뺀다

def _meta(h, prop):
    m = re.search(r'<meta[^>]+(?:property|name)="' + re.escape(prop) + r'"[^>]+content="([^"]*)"', h) or re.search(r'<meta[^>]+content="([^"]*)"[^>]+(?:property|name)="' + re.escape(prop) + r'"', h)
    return html.unescape(m.group(1)).strip() if m else ''

import http.cookiejar
_KY_OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
_KY_WARM = []
_KY_OK = []
def _get_ky(url, data=None, referer=None):
    if not _KY_WARM:   # 교수신문 검색은 첫 화면에서 받은 쿠키가 있어야 결과를 준다
        _KY_WARM.append(1)
        try:
            _KY_OPENER.open(urllib.request.Request(KYOSU + '/', headers=dict(KY_UA, Accept='text/html,application/xhtml+xml')), timeout=40).read()
        except Exception as e:
            print('kyosu warm-up failed', e, file=sys.stderr)
    def go():
        body = urllib.parse.urlencode(data).encode() if data else None
        hd = dict(KY_UA, Accept='text/html,application/xhtml+xml', **({'Content-Type': 'application/x-www-form-urlencoded'} if data else {}))
        if referer:
            hd['Referer'] = referer
        with _KY_OPENER.open(urllib.request.Request(url, data=body, headers=hd), timeout=40) as r:
            return r.read().decode('utf-8', 'ignore')
    return _retry(go)

def _ky_search(term, page):
    """검색 결과 쪽. 몇 가지 방식으로 시도하고, 결과 수('총 N건')가 전체 기사 수보다 작은 쪽을 쓴다"""
    lst = KYOSU + '/news/articleList.html'
    tries = [('post', lst, {'sc_area': 'A', 'view_type': 'sm', 'sc_word': term, 'page': page}),   # 2026-12-04 확인: 쿠키 + POST 일 때만 검색 결과가 나옴
             ('get', lst + '?' + urllib.parse.urlencode({'sc_area': 'A', 'view_type': 'sm', 'sc_word': term, 'page': page}), None)]
    first = None
    for name, url, extra in tries:
        try:
            h = _get_ky(url, data=extra if name == 'post' else None, referer=lst if name != 'get' else None)
        except Exception as e:
            print('kyosu try', name, 'failed', e, file=sys.stderr); continue
        tot = re.search(r'총\s*([\d,]+)\s*건', text(h))
        n = int(tot.group(1).replace(',', '')) if tot else -1
        print('kyosu search', name, term, page, 'total', n, file=sys.stderr)
        if 0 <= n < 100000:
            return h
        first = first or h
    return None

def fetch_kyosu():
    ids = []
    for term in KY_TERMS:
        for page in range(1, 6):
            h = _ky_search(term, page)
            if h is None:
                break
            _KY_OK.append(1)
            i = h.find('section-list'); j = h.find('pagination', i if i > 0 else 0)
            part = h[i:j] if i > 0 and j > i else h
            got = [x for x in dict.fromkeys(re.findall(r'articleView\.html\?idxno=(\d+)', part)) if x not in ids]
            ids += got
            if len(got) < 10:   # 마지막 쪽
                break
    if not ids and not _KY_OK:
        raise RuntimeError('kyosu search not reachable')
    items, skip = [], set()
    old = _old()
    known = {x['id']: x for x in old.get('items', []) if x.get('source') == '교수신문'}
    old_skip = set(old.get('kyosu_skip', [])) if old.get('terms_ver') == 2 else set()   # 검색어·판정이 바뀌면(2026-12-23) 예전에 뺀 기사도 다시 본다
    for idx in ids[:120]:
        if 'k' + idx in known:   # 이미 가져온 기사는 다시 열지 않는다(사진 파일이 없으면 다시 받는다)
            it = known['k' + idx]
            if it.get('photo_remote') and not (it.get('thumb') and os.path.exists(os.path.join(os.path.dirname(OUT), '..', it['thumb']))):
                it['thumb'] = localize(it['photo_remote'], 'unn', it['id'], referer=KYOSU + '/') or ''
            items.append(it); continue
        if idx in old_skip:     # 관계없다고 본 기사도 다시 열지 않는다
            skip.add(idx); continue
        url = f'{KYOSU}/news/articleView.html?idxno={idx}'
        try:
            a = _get_ky(url)
        except Exception as e:
            print('kyosu article fetch failed', url, e, file=sys.stderr); continue
        title = re.sub(r'\s*[-|<]\s*교수신문\s*$', '', _meta(a, 'og:title')).strip()
        desc = _meta(a, 'og:description') or _meta(a, 'description')
        hay = title + ' ' + desc
        if not title or not relevant(hay):
            skip.add(idx)
            continue
        d = re.search(r'(\d{4})-(\d{2})-(\d{2})', _meta(a, 'article:published_time'))
        if not d:
            d = re.search(r'(\d{4})\.(\d{2})\.(\d{2})', text(a[a.find('<article'):][:20000]) if '<article' in a else '')
        if not d:
            continue
        rep = _meta(a, 'dable:author') or _meta(a, 'author')
        sec = _meta(a, 'article:section')
        photo = _meta(a, 'og:image')
        if 'logo' in photo.lower():
            photo = ''
        it = {'id': 'k' + idx, 'title': text(title), 'summary': text(desc), 'category': sec, 'reporter': rep if rep and rep != '교수신문' else '',
              'date': f'{d.group(1)}.{d.group(2)}.{d.group(3)}', 'url': url, 'source': '교수신문', 'term': 'KELI · 켈리', 'photo_remote': photo}
        it['thumb'] = (localize(photo, 'unn', it['id'], referer=KYOSU + '/') if photo else None) or ''
        it['summary'] = (it['summary'][:180] + '…') if len(it['summary']) > 180 else it['summary']
        items.append(it)
    fetch_kyosu.skip = sorted(skip)
    return items

LIVE = 'https://keli-aied.org/assets/unn.live.json'
_OLD = []
def _old():
    """지난번 결과: 지금 사이트에 올라가 있는 파일을 먼저, 안 되면 저장소의 파일을 쓴다(신문사가 접속을 막아도 기사가 사라지지 않게)"""
    if not _OLD:
        d = None
        try:
            with urllib.request.urlopen(urllib.request.Request(LIVE, headers={'User-Agent': 'KELI-site fetcher'}), timeout=30) as r:
                d = json.loads(r.read().decode('utf-8'))
        except Exception as e:
            print('live unn.live.json not reachable:', e, file=sys.stderr)
        if not d or not d.get('items'):
            try:
                d = json.load(open(OUT, encoding='utf-8'))
            except Exception:
                d = {}
        _OLD.append(d)
    return _OLD[0]

def _previous(src):
    return [x for x in _old().get('items', []) if (x.get('source') or '한국대학신문') == src]

def main():
    try:
        ky = fetch_kyosu()
        print('kyosu ok', len(ky), [(i['date'], i['title'][:40]) for i in ky])
    except Exception as e:
        print('kyosu fetch failed, keeping previous kyosu items:', e, file=sys.stderr)
        ky = _previous('교수신문')
        fetch_kyosu.skip = _old().get('kyosu_skip', [])
    try:
        main_unn(ky)
    except Exception as e:
        print('fetch failed, keeping previous file:', e, file=sys.stderr)
        sys.exit(0)

def main_unn(ky):
    try:
        seen, items = set(), []
        for term in TERMS:
            page = 1
            while page <= 10:
                h = post(LIST, {'sc_area': 'A', 'view_type': 'sm', 'sc_word': term, 'page': page})
                got = parse_list(h)
                if not got:
                    break
                for it in got:
                    if it['id'] in seen:
                        continue
                    seen.add(it['id'])
                    if relevant(it['title'] + ' ' + it['summary']):
                        it['term'] = term
                        items.append(it)
                if page * 20 >= total_of(h):
                    break
                page += 1
        if not items:
            raise RuntimeError('no articles found')
    except Exception as e:
        print('unn fetch failed, keeping previous unn items:', e, file=sys.stderr)
        items = None
    if items is None:
        items = _previous('한국대학신문')
        if not items and not ky:
            raise RuntimeError('no articles from either source')
    else:
        for it in items:
            photo = ''
            try:
                a = get(it['url'])
                m = re.search(r'<img[^>]+src="(https://cdn\.news\.unn\.net/news/photo/[^"]+)"', a)
                if m:
                    photo = m.group(1)
                cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', a, flags=re.S)
                if cap:
                    it['caption'] = text(cap.group(1))[:200]
            except Exception as e:
                print('article fetch failed', it['url'], e, file=sys.stderr)
            it['photo_remote'] = photo or it['thumb_small']
            it['thumb'] = (localize(it['photo_remote'], 'unn', it['id'], referer=BASE + '/') if it['photo_remote'] else None) or ''
            if not it['thumb'] and it['thumb_small'] and it['thumb_small'] != it['photo_remote']:   # 큰 사진이 안 되면 목록 썸네일
                it['thumb'] = localize(it['thumb_small'], 'unn', it['id'], referer=BASE + '/') or ''
            it['summary'] = (it['summary'][:180] + '…') if len(it['summary']) > 180 else it['summary']
            it['source'] = '한국대학신문'
    items = [x for x in items + ky if in_period(x.get('date'))]   # 2025년 이전 기사(다른 뜻의 '켈리')는 뺌
    items.sort(key=lambda x: x['date'], reverse=True)
    kst = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    data = {'source': LIST + ' · ' + KYOSU + '/news/articleList.html', 'filter': '한국대학신문·교수신문에서 검색어 ' + ' · '.join(TERMS) + ' 결과 중 제목이나 요약에 KELI 관련어가 든 기사', 'fetched_at': kst.strftime('%Y. %m. %d.').replace(' 0', ' '),
            'fetched_iso': kst.isoformat(timespec='minutes'), 'count': len(items), 'items': items,
            'kyosu_skip': getattr(fetch_kyosu, 'skip', []), 'terms_ver': 2}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('ok', len(items), [(i.get('source'), i['date'], i['title'][:40]) for i in items])

if __name__ == '__main__':
    main()
