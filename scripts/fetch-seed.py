#!/usr/bin/env python3
"""给 build-seed.mjs 备料：从 npm 镜像取已经上线的目录和批次包，挑出 policy/seed.json 里那几套，摆成 dist 的样子。

  python3 scripts/fetch-seed.py --out /tmp/seed-src            取最新一版（--version 2026.1223.1 指定）
  node scripts/build-seed.mjs --from /tmp/seed-src --out ../dsh-design-studio/gallery-seed

比重新 build-index 快，而且种子和线上一个字节不差。只有第一屏截图会缩到 800×1000 以内重新压（截图不算模板内容，
种子目录里登记的是压完之后的大小和 sha256），不然 12 张截图就要三兆多。要装 Pillow。
"""
import argparse, hashlib, io, json, os, re, shutil, tarfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

REG = 'https://registry.npmmirror.com'
SHOT = (800, 1000)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sha = lambda b: hashlib.sha256(b).hexdigest()


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'dsh-design-gallery-seed'}), timeout=120).read()


def package(name, version):
    """npm 包 → {路径: 字节}；按 npm 给的 sha512 核对"""
    import base64
    info = json.loads(get(f'{REG}/{name}/{version}'))
    data = get(info['dist']['tarball'])
    want = re.match(r'sha512-(\S+)', info['dist']['integrity']).group(1)
    assert base64.b64encode(hashlib.sha512(data).digest()).decode() == want, f'{name}@{version} 校验不对'
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        return info['version'], {m.name[len('package/'):]: t.extractfile(m).read() for m in t.getmembers() if m.isfile() and m.name.startswith('package/') and '..' not in m.name}


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--out', required=True)
    a.add_argument('--version', default='latest')
    o = a.parse_args()
    picks = json.load(open(os.path.join(ROOT, 'policy', 'seed.json'), encoding='utf-8'))['templates']
    ver, cat = package('dsh-design-gallery', o.version)
    ix = json.loads(cat['index.json'])
    chosen = {e['id']: e for e in ix['designs'] if e['id'] in picks}
    assert len(chosen) == len(picks), f'目录里没有 {set(picks) - set(chosen)}'
    vers = sorted({e['pack']['v'] for e in chosen.values()})
    with ThreadPoolExecutor(4) as ex:
        packs = dict(zip(vers, (r[1] for r in ex.map(lambda v: package('dsh-design-gallery-packs', v), vers))))
    shutil.rmtree(o.out, ignore_errors=True)

    def put(rel, data):
        f = os.path.join(o.out, rel)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, 'wb') as h:
            h.write(data)

    for e in chosen.values():
        src, base = packs[e['pack']['v']], e['pack']['path']
        for f in e['files']:
            put(f"packs/{base}{f['p']}", src[base + f['p']])
        shot = e['shots'][0]
        im = Image.open(io.BytesIO(src[base + shot['p']])).convert('RGB')
        im.thumbnail(SHOT, Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=68, optimize=True, progressive=True)
        shot['size'], shot['sha256'] = len(b.getvalue()), sha(b.getvalue())
        put(f"packs/{base}{shot['p']}", b.getvalue())
        put('catalog/' + e['thumb']['p'], cat[e['thumb']['p']])
    put('catalog/index.json', json.dumps(ix, ensure_ascii=False).encode())
    print(f'目录 {ver}，{len(chosen)} 套，批次 {len(vers)} 个 → {o.out}')


main()
