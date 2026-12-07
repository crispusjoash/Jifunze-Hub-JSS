from pathlib import Path
import base64,shutil
J=Path(__file__).resolve().parents[1];D=J/'art/web/sourced/reviewed-context';D.mkdir(exist_ok=True)
def data(file):return 'data:image/jpeg;base64,'+base64.b64encode((D/file).read_bytes()).decode()
pangaea=data('usgs-pangaea.jpg');plates=data('usgs-plate-boundaries.jpg')
head='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><rect width="1280" height="720" rx="18" fill="white"/><g font-family="Arial,sans-serif" fill="#20354c">'
s=head+'<title>Pangaea: the joined continents</title><text x="40" y="58" font-size="40" font-weight="bold">Pangaea: the joined continents</text><svg x="140" y="85" width="1000" height="550" viewBox="10 12 465 255"><image width="548" height="796" href="'+pangaea+'"/></svg><text x="40" y="674" font-size="27">USGS reconstruction: about 237 million years ago. Not a present-day map.</text><text x="40" y="706" font-size="21">Source: USGS, This Dynamic Planet — public domain.</text></g></svg>'
(D/'pangaea.svg').write_text(s,encoding='utf8')
panels=[('Transform','Plates slide past each other.',(85,0,350,214)),('Divergent','Plates move apart.',(460,0,345,214)),('Convergent','Plates move towards each other.',(805,0,250,214))]
s=head+'<title>Three types of plate boundary</title><text x="40" y="58" font-size="40" font-weight="bold">Three types of plate boundary</text>'
for n,(title,caption,(x,y,w,h)) in enumerate(panels):
 left=25+n*420;s+=f'<text x="{left+20}" y="145" font-size="34" font-weight="bold">{title}</text>'
 # Separate short lines keep explanations readable without shrink-to-fit.
 words={'Transform':['Plates slide past','each other.','Plan / oblique view'], 'Divergent':['Plates move apart.','New crust forms.','Oblique view'], 'Convergent':['Plates move towards','each other.','Example: subduction']}[title]
 for k,line in enumerate(words):s+=f'<text x="{left+20}" y="{545+k*38}" font-size="{28 if k<2 else 23}" fill="#20354c">{line}</text>'
s+=f'<svg x="35" y="200" width="1210" height="240" viewBox="6 6 1045 207"><defs><clipPath id="blocks-only"><rect x="6" y="6" width="1045" height="207"/></clipPath></defs><image clip-path="url(#blocks-only)" width="1840" height="1036" href="{plates}"/></svg>'
s+='<text x="40" y="692" font-size="23">USGS diagrams via NOAA Ocean Exploration. Simplified examples; not to scale.</text></g></svg>'
(D/'plate-boundaries.svg').write_text(s,encoding='utf8')
print('Created Pangaea and plate-boundary SVGs with offline embedded USGS images.')
