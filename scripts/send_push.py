#!/usr/bin/env python3
"""새 글 푸시 알림(Firebase Cloud Messaging) — 배포 직전에 돈다 (2026-12-11 유은님 지시: KELI 앱 새 소식 알림)

- 방금 만든 assets/feed.json 과 지금 사이트에 올라가 있는 feed.json 을 비교해 새로 생긴 글만 알린다.
- 저장소 비밀값 FIREBASE_SERVICE_ACCOUNT(서비스 계정 JSON)가 없으면 아무것도 하지 않는다.
- 주제(topic) 'keli-news' 를 구독한 앱(앱 알림함에서 「알림 켜기」)에 보낸다. 새 글이 4건 이상이면 한 건으로 묶는다.
- 사이트에 올라간 feed.json 을 못 읽으면(첫 배포·장애) 보내지 않는다(알림 폭탄 방지).
"""
import json, os, sys, urllib.request
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = 'https://keli-aied.org/'
TOPIC = 'keli-news'

def main():
    sa = os.environ.get('FIREBASE_SERVICE_ACCOUNT', '').strip()
    if not sa:
        print('push: FIREBASE_SERVICE_ACCOUNT 없음 → 건너뜀'); return
    new = json.load(open(os.path.join(ROOT, 'assets', 'feed.json'), encoding='utf-8')).get('items', [])
    try:
        with urllib.request.urlopen(urllib.request.Request(SITE + 'assets/feed.json', headers={'User-Agent': 'KELI-site push'}), timeout=30) as r:
            live = json.loads(r.read().decode('utf-8')).get('items', [])
    except Exception as e:
        print('push: 사이트 feed.json 을 못 읽어 건너뜀', e); return
    if not live:
        print('push: 비교할 지난 목록이 없어 건너뜀'); return
    old = {x['k'] for x in live}
    fresh = [x for x in new if x['k'] not in old]
    if not fresh:
        print('push: 새 글 없음'); return
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request
    info = json.loads(sa)
    cred = service_account.Credentials.from_service_account_info(info, scopes=['https://www.googleapis.com/auth/firebase.messaging'])
    cred.refresh(Request())
    url = f'https://fcm.googleapis.com/v1/projects/{info["project_id"]}/messages:send'
    def href(x): return x['href'] if x['href'].startswith('http') else SITE + x['href']
    if len(fresh) > 3:
        msgs = [(f'KELI 새 소식 {len(fresh)}건', ' · '.join(x['title'] for x in fresh[:3]) + ' 외', SITE + '?app=1&alerts=1')]
    else:
        msgs = [(f'KELI {x["kind"]}', x['title'], href(x)) for x in fresh]
    for title, body, link in msgs:
        m = {'message': {'topic': TOPIC, 'notification': {'title': title, 'body': body[:180]}, 'data': {'url': link},
                         'android': {'priority': 'high', 'notification': {'color': '#005BAC'}},
                         'apns': {'payload': {'aps': {'sound': 'default'}}}}}
        req = urllib.request.Request(url, data=json.dumps(m).encode(), headers={'Authorization': f'Bearer {cred.token}', 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print('push: 보냄', title, body[:40], r.status)
        except Exception as e:
            print('push: 보내기 실패', title, e, file=sys.stderr)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:   # 알림이 실패해도 배포는 계속
        print('push: 오류로 건너뜀', e, file=sys.stderr)
