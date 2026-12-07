from pathlib import Path
import re

JSS = Path(__file__).resolve().parents[1]
art = JSS / 'art/web/sourced/reviewed-context'
original = (art / 'handaxe.svg').read_text(encoding='utf8')
outline = re.search(r'<path d="(M330 156.*?)"', original)[1]
scars = re.search(r'<path d="(M330 156L315.*?)"', original)[1]

def text(x, y, words, size=34):
    return f'<text x="{x}" y="{y}" font-size="{size}">{words}</text>'

def rock(path, fill='#c7b6a2'):
    return f'<path d="{path}" stroke="#51483f" stroke-width="5" stroke-linejoin="round" fill="{fill}"/>'

def detail(path):
    return f'<path d="{path}" stroke="#795f48" stroke-width="3" fill="none"/>'

def leader(path):
    return f'<path d="{path}" stroke="#285e81" stroke-width="4" fill="none" marker-end="url(#arrow)"/>'

def save(name, title, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" role="img"><title>{title}</title>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#285e81"/></marker></defs>
<rect width="1280" height="720" rx="20" fill="#fff"/><g font-family="Arial,sans-serif" fill="#20354c">
{text(60,80,title,48)}{body}{text(60,680,'Simplified illustrations. Tools are not shown to scale.',27)}</g></svg>'''
    (art / (name + '.svg')).write_text(svg, encoding='utf8')

handaxe = rock(outline) + detail(scars)
chopper = rock('M115 407 Q89 365 123 312 Q158 259 235 264 L278 278L310 314L318 358L293 393 Q241 451 164 441Z')
chopper += detail('M235 264L214 324L278 278M214 324L260 351L310 314M260 351L293 393M260 351L318 358')
scraper = rock('M495 391L507 342L558 300L625 275L696 299L716 332L709 374L684 402L624 427L555 430Z')
scraper += detail('M507 342L574 362L625 275M574 362L650 366L696 299M650 366L624 427M684 402L650 366M709 374L673 356L716 332')
spear = '<path d="M902 463L1042 312" stroke="#875a38" stroke-width="20" stroke-linecap="round"/>' + rock('M1025 324L1019 297L1040 274L1093 253L1076 307L1054 332Z')
spear += detail('M1093 253L1030 318M1040 274L1054 332M1021 321L1041 340M1017 328L1035 346')

save('stone-tools-early', 'Early stone tools',
     chopper + leader('M180 210H274L310 314') + text(100,191,'Flaked edge') +
     '<g transform="translate(600 85) scale(.72)">' + handaxe + '</g>' +
     leader('M1064 234H1002L938.4 370.84') + text(922,213,'Shaped edge') +
     text(110,555,'Chopper',42) + text(110,607,'Pebble with flakes removed') +
     text(726,555,'Handaxe',42) + text(726,607,'Stone worked on both faces'))

save('stone-tools-uses', 'Handaxe, scraper and spear',
     '<g transform="translate(-28 148) scale(.53)">' + handaxe + '</g>' +
     scraper + spear +
     leader('M570 200H721L709 374') + text(514,180,'Worked edge') +
     leader('M978 202H1085L1093 253') + text(910,183,'Stone point') +
     text(68,546,'Handaxe',42) + text(68,601,'Cutting meat') +
     text(495,546,'Scraper',42) + text(495,601,'Working hides') +
     text(904,546,'Spear',42) + text(904,601,'Hunting'))

save('handaxe-outline', '1. Sketch the outline', rock(outline, '#fbf7f0') +
     text(610,285,'Draw a broad, rounded base.') + text(610,352,'Narrow the sides to a point.'))
save('handaxe-edge', '2. Show the worked surface', handaxe +
     leader('M682 268H552L315 276') + text(700,279,'Flake scars') +
     leader('M682 418H580L470 397') + text(700,429,'Cutting edge'))
save('handaxe-labels', '3. Label the handaxe', handaxe +
     leader('M676 199H544L330 156') + text(700,211,'Point') +
     leader('M676 371H557L470 397') + text(700,383,'Cutting edge') +
     leader('M676 555H548L329 586') + text(700,567,'Broad base'))

