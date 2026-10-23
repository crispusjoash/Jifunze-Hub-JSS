"""Wire poses, icons and the hazard scene into the app."""
import os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def rw(rel, fn):
    p = os.path.join(R, rel); s = open(p, encoding='utf8').read(); n = fn(s); open(p, 'w', encoding='utf8').write(n)
def rep(s, a, b):
    assert a in s, 'missing: ' + a[:70]
    return s.replace(a, b, 1)

def art(s):
    s = rep(s, "return `<img class=\"person art ${pose}\" src=\"${ART.char(who)}\" height=\"${h}\" alt=\"\" draggable=\"false\">`;",
               "return `<img class=\"person art ${ART.hasPose(who, pose) ? 'posed' : pose}\" src=\"${ART.char(who, pose)}\" height=\"${h}\" alt=\"\" draggable=\"false\">`;")
    s = rep(s, "function icon(k, size = 90) { return ICON_DRAW[k] ?",
               "function icon(k, size = 90) { if (typeof ART !== 'undefined' && ART.icon(k)) return `<img src=\"${ART.icon(k)}\" style=\"width:${size}px;height:${size}px;object-fit:contain\" alt=\"\" draggable=\"false\">`; return ICON_DRAW[k] ?")
    return s
rw('app/art.js', art)

def eng(s):
    s = rep(s, "s.innerHTML = `<img class=\"scene-img\" src=\"${url}\" draggable=\"false\">`", "s.innerHTML = `<img class=\"scene-img\" src=\"${url}\" style=\"object-position:center ${(p.posY ?? 0.72) * 100}%\" draggable=\"false\">`")
    s = rep(s, "  p.hazards.forEach((h) => { const q = su(h.x, h.y), r = h.r * 1.27, d = el('div', 'hot');",
"""  // hazards may be given in scene units (x, y, r: drawn scene) or normalised image coordinates (nx, ny, nr: generated scene, mapped like object-fit:cover)
  const posY = p.posY ?? 0.72, cover = (h) => { if (h.nx == null) { const t = su(h.x, h.y); return { x: t.x, y: t.y, r: h.r * 1.27 }; }
    const sc2 = Math.max(1014 / 1672, 507 / 941), dw = 1672 * sc2, dh = 941 * sc2; return { x: (1014 - dw) / 2 + h.nx * dw, y: (507 - dh) * posY + h.ny * dh, r: h.nr * dw }; };
  p.hazards.forEach((h) => { const q = cover(h), r = q.r, d = el('div', 'hot');""")
    return s
rw('app/engine.js', eng)

def eng2(s):
    return rep(s, "sc.innerHTML = sceneSVG(q.image.bg || 'workshop', (q.image.props || []).map((x) => PROPS[x.k](...x.a)).join(''));",
"""const u = ART.scene(q.image.bg || 'workshop'); sc.innerHTML = u ? `<img class="scene-img" src="${u}" style="object-position:center ${(q.image.posY ?? 0.5) * 100}%" draggable="false">` : sceneSVG(q.image.bg || 'workshop', (q.image.props || []).map((x) => PROPS[x.k](...x.a)).join(''));""")
rw('app/engine2.js', eng2)

# content
cp = os.path.join(R, 'content', 'grade9', 'pre-technical', '1-1-raised-platforms.json')
m = json.load(open(cp, encoding='utf8'))
T = {t['id']: t for t in m['topics']}
def item(tid, iid): return next(i for i in T[tid]['items'] if i['id'] == iid)
hz = json.load(open(os.path.join(R, 'art', 'hazard-workshop.hotspots.json'), encoding='utf8'))['hazards']
hs = item('t2', 't2b')['pages'][0]
hs['bg'] = 'hazard-workshop'; hs['posY'] = 0.38
hs['hazards'] = [{'label': h['label'], 'nx': h['nx'], 'ny': h['ny'], 'nr': h['nr']} for h in hz]
q1 = item('t2', 't2q')['questions'][0]; q1['image'] = {'bg': 'hazard-workshop', 'posY': 0.5}
# poses in scenes
l = item('t1', 't1a')['pages'][0]['lines']
l[0]['poses'] = {'amani': 'point'}; l[1]['poses'] = {'baraka': 'think', 'amani': 'stand'}; l[2]['poses'] = {'baraka': 'stand', 'amani': 'wave'}
l = item('t2', 't2a')['pages'][0]['lines']; l[1]['poses'] = {'baraka': 'point', 'zuri': 'stand'}
l = item('t3', 't3a')['pages'][0]['lines']
pg = item('t3', 't3a')['pages'][0]; pg['chars'] = [dict(c) for c in pg['chars']]
l[0]['poses'] = {'zuri': 'think'}; l[1]['poses'] = {'amani': 'point', 'zuri': 'stand'}; l[2]['poses'] = {'zuri': 'wave'}
l = item('t4', 't4a')['pages'][0]['lines']
l[0]['poses'] = {'zuri': 'think'}; l[1]['poses'] = {'baraka': 'point', 'zuri': 'stand'}; l[2]['poses'] = {'zuri': 'wave'}
json.dump(m, open(cp, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('wired poses/icons/hazard')
