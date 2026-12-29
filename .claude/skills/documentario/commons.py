"""Wikimedia Commons, devagar (4 s entre pedidos; mais rápido dá erro 429).
  commons.py busca "termo" ["termo" ...]
  commons.py baixa <pasta> nome="Título exato.jpg" ...    grava nome.jpg (1920 px) e soma a linha em CREDITOS.txt"""
import json, re, sys, time, urllib.parse, urllib.request
UA = {'User-Agent': 'commons-media-fetch/1.0'}
def get(u): time.sleep(4); return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
def api(**k):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(
        action='query', format='json', prop='imageinfo', iiprop='url|size|extmetadata', iiurlwidth=1920, iiextmetadatafilter='LicenseShortName|Artist', **k))
    for _ in range(8):  # "search is too busy" é comum e volta com HTTP 200
        r = json.loads(get(u))
        if 'error' not in r: return r.get('query', {}).get('pages', {}).values()
    raise RuntimeError(r['error']['info'][:90])
lic = lambda i: i['extmetadata'].get('LicenseShortName', {}).get('value')
if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == 'busca':
        for q in sys.argv[2:]:
            print('##', q)
            try: r = sorted(api(generator='search', gsrsearch=q, gsrnamespace=6, gsrlimit=8), key=lambda p: p['index'])
            except Exception as e: print(e); continue
            for p in r: i = p['imageinfo'][0]; print(p['title'][5:], '|', f"{i['width']}x{i['height']}", '|', lic(i))
    else:
        out = sys.argv[2]
        for a in sys.argv[3:]:
            n, t = a.split('=', 1); p = next(iter(api(titles='File:' + t)))
            if 'imageinfo' not in p: print(n, 'NÃO EXISTE'); continue
            i = p['imageinfo'][0]; open(f'{out}/{n}.jpg', 'wb').write(get(i['thumburl']))
            who = re.sub('<[^>]+>', '', i['extmetadata'].get('Artist', {}).get('value', '')).strip()
            open(f'{out}/CREDITOS.txt', 'a').write(f"{t} | {who} | {lic(i)} | {i['descriptionurl']}\n"); print(n, 'ok', lic(i))
