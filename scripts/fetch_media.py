#!/usr/bin/env python3
"""주요 언론(조선·동아·중앙 등)에서 「한림대 KELI」·「한림대 켈리」를 다룬 기사 → assets/media.live.json (2026-12-21 유은님 지시)

- 새 기사 찾기: 네이버 뉴스 검색 API(공식 API, https://developers.naver.com/docs/serviceapi/search/news/news.md).
  저장소 Secrets 에 NAVER_CLIENT_ID · NAVER_CLIENT_SECRET 이 있을 때만 쓴다. 없으면 건너뛴다.
- 기사 원문 주소(originallink)의 도메인이 content/press_media.json 의 outlets 에 있는 언론사만 남긴다
  (한국대학신문·교수신문은 fetch_unn.py, 한림대 보도자료는 fetch_press.py 가 따로 가져온다).
- 제목이나 요약에 KELI 또는 켈리가 있고, 한림이 함께 있는 기사만 남긴다.
- 사무국이 content/press_media.json items 에 넣은 기사, 지난번에 찾은 기사(사이트에 올라간 media.live.json)는 그대로 이어 간다.
- 기사 페이지의 og 메타(제목·요약·사진·날짜)를 읽어 채운다. 본문은 가져오지 않는다. 사진은 media/press_media/ 에 내려받는다.
- 실패해도 기존 파일을 그대로 두고 배포는 계속한다.
"""
import json, os, re, sys, html, hashlib, datetime, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from media import localize

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONF = os.path.join(ROOT, 'content', 'press_media.json')
OUT = os.path.join(ROOT, 'assets', 'media.live.json')
LIVE = 'https://keli-aied.org/assets/media.live.json'
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36', 'Accept-Language': 'ko'}
from press_terms import TERMS, relevant   # 모든 출처 공통 검색어(scripts/press_terms.py)

def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def outlet_of(url, outlets):
    host = urllib.parse.urlparse(url).netloc.lower()
    for dom, name in outlets.items():
        if host == dom or host.endswith('.' + dom): return name
    return ''

def item_id(url):
    return 'x' + hashlib.md5(url.encode()).hexdigest()[:10]   # 'm'으로 시작하면 사무국 글로 여겨 지문에서 빠지므로 x

def naver(term, cid, sec):
    q = urllib.parse.urlencode({'query': term, 'display': 100, 'sort': 'date'})
    req = urllib.request.Request('https://openapi.naver.com/v1/search/news.json?' + q,
                                 headers={'X-Naver-Client-Id': cid, 'X-Naver-Client-Secret': sec})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8')).get('items', [])

def meta(h, prop):
    for pat in (rf'<meta[^>]+(?:property|name)=["\']{re.escape(prop)}["\'][^>]*content=["\']([^"\']*)',
                rf'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:property|name)=["\']{re.escape(prop)}["\']'):
        m = re.search(pat, h, re.I)
        if m: return html.unescape(m.group(1)).strip()
    return ''

def page_meta(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            raw = r.read(3_000_000)
            cs = (r.headers.get_content_charset() or '').lower()
        h = raw.decode(cs or 'utf-8', 'ignore')
        if not cs and re.search(r'charset=["\']?(euc-kr|ks_c_5601)', h[:3000], re.I): h = raw.decode('cp949', 'ignore')
    except Exception as e:
        print('article fetch failed', url, e, file=sys.stderr); return {}
    d = re.search(r'(\d{4})-(\d{2})-(\d{2})', meta(h, 'article:published_time') or meta(h, 'og:regDate') or '')
    title = re.sub(r'\s*[-|:]\s*[^-|:]{1,12}(일보|신문|뉴스|경제|뉴시스|뉴스1|YTN|KBS|MBC|SBS)\s*$', '', meta(h, 'og:title')).strip()
    photo = meta(h, 'og:image')
    return {'title': title, 'summary': meta(h, 'og:description'), 'photo_remote': '' if 'logo' in photo.lower() else photo,
            'date': f'{d.group(1)}.{d.group(2)}.{d.group(3)}' if d else ''}

def old_items():
    try:
        with urllib.request.urlopen(urllib.request.Request(LIVE, headers={'User-Agent': 'KELI-site fetcher'}), timeout=30) as r:
            return json.loads(r.read().decode('utf-8')).get('items', [])
    except Exception:
        try: return json.load(open(OUT, encoding='utf-8')).get('items', [])
        except Exception: return []

def main():
    conf = json.load(open(CONF, encoding='utf-8'))
    outlets = conf.get('outlets', {})
    found = {}
    try: hidden = set(json.load(open(os.path.join(ROOT, 'content', 'hidden.json'), encoding='utf-8')).get('unn', []))   # 사무국이 숨긴 기사(관련 없는 기사)는 다시 넣지 않는다
    except Exception: hidden = set()
    for it in old_items():
        if it.get('url') and item_id(it['url']) not in hidden: found[it['url']] = dict(it, keep=1)
    for it in conf.get('items', []):   # 사무국이 넣은 기사가 가장 우선
        if it.get('url'): found[it['url']] = dict(found.get(it['url'], {}), **it, manual_seed=1)
    cid, sec = os.environ.get('NAVER_CLIENT_ID', ''), os.environ.get('NAVER_CLIENT_SECRET', '')
    if cid and sec:
        for term in TERMS:
            try:
                rows = naver(term, cid, sec)
            except Exception as e:
                print('naver search failed', term, e, file=sys.stderr); continue
            for r in rows:
                url = r.get('originallink') or r.get('link') or ''
                src = outlet_of(url, outlets)
                t, s = text(r.get('title')), text(r.get('description'))
                if not src or url in found: continue
                if not (relevant(t + ' ' + s) and ('한림' in (t + ' ' + s) or re.search(r'KELI|켈리', t + ' ' + s, re.I))): continue
                try: dd = datetime.datetime.strptime(r.get('pubDate', ''), '%a, %d %b %Y %H:%M:%S %z').strftime('%Y.%m.%d')
                except Exception: dd = ''
                found[url] = {'url': url, 'source': src, 'title': t, 'summary': s, 'date': dd, 'term': term}
                print('new article:', src, dd, t[:50])
    else:
        print('NAVER_CLIENT_ID/SECRET 없음 → 새 기사 검색은 건너뛰고 등록된 기사만 씀')
    items = []
    for url, it in found.items():
        it['source'] = it.get('source') or outlet_of(url, outlets)
        if not it['source']: continue
        if not it.get('fetched'):   # 기사 페이지는 처음 한 번만 연다
            m = page_meta(url)
            for k in ('title', 'summary', 'photo_remote', 'date'):
                if m.get(k) and not (it.get('manual_seed') and k in ('title', 'date') and it.get(k)): it[k] = m[k]
            if m: it['fetched'] = 1
        if not it.get('title') or not it.get('date'): continue
        if item_id(url) in hidden: continue
        it['id'] = item_id(url)
        it['major'] = 1
        it['summary'] = (it.get('summary') or '')[:180] + ('…' if len(it.get('summary') or '') > 180 else '')
        if it.get('photo_remote') and not (it.get('thumb') and os.path.exists(os.path.join(ROOT, it['thumb']))):
            it['thumb'] = localize(it['photo_remote'], 'press_media', it['id'], referer=url) or ''
        for k in ('keep', 'manual_seed'): it.pop(k, None)
        items.append(it)
    items.sort(key=lambda x: x['date'], reverse=True)
    kst = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    data = {'source': '네이버 뉴스 검색 API + 사무국 등록(content/press_media.json)', 'filter': '주요 언론사 기사 중 제목·요약에 한림과 KELI·켈리가 함께 든 기사',
            'fetched_at': kst.strftime('%Y. %m. %d.').replace(' 0', ' '), 'count': len(items), 'items': items}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('ok', len(items), [(i['source'], i['date'], i['title'][:30]) for i in items])

if __name__ == '__main__':
    try: main()
    except Exception as e:
        print('media fetch failed, keeping previous file:', e, file=sys.stderr)
