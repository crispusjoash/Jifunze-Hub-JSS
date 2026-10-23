"""One-off wiring of generated artwork into the app (idempotent checks included)."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def rw(rel, fn):
    p = os.path.join(R, rel); s = open(p, encoding='utf8').read(); n = fn(s); open(p, 'w', encoding='utf8').write(n); return s != n
def rep(s, a, b, cnt=1):
    assert s.count(a) >= 1, 'missing: ' + a[:60]
    return s.replace(a, b, cnt)

# art.js: image-backed person()/owl() with drawn fallbacks
def art(s):
    if 'personDrawn' in s: return s
    s = rep(s, 'function person(who, pose = \'stand\', h = 200) {', 'function personDrawn(who, pose = \'stand\', h = 200) {')
    s = rep(s, 'function owl(h = 150) {', 'function owlDrawn(h = 150) {')
    s += '''
// image-backed versions (generated artwork); characters without art fall back to the drawn versions above
function person(who, pose = 'stand', h = 200) {
  if (typeof who === 'string' && typeof ART !== 'undefined' && ART.has(who)) return `<img class="person art ${pose}" src="${ART.char(who)}" height="${h}" alt="" draggable="false">`;
  return personDrawn(who, pose, h);
}
function owl(h = 150) { return typeof ART !== 'undefined' && ART.has('owl') ? `<img class="owl art" src="${ART.char('owl')}" height="${h}" alt="" draggable="false">` : owlDrawn(h); }
BG.sitesvg = BG.site; // the drawn site scene is kept for the climbing game (ladder drawn into the scene)
'''
    return s
rw('app/art.js', art)

def eng(s):
    if 'ART.scene' in s: return s
    s = rep(s, "function stage(p) { const s = el('div', 'scene'); s.innerHTML = sceneSVG(p.bg || 'workshop', (p.props || []).map((o) => PROPS[o.k](...o.a)).join('')); return s; }",
"""function stage(p) {
  const s = el('div', 'scene'), url = ART.scene(p.bg || 'workshop');
  if (url) s.innerHTML = `<img class="scene-img" src="${url}" draggable="false">` + (p.props || []).filter((o) => o.img).map((o) => `<img class="propimg" src="${ART.prop(o.img)}" style="left:${o.x}px;bottom:${o.y}px;height:${o.h}px" draggable="false">`).join('');
  else s.innerHTML = sceneSVG(p.bg || 'workshop', (p.props || []).filter((o) => o.k).map((o) => PROPS[o.k](...o.a)).join(''));
  return s;
}""")
    s = rep(s, "function actor(sc, who, x, pose, h = 230, bottom) { const a =", "function actor(sc, who, x, pose, h = 230, bottom) { if (ART.has(who)) h = Math.round(h * 1.25); const a =")
    s = rep(s, "const av = ['wanjiru', 'otieno', 'zuri', 'baraka', 'amani'];", "const av = ['zuri', 'baraka', 'amani', 'owl', 'zuri'];")
    s = rep(s, "const av = ['baraka', 'zuri', 'wanjiru'];", "const av = ['baraka', 'zuri', 'amani'];")
    s = rep(s, "stage({ bg: 'site', props: [{ k: 'ladder', a: [210, 70, 330, 0, 60, 9] }] })", "stage({ bg: 'sitesvg', props: [{ k: 'ladder', a: [210, 70, 330, 0, 60, 9] }] })")
    return s
rw('app/engine.js', eng)

def eng2(s):
    s = s.replace("['wanjiru', 'zuri', 'baraka', 'amani', 'otieno'].map((w, i) => `<div class=\"cast\" style=\"left:${70 + i * 190}px;transition-delay:${0.2 + i * 0.15}s\">${person(w, i % 2 ? 'wave' : 'stand', 190)}</div>`)",
                  "['zuri', 'baraka', 'amani', 'owl'].map((w, i) => `<div class=\"cast\" style=\"left:${150 + i * 200}px;transition-delay:${0.2 + i * 0.15}s\">${person(w, i % 2 ? 'wave' : 'stand', w === 'owl' ? 170 : 250)}</div>`)")
    return s
rw('app/engine2.js', eng2)

def idx(s):
    return s.replace('<script src="art.js"></script>', '<script src="assets.js"></script>\n  <script src="art.js"></script>') if 'assets.js' not in s else s
rw('app/index.html', idx)

# CSS
css = os.path.join(R, 'app', 'v3.css'); c = open(css, encoding='utf8').read()
if '.scene-img' not in c:
    c += '''
/* generated artwork */
.scene-img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:center 72%; user-select:none; }
.propimg { position:absolute; z-index:1; pointer-events:none; }
.person.art { width:auto; display:block; filter:drop-shadow(0 6px 4px rgba(0,0,0,.25)); user-select:none; }
.person.art.wave { animation:sway 1.4s ease-in-out infinite alternate; transform-origin:bottom center; } @keyframes sway { from { transform:rotate(-2.5deg);} to { transform:rotate(2.5deg);} }
.person.art.fall { animation:tumble .9s ease-in forwards; transform-origin:bottom center; } @keyframes tumble { to { transform:rotate(-82deg) translateY(10px); } }
.owl.art { display:block; width:auto; }
.avatar .person.art { filter:drop-shadow(0 3px 3px rgba(0,0,0,.25)); }
'''
    open(css, 'w', encoding='utf8').write(c)

# content: use the characters we have art for; ladder prop as image
cp = os.path.join(R, 'content', 'grade9', 'pre-technical', '1-1-raised-platforms.json'); j = open(cp, encoding='utf8').read()
j = j.replace('Wait, Otieno!', 'Wait, Zuri!')
j = j.replace('{ "who": "otieno", "x": 520, "pose": "stand" }', '{ "who": "zuri", "x": 520, "pose": "stand", "bottom": 120 }')
j = j.replace('"otieno"', '"zuri"').replace('"wanjiru"', '"zuri"')
j = j.replace('"props": [ { "k": "ladder", "a": [300, 150, 190, 12, 44, 6] } ]', '"props": [ { "img": "stepladder", "x": 410, "y": 56, "h": 330 } ]')
open(cp, 'w', encoding='utf8').write(j)
print('wired')
