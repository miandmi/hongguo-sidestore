import json, urllib.request as http, hashlib, io, zipfile, plistlib, re
from pathlib import Path

upstream = 'https://raw.githubusercontent.com/OOIUa/hongguo-ios/main/distribution/source.json'
bundle = 'com.ooiua.hongguo.ios'

def fetch(url):
    with http.urlopen(url, timeout=45) as r:
        return r.read()

def convert(a):
    version = a['version']
    if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:-[\w.]+)?', version):
        raise ValueError(version)
    url = f'https://github.com/OOIUa/hongguo-ios/releases/download/v{version}/Hongguo-iOS-{version}-unsigned.ipa'
    if url != a['downloadURL']:
        raise ValueError('Unexpected asset URL')
    data = fetch(url)
    if hashlib.sha256(data).hexdigest() != a['sha256'].lower() or len(data) != int(a['size']):
        raise ValueError('Asset mismatch')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        path, = [n for n in z.namelist() if re.fullmatch(r'Payload/[^/]+\.app/Info.plist', n)]
        info = plistlib.loads(z.read(path))
    print(version,info['CFBundleShortVersionString'],info['CFBundleVersion'],info['CFBundleIdentifier'])
    if info['CFBundleIdentifier'] != bundle or str(info['CFBundleVersion']) != str(a['build']):
        raise ValueError('Unexpected app or build')
    privacy = {k:v for k,v in info.items() if k.endswith('UsageDescription')}
    return dict(version=info["CFBundleShortVersionString"], buildVersion=str(a['build']),date=a['versionDate'],localizedDescription=a['versionDescription'],downloadURL=url,size=len(data),minOSVersion=a['minimumOSVersion'],sha256=a['sha256']), privacy

rows = [a for a in json.loads(fetch(upstream))['apps'] if a['bundleIdentifier']==bundle]
rows.sort(key=lambda a:int(a['build']),reverse=True)
items = [(a,*convert(a)) for a in rows]
for channel,label in [('stable','正式版'),('beta','含测试版')]:
    selected = [x for x in items if channel=='beta' or '-' not in x[0]['version']]
    a = selected[0][0]
    app = dict(name='红果独立版',bundleIdentifier=bundle,developerName='OOIUa',localizedDescription='红果独立版 · '+label,iconURL=a['iconURL'],tintColor=a['tintColor'],versions=[x[1] for x in selected],appPermissions=dict(entitlements=[],privacy={k:v for _,_,p in selected for k,v in p.items()}))
    source = dict(name='红果独立版 · '+label+'（非官方源）',identifier='io.github.miandmi.hongguo.'+channel,apps=[app],news=[])
    Path(channel+'.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

