"""Original teaching schematics: fault planes, displaced beds and model stages."""
from pathlib import Path
from html import escape
J=Path(__file__).resolve().parents[1];D=J/'art/web/sourced/reviewed-context'
STROKE='#30495b';FAULT='#8c3552';BLUE='#246fa5';ORANGE='#bd5a0b'
def arrow(a,b,color=BLUE,width=6):return f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{color}" stroke-width="{width}" marker-end="url(#arrow-{color[1:]})" fill="none"/>'
def leader(label,x,y,target):
 start=(x-18,y-10) if target[1]>y else (x+130,y-45)
 return f'<text x="{x}" y="{y}" font-size="42" font-weight="bold">{escape(label)}</text>'+arrow(start,target,STROKE,3).replace('<path ',f'<path data-label="{escape(label)}" ',1)
def block(points,offset=0,key='b'):
 pts=' '.join(f'{x:g},{y:g}' for x,y in points);s=f'<defs><clipPath id="{key}"><polygon points="{pts}"/></clipPath></defs><g clip-path="url(#{key})"><rect x="100" y="150" width="1100" height="400" fill="#d9b685"/>'
 for n,color in enumerate(['#e9c995','#bd8c62','#e6c693','#99704f']):s+=f'<rect x="100" y="{200+offset+80*n:g}" width="1100" height="80" fill="{color}"/>'
 return s+f'</g><polygon data-block="{key}" points="{pts}" fill="none" stroke="{STROKE}" stroke-width="3"/>'
def fault(a,b,name):return f'<path data-fault="{name}" d="M{a[0]} {a[1]}L{b[0]} {b[1]}" fill="none" stroke="{FAULT}" stroke-width="5"/>'
def stress(compress=False):
 return arrow((120 if compress else 280,135),(280 if compress else 120,135),ORANGE)+arrow((1160 if compress else 1000,135),(1000 if compress else 1160,135),ORANGE)
def flat(y=200):return block([(120,y),(1160,y),(1160,500),(120,500)],y-200,'unbroken')
def normal(final=True):
 y=260 if final else 200;left=350+(y-200)*150/270;right=950-(y-200)*150/270
 s=block([(120,200),(350,200),(500,470),(120,470)],0,'left')+block([(left,y),(right,y),(800,470),(500,470)],y-200,'middle')+block([(950,200),(1160,200),(1160,470),(800,470)],0,'right')
 s+=fault((350,200),(500,470),'left')+fault((950,200),(800,470),'right')
 if final:s+=arrow((640,195),(640,247))+f'<text x="640" y="180" text-anchor="middle" font-size="42" font-weight="bold">Middle block moves down</text>'+leader('Fault plane',110,550,(430,344))+leader('Escarpment',980,190,(933.3333,230))
 return s
def horst():
 s=block([(120,260),(466.6667,260),(350,470),(120,470)],60,'left')+block([(500,200),(800,200),(950,470),(350,470)],0,'middle')+block([(833.3333,260),(1160,260),(1160,470),(950,470)],60,'right')
 return s+fault((500,200),(350,470),'left')+fault((800,200),(950,470),'right')+arrow((240,195),(240,247))+arrow((1040,195),(1040,247))+f'<text x="650" y="177" text-anchor="middle" font-size="42" font-weight="bold">Relatively higher middle block</text>'+leader('Fault plane',110,550,(430,326))
def reverse(broken=False):
 left=[(120,220),(480,220),(340,470),(120,470)] if not broken else [(120,220),(435.2,220),(435.2,300),(340,470),(120,470)]
 right=[(800,220),(1160,220),(1160,470),(940,470)] if not broken else [(844.8,220),(1160,220),(1160,470),(940,470),(844.8,300)]
 s=block(left,20,'left')+block([(435.2,300),(844.8,300),(940,470),(340,470)],100,'middle')+block(right,20,'right')
 s+=fault((435.2 if broken else 480,300 if broken else 220),(340,470),'left')+fault((844.8 if broken else 800,300 if broken else 220),(940,470),'right')
 s+=arrow((230,355),(230,255))+arrow((1050,355),(1050,255))+f'<text x="640" y="180" text-anchor="middle" font-size="42" font-weight="bold">Outer blocks move up</text>'
 if broken:s+='<path data-removed="overhangs" d="M435.2 220H480L435.2 300ZM800 220H844.8V300Z" fill="none" stroke="#b65e14" stroke-dasharray="9 6" stroke-width="3"/>'+leader('Reverse fault',100,550,(390,380.7143))+'<text x="815" y="550" font-size="27">Dashed edges: broken away</text>'
 else:s+=leader('Overhanging edge',800,550,(800,220))+leader('Reverse fault',100,550,(390,380.7143))
 return s
ARCH='M120 330C350 330 420 180 640 180C860 180 930 330 1160 330V500H120Z'
def arch_body(shift=0,clip=None,key='arch'):
 s=f'<g'+(f' clip-path="url(#{clip})"' if clip else '')+f'><g transform="translate(0 {shift})"><defs><clipPath id="{key}"><path d="{ARCH}"/></clipPath></defs><path d="{ARCH}" fill="#e9c995" stroke="{STROKE}" stroke-width="3"/><g clip-path="url(#{key})">'
 for n,col in enumerate(['#bd8c62','#e6c693','#99704f']):
  y=390+n*60;top=240+n*60;s+=f'<path d="M120 {y}C350 {y} 420 {top} 640 {top}C860 {top} 930 {y} 1160 {y}V600H120Z" fill="{col}" stroke="#866f59" stroke-width="2"/>'
 return s+'</g></g></g>'
def arch(final=False):
 if not final:return arch_body()+'<path data-fault="crest" d="M480 205L540 500M800 205L740 500" fill="none" stroke="'+FAULT+'" stroke-width="5" stroke-dasharray="10 6"/>'+arrow((640,330),(640,205))+'<text x="640" y="156" text-anchor="middle" font-size="32">Layers arch upward; faults develop</text>'
 s='<defs><clipPath id="region-left"><polygon points="0,0 438.3051,0 540,500 0,500"/></clipPath><clipPath id="region-middle"><polygon points="438.3051,0 841.6949,0 740,500 540,500"/></clipPath><clipPath id="region-right"><polygon points="841.6949,0 1280,0 1280,500 740,500"/></clipPath></defs>'
 s+=arch_body(0,'region-left','arch-left')+arch_body(70,'region-middle','arch-middle')+arch_body(0,'region-right','arch-right')
 # Clip the fault paths to the ground envelope; no invented line in empty sky.
 s+='<defs><clipPath id="arch-envelope"><path d="'+ARCH+'"/></clipPath></defs><g clip-path="url(#arch-envelope)">'+fault((438.3051,0),(540,500),'left')+fault((841.6949,0),(740,500),'right')+'</g>'
 s+='<defs><clipPath id="earlier-crest"><rect x="480" y="0" width="320" height="400"/></clipPath></defs><path clip-path="url(#earlier-crest)" d="M120 330C350 330 420 180 640 180C860 180 930 330 1160 330" fill="none" stroke="#7c8a95" stroke-width="3" stroke-dasharray="9 6"/>'+arrow((640,197),(640,240))+'<text x="640" y="130" text-anchor="middle" font-size="32">Central block subsides</text>'+leader('Fault plane',110,550,(520,401.6667))+'<text x="800" y="550" font-size="26">Dashed line: earlier crest</text>'
 return s
def fault_steps():
 s=block([(120,200),(350,200),(500,500),(120,500)],0,'left')+block([(380,260),(650,260),(780,500),(500,500)],60,'second')+block([(682.5,320),(950,320),(1050,500),(780,500)],120,'third')+block([(983.3333,380),(1160,380),(1160,500),(1050,500)],180,'fourth')
 for n,(a,b) in enumerate([((350,200),(500,500)),((650,260),(780,500)),((950,320),(1050,500))]):s+=fault(a,b,str(n))
 for x,y in [(540,260),(805,320),(1100,380)]:s+=arrow((x,y-70),(x,y-13))
 return s+leader('Normal fault',110,550,(440,380))+leader('Fault scarp',950,215,(966.6667,350))
def save(name,title,caption,body,foot,compress=False):
 markers=''.join(f'<marker id="arrow-{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>' for c in [STROKE,BLUE,ORANGE])
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><title>{escape(title)}</title><desc>{escape(caption)}</desc><metadata>Original teaching schematic. Local Grade 9 Social Studies notes, pages 26-27; KICD design 4.2. Normal-fault reference: https://www.usgs.gov/media/images/horstgrabenjpg</metadata><defs>{markers}</defs><rect width="1280" height="720" rx="18" fill="white"/><g font-family="Arial,sans-serif" fill="#20354c"><text x="40" y="58" font-size="40" font-weight="bold">{escape(title)}</text><text x="40" y="111" font-size="29">{escape(caption)}</text><g transform="translate(0 50)">{stress(compress) if compress is not None else ""}{body}</g><text x="40" y="660" font-size="27">{escape(foot)}</text><text x="40" y="702" font-size="22" fill="#526477">Simplified cross-section. Arrows show relative movement; not to scale.</text></g></svg>'
 (D/(name+'.svg')).write_text(svg,encoding='utf8')
save('rift-tension-1','Tension model - 1 of 3','Crustal rocks are pulled in opposite directions.',flat(),'Tensional forces stretch the crust.')
save('rift-tension-2','Tension model - 2 of 3','Two inward-dipping normal faults develop.',normal(False),'The two fault planes bound the middle block.')
save('rift-tension-3','Rift valley: tension model - 3 of 3','The middle block subsides relative to the side blocks.',normal(),'A down-faulted block between normal faults is a graben.')
save('block-mountain','Block mountain (horst)','The side blocks subside relative to the middle block.',horst(),'The middle block remains higher than the blocks on either side.')
save('rift-compression-1','Compression model - 1 of 3','School model: crustal rocks are pushed together.',flat(300),'Compression acts towards the middle from both sides.',True)
save('rift-compression-2','Compression model - 2 of 3','Reverse faults form; the outer blocks rise over the middle.',reverse(),'Overhanging edges cover part of the lower middle block.',True)
save('rift-compression-3','Compression model - 3 of 3','School model: overhanging edges break away, exposing a valley.',reverse(True),'The lower middle block is exposed between the fault scarps.',True)
save('rift-arching-1','Anticlinal arching model - 1 of 3','School model: compression acts on flexible crustal layers.',flat(330),'The next stage shows the layers bending upward.',True)
save('rift-arching-2','Anticlinal arching model - 2 of 3','The layers arch upward and break near the crest.',arch(),'Faults form in the arched crust.',True)
save('rift-arching-3','Anticlinal arching model - 3 of 3','School model: the central block subsides along the faults.',arch(True),'The middle becomes a depression within the arched crust.',None)
save('fault-steps','Fault steps','Several normal faults divide the crust into blocks.',fault_steps(),'Blocks subside by different amounts, producing a stepped surface.')
def compressed_block():
 s=block([(120,260),(350,260),(500,470),(120,470)],60,'left')+block([(307.142857,200),(992.857143,200),(800,470),(500,470)],0,'middle')+block([(950,260),(1160,260),(1160,470),(800,470)],60,'right')
 s+=fault((307.142857,200),(500,470),'left')+fault((992.857143,200),(800,470),'right')+arrow((640,350),(640,225))+'<text x="640" y="180" text-anchor="middle" font-size="42" font-weight="bold">Middle block moves up</text>'+leader('Reverse fault',110,550,(430,372))
 return s
save('fault-block-compression','Fault-block uplift: compression','Compression pushes the middle block up relative to the sides.',compressed_block(),'The middle block rises along inward-dipping reverse faults.',True)
def thrust():
 s=block([(120,300),(640,300),(1160,473.333333),(1160,500),(120,500)],100,'footwall')+block([(340,200),(1160,200),(1160,473.333333)],0,'hanging-wall')
 return s+fault((340,200),(1160,473.333333),'shallow')+arrow((900,300),(750,250))+'<text x="850" y="180" font-size="38" font-weight="bold">Hanging wall</text><text x="220" y="440" font-size="38" font-weight="bold">Footwall</text>'+leader('Low-angle reverse fault',110,550,(800,353.333333))
save('thrust-fault','Thrust fault','Compression moves the hanging wall up along a shallow fault.',thrust(),'A thrust fault is a low-angle reverse fault.',True)
def vertical():
 s=block([(120,200),(640,200),(640,500),(120,500)],0,'left')+block([(640,300),(1160,300),(1160,500),(640,500)],100,'right')
 return s+fault((640,200),(640,500),'vertical')+arrow((900,195),(900,280))+'<text x="235" y="175" font-size="38" font-weight="bold">Left block</text><text x="815" y="175" font-size="38" font-weight="bold">Right block</text>'+leader('Vertical fault plane',110,550,(640,400))
save('vertical-fault','Vertical fault: vertical displacement','The fault plane is vertical; the blocks are at different levels.',vertical(),'One block has moved down relative to the other.',None)
print('Built 14 original fault-landform and fault-type SVGs.')
