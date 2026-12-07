"""Original schematic comparison, with fault motion checked against USGS definitions."""
from pathlib import Path
J=Path(__file__).resolve().parents[1]
INK='#263b50';BLUE='#2365a8';ORANGE='#b85d12'
def text(x,y,value,size=25,anchor='middle',color=INK):return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial,sans-serif" font-size="{size}" fill="{color}">{value}</text>'
def arrow(x,y,u,v,color=BLUE):return f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="5" fill="none" marker-end="url(#{"force" if color==ORANGE else "motion"})"/>'
def dip(index,x,foot_top,hang_top,normal):
 plane=lambda y:90+y/2
 foot=f'20,{foot_top} {plane(foot_top)},{foot_top} 220,260 20,260';hang=f'{plane(hang_top)},{hang_top} 310,{hang_top} 310,260 220,260'
 out=f'<g transform="translate({x+25} 210)"><defs><clipPath id="f{index}"><polygon points="{foot}"/></clipPath><clipPath id="h{index}"><polygon points="{hang}"/></clipPath></defs>'
 for key,points,top in [('f',foot,foot_top),('h',hang,hang_top)]:
  out+=f'<polygon points="{points}" fill="#ecd2a7" stroke="{INK}" stroke-width="3"/>'
  out+=f'<g clip-path="url(#{key}{index})">'
  for n,color in enumerate(['#e9b47d','#b98258','#915a38','#ecd2a7']):out+=f'<rect x="15" y="{top+35+n*45}" width="300" height="45" fill="{color}"/>'
  out+=f'<rect x="15" y="{top}" width="300" height="8" fill="#70a25a"/></g><polygon points="{points}" fill="none" stroke="{INK}" stroke-width="3"/>'
 out+='<path d="M120 60L220 260" stroke="#84304c" stroke-width="4"/>'
 out+=text(65,foot_top+26,'Footwall',22)+text(240,hang_top+26,'Hanging wall',22)
 if normal:out+=arrow(65,25,20,25,ORANGE)+arrow(265,25,310,25,ORANGE)+arrow(266,135,266,205)
 else:out+=arrow(20,25,65,25,ORANGE)+arrow(310,25,265,25,ORANGE)+arrow(266,190,266,120)
 out+='<path d="M178 290L210 240" stroke="#84304c" stroke-width="2" fill="none"/>'+text(178,312,'Fault plane',24,color='#84304c')+'</g>'
 return out
s='''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><title>Three common fault types</title><desc>Normal and reverse faults shown in side view, with hanging-wall movement down or up. Strike-slip fault shown from above, with sideways movement along the fault.</desc><metadata>Original educational schematic. Factual reference: https://www.usgs.gov/faqs/what-a-fault-and-what-are-different-types</metadata><defs><marker id="motion" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#2365a8"/></marker><marker id="force" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#b85d12"/></marker></defs><rect width="1280" height="720" rx="18" fill="white"/>'''+text(640,55,'Three common fault types',40)
for i,(x,title,force) in enumerate([(20,'Normal','Tension / extension'),(440,'Reverse','Compression'),(860,'Strike-slip','Shear / sideways sliding')]):
 s+=f'<rect x="{x}" y="85" width="400" height="575" rx="14" fill="#fafcfe" stroke="#d2dce6" stroke-width="2"/>'+text(x+200,125,title,34)+text(x+200,161,force,26,color=ORANGE)+text(x+200,195,'Side view' if i<2 else 'Plan view (from above)',22)
 if i<2:s+=dip(i,x,60 if i==0 else 100,100 if i==0 else 60,i==0)
 else:
  s+=f'<g transform="translate({x+25} 210)"><rect x="20" y="60" width="140" height="200" fill="#d4e6c1" stroke="{INK}" stroke-width="3"/><rect x="170" y="60" width="140" height="200" fill="#d4e6c1" stroke="{INK}" stroke-width="3"/><path d="M165 60V260" stroke="#84304c" stroke-width="4"/><path d="M20 170H160M170 125H310" stroke="#8b7e68" stroke-width="9"/>'+arrow(80,90,80,145)+arrow(250,225,250,170)+'<path d="M180 290L165 240" stroke="#84304c" stroke-width="2" fill="none"/>'+text(180,312,'Fault trace',24,color='#84304c')+'</g>'
 if i==0:s+=text(x+200,555,'Hanging wall moves down.',25)+text(x+200,590,'Rocks are pulled apart.',25)
 elif i==1:s+=text(x+200,555,'Hanging wall moves up.',25)+text(x+200,590,'Rocks are pushed together.',25)+text(x+200,623,'A low-angle reverse fault',22)+text(x+200,650,'is a thrust fault.',22)
 else:s+=text(x+200,555,'Blocks slide past each other.',25)+text(x+200,590,'Movement is sideways.',25)
s+=text(640,698,'Arrows show movement. Schematics are not to scale.',25)+'</svg>'
p=J/'art/web/sourced/reviewed-context/fault-types.svg';p.write_text(s,encoding='utf-8');print(p)

# Export single-type panels for readable notes-card parts on small displays.
from xml.etree import ElementTree as ET
ns='{http://www.w3.org/2000/svg}'
for x,key,title in [(20,'normal-fault','Normal fault: hanging wall moves down'),(440,'reverse-fault','Reverse fault: hanging wall moves up'),(860,'strike-slip-fault','Strike-slip fault: sideways movement')]:
 root=ET.fromstring(s);root.set('width','400');root.set('height','455');root.set('viewBox',f'{x} 85 400 455');root.find(ns+'title').text=title;root.find(ns+'desc').text=title+'. Schematic, not to scale; arrows show the motion.';parents={child:parent for parent in root.iter() for child in parent}
 for node in list(root.iter(ns+'text')):
  if float(node.get('y','0'))>540:parents[node].remove(node)
 for node in list(root):
  if node.tag==ns+'rect' and node.get('x')==str(x) and node.get('y')=='85':node.set('height','455')
 ET.register_namespace('','http://www.w3.org/2000/svg');ET.ElementTree(root).write(p.parent/(key+'.svg'),encoding='utf-8',xml_declaration=True)
