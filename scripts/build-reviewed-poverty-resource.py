from pathlib import Path
J=Path(__file__).resolve().parents[1];D=J/'art/web/sourced/reviewed-context'
def tree(x,y):return f'<rect x="{x-9}" y="{y+60}" width="18" height="45" fill="#916449"/><path d="M{x} {y}L{x+42} {y+82}H{x-42}Z" fill="#438c55" stroke="#225936" stroke-width="3"/>'
def stump(x,y):return f'<rect x="{x-14}" y="{y+78}" width="28" height="25" fill="#a7754c"/><ellipse cx="{x}" cy="{y+78}" rx="14" ry="6" fill="#d3a575" stroke="#84552d" stroke-width="2"/><ellipse cx="{x}" cy="{y+78}" rx="6" ry="3" fill="none" stroke="#84552d"/>'
s='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><title>Forest overuse and poverty risk</title><desc>An illustrative sequence: trees are cut faster than regrowth, the forest stock declines, and fewer products can reduce livelihoods and income.</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#28658b"/></marker></defs><rect width="1280" height="720" rx="18" fill="white"/><g font-family="Arial,sans-serif" fill="#20354c"><text x="40" y="58" font-size="40" font-weight="bold">Forest overuse and poverty risk</text><text x="40" y="112" font-size="30">One example: trees are cut faster than they regrow.</text>'
for x,head in [(40,'Forest resources'),(460,'Overharvesting'),(880,'Income risk')]:s+=f'<rect x="{x}" y="160" width="360" height="450" rx="16" fill="#f2f6f8" stroke="#b2c6d2" stroke-width="2"/><text x="{x+24}" y="210" font-size="32" font-weight="bold">{head}</text>'
for n,(x,y) in enumerate([(110,270),(220,270),(330,270),(110,410),(220,410),(330,410)]):s+=tree(x,y)+((tree if n in (0,5) else stump)(x+420,y))
s+=''.join(f'<path d="M{x} 380h30" fill="none" stroke="#28658b" stroke-width="7" marker-end="url(#arrow)"/>' for x in [415,835])
for y in [285,345,405]:s+=f'<rect x="950" y="{y}" width="175" height="36" rx="16" fill="#b8885b" stroke="#785235" stroke-width="3"/><ellipse cx="965" cy="{y+18}" rx="14" ry="17" fill="#dbba8e" stroke="#785235" stroke-width="2"/>'
for y in [465,455,445]:s+=f'<ellipse cx="1035" cy="{y}" rx="39" ry="11" fill="#e4b54a" stroke="#9d7825" stroke-width="2"/>'
s+='<path d="M1175 290V425" fill="none" stroke="#28658b" stroke-width="7" marker-end="url(#arrow)"/>'
for x,lines in [(64,['Trees provide products','and support livelihoods.']),(484,['More trees are cut','than can regrow.']),(904,['Fewer products to sell','can reduce income.'])]:
 for n,line in enumerate(lines):s+=f'<text x="{x}" y="{557+n*34}" font-size="27">{line}</text>'
s+='<text x="40" y="657" font-size="28">Overuse can reduce forest products, livelihoods and income.</text><text x="40" y="699" font-size="23">Illustrative example, not statistics. Sustainable use protects future needs.</text></g></svg>'
(D/'forest-overuse-poverty.svg').write_text(s,encoding='utf8');print('Built the explicit forest-stock and livelihood sequence.')
