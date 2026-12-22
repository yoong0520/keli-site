#!/usr/bin/env python3
"""AI에듀테크센터 데모 영상 구글드라이브 폴더 → assets/drive_demos.live.json

- 이주성 부장님(AI에듀테크센터)이 2026. 12. 21. 알려 주신 폴더(content/demo_drive.json 의 folder)를 매일 읽는다.
  서비스 폴더 아래 '..._데모_영상' 폴더에 서비스 개발이 끝날 때마다 새 영상이 올라온다.
- 폴더가 '링크가 있는 모든 사용자 보기'로 공유되어 있으면 embeddedfolderview 로 하위 폴더까지 훑어 mp4 를 모두 찾는다.
  읽을 수 없으면 content/demo_drive.json 의 files 목록을 쓴다.
- 파일마다 /preview 가 로그인 없이 열리는지(HTTP 200) 확인하고, 열리는 영상만 사이트에 싣는다.
  (공유가 안 된 영상을 실으면 방문자에게 '액세스 권한 필요' 화면이 뜨므로)
- 'old' 로 시작하는 폴더(예: old_20261221_한글화면)는 지난 판이라 건너뛴다.
- 실패해도 배포는 계속한다.
"""
import json, os, re, sys, datetime, html, urllib.request, urllib.error

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONF = os.path.join(ROOT, 'content', 'demo_drive.json')
OUT = os.path.join(ROOT, 'assets', 'drive_demos.live.json')
UA = {'User-Agent': 'Mozilla/5.0 (KELI-site demo fetcher; +https://keli-aied.org/)'}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read().decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e:
        return e.code, ''

def list_folder(fid, path='', depth=0, seen=None):
    """공개 폴더의 하위 항목(폴더는 다시 훑음). 못 읽으면 None."""
    seen = seen if seen is not None else set()
    if fid in seen or depth > 6: return []
    seen.add(fid)
    st, body = get(f'https://drive.google.com/embeddedfolderview?id={fid}#list')
    if st != 200 or 'flip-entry' not in body: return None
    out = []
    for m in re.finditer(r'<div class="flip-entry" id="entry-([A-Za-z0-9_-]+)".*?<a href="([^"]+)".*?<div class="flip-entry-title">([^<]*)</div>', body, re.S):
        cid, href, title = m.group(1), html.unescape(m.group(2)), html.unescape(m.group(3)).strip()
        if '/folders/' in href:
            if title.lower().startswith('old'): continue
            sub = list_folder(cid, f'{path}/{title}'.strip('/'), depth + 1, seen)
            out += sub or []
        elif title.lower().endswith(('.mp4', '.mov', '.m4v', '.webm')):
            out.append({'id': cid, 'name': title, 'path': path})
    return out

def parse(name):
    """'HAI-Coder_데모_4분_KR.mp4' → 서비스 HAI-Coder, 언어 KR, 길이 표시 '4분'"""
    stem = re.sub(r'\.[A-Za-z0-9]+$', '', name)
    parts = stem.split('_')
    lang = 'EN' if parts[-1].upper() == 'EN' else 'KR'
    svc = parts[0]
    kind = '4분' if '4분' in parts else ('요점' if '요점' in parts else '')
    return svc, lang, kind

def main():
    conf = json.load(open(CONF, encoding='utf-8'))
    files = list_folder(conf['folder'])
    source = 'folder'
    if files is None:
        files, source = conf.get('files', []), 'list'
    items, common, private = {}, [], 0
    for f in files:
        st, _ = get(f'https://drive.google.com/file/d/{f["id"]}/preview')
        if st != 200:
            private += 1; continue
        svc, lang, kind = parse(f['name'])
        v = {'id': f['id'], 'name': f['name'], 'lang': lang, 'kind': kind,
             'embed': f'https://drive.google.com/file/d/{f["id"]}/preview',
             'thumb': f'https://drive.google.com/thumbnail?id={f["id"]}&sz=w1280'}
        if 'common' in f.get('path', '').lower().split('/'):
            common.append(v); continue
        if not svc.upper().startswith('HAI'):   # 서비스 데모가 아닌 영상(예: KELI 포털 사용자 매뉴얼)은 싣지 않는다
            continue
        up = f['name'].upper()
        v['who'] = '교수용' if 'PROF' in up else ('학생용' if 'STU' in up else '')
        items.setdefault(svc, []).append(v)
    rank = {'4분': 0, '요점': 1, '': 2}
    out = []
    for svc, vs in sorted(items.items()):
        vs.sort(key=lambda v: (rank.get(v['kind'], 3), v['lang'] != 'KR'))
        best = [v for v in vs if v['kind'] == vs[0]['kind']]   # 같은 서비스에 4분짜리와 짧은 판이 함께 있으면 4분짜리(KR·EN)만
        out.append({'service': svc, 'videos': best})
    data = {'source': f'https://drive.google.com/drive/folders/{conf["folder"]}', 'read_from': source,
            'fetched_at': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y. %-m. %-d.'),
            'not_shared': private, 'common': common, 'items': out}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'데모 영상 폴더({source}): 서비스 {len(out)}개, 공통 {len(common)}건 사용 · 공유 안 된 영상 {private}건 건너뜀')

if __name__ == '__main__':
    try: main()
    except Exception as e:
        print('drive demos 실패(기존 파일 유지):', e)
