"""Adds the concepts that were missing from the Pre-Technical modules, found by comparing them with the rationalised Grade 9 Pre-Technical Studies notes.
Each entry appends a card page ("npad") to the topic's Watch and learn lesson and a question block to its Revision notes.
Idempotent: a page whose title is already there is skipped.  Run after the module builders:  python scripts/pts_more.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); DIR = os.path.join(HERE, '..', 'content', 'grade9', 'pre-technical')

def card(title, guide, steps):
    return {'type': 'npad', 'title': title, 'pics': [{'img': 'char:%s:point' % guide, 'label': '', 'x': 231, 'y': 11, 'w': 178}], 'poses': ['point', 'think', 'wave', 'point'],
            'steps': [{'t': ''.join('<p>%s</p>' % p for p in s)} for s in steps]}

# (module file, topic index, card page title, rv heading, [[sentences of one card], ...])
MORE = [
 ('1-1-raised-platforms', 1, 'More risks on raised platforms', 'What other risks are there when working on raised platforms?', [
  ['<b>Electrocution</b>: a platform near power lines can give a deadly electric shock'],
  ['<b>Limited visibility</b>: poor light, fog or dust makes missteps and slips more likely'],
  ['<b>Fatigue</b>: working at height is tiring, so mistakes and slow reactions become more likely'],
  ['<b>Overcrowding</b>: too many people on a small platform makes it unstable and may tip it'],
  ['<b>Improper use of safety gear</b>: a harness worn wrongly, or the wrong equipment, takes away its protection']]),
 ('1-1-raised-platforms', 2, 'Guardrails, training and weather', 'How else can we make raised platforms safer?', [
  ['Install <b>guardrails</b> or safety barriers on raised platforms to prevent falls over the edge'],
  ['Make sure everyone using a platform has proper <b>training</b> on how to use it safely'],
  ['Watch the <b>weather</b>: do not work at height in strong wind, rain or ice']]),
 ('1-1-raised-platforms', 3, 'More reasons to observe safety', 'Why is observing safety on raised platforms important?', [
  ['It helps people and companies <b>follow safety laws</b> and avoids costly medical or legal problems'],
  ['It <b>increases productivity</b>, because fewer accidents means less lost time'],
  ['It <b>builds worker confidence</b> and protects the platform from collapse']]),
 ('1-2-hazardous-substances', 4, 'Legal compliance', 'How does safety with hazardous substances help us obey the law?', [
  ['Observing safety rules helps people and companies <b>follow the laws</b> that protect people and the environment from harm'],
  ['It also <b>promotes community safety</b>: when everyone follows the guidelines, the whole neighbourhood is safer']]),
 ('1-3-self-exploration', 1, 'Talents and career pathways', 'Which career pathway fits which talents?', [
  ['<b>STEM</b> (Science, Technology, Engineering, Mathematics): for people good with numbers, problem solving or technology. Careers: engineer, doctor, IT expert, researcher'],
  ['<b>Social Science</b>: for people who enjoy helping others and studying human behaviour. Careers: teacher, psychologist, lawyer, social worker'],
  ['<b>Creative Arts</b>: for people who love drawing, acting, singing or making things. Careers: musician, artist, actor, media worker']]),
 ('2-1-oblique-projection', 3, 'Where oblique drawing is used', 'Where is oblique projection used?', [
  ['<b>Architecture</b>: architects show buildings, rooms and layouts in a simple 3D form'],
  ['<b>Assembly instructions</b>: manuals show how parts fit together, with the front and the depth clear'],
  ['<b>Education</b>: it teaches learners to see 3D shapes on a flat surface and is easy to draw'],
  ['<b>Cartography</b>: maps and land surveys can show ground level and changes in height']]),
 ('2-2-visual-programming', 0, 'Automation and data analysis', 'How is visual programming used in automation and data analysis?', [
  ['<b>Automation</b>: tools such as Microsoft Power Automate let people build workflows from visual blocks to automate tasks like data entry or e-mail'],
  ['<b>Data analysis</b>: software such as Tableau or KNIME lets users analyse data and make reports without writing code']]),
 ('3-1-wood', 2, 'More uses of wood', 'What else is wood used for in the community?', [
  ['<b>Sporting goods</b>: cricket bats, hockey sticks and similar equipment; <b>garden tools</b>: handles for hoes, rakes and shovels'],
  ['<b>Household items</b>: cutting boards, bowls, trays and <b>wooden utensils</b>, which do not scratch cookware'],
  ['<b>Shelving and storage</b>, <b>windows and doors</b>, <b>flooring</b>, and <b>decorative items</b> such as picture frames'],
  ['<b>Fencing</b>, and <b>formwork and shoring</b> that support concrete while a building is built'],
  ['<b>Firewood</b>, fireplaces and mantels, and <b>baskets and wickerwork</b> woven from thin flexible pieces']]),
 ('3-1-wood', 3, 'More about the importance of wood', 'Why is wood important in day-to-day life?', [
  ['<b>Sustainable resource</b>: wood is renewable, because trees can be replanted and wood products recycled'],
  ['<b>Transportation</b>: canoes, boats and vehicle parts use wood for its lightness and strength'],
  ['<b>Insulation</b>: wood keeps homes warm in cold weather and cool in hot weather, saving energy'],
  ['<b>Health benefits</b>: wooden furniture helps indoor air quality compared with synthetic materials'],
  ['<b>Cultural importance</b>: wood is used in rituals, traditional artefacts and ceremonial items']]),
 ('3-2-waste-materials', 3, 'Conserving resources and biodiversity', 'How does handling waste properly help the environment?', [
  ['It <b>conserves resources</b>: recycling and reusing save trees, water and energy'],
  ['It <b>reduces climate change</b>: less methane from landfills means fewer greenhouse gases'],
  ['It <b>preserves biodiversity</b>: less pollution protects the homes of plants and animals']]),
 ('4-1-holding-tools', 4, 'Efficiency, accuracy and versatility', 'Why are holding tools important in daily life?', [
  ['<b>Efficiency</b>: they keep objects steady, so tasks are easier and faster'],
  ['<b>Accuracy</b>: a steady work piece makes cutting, drilling or gluing precise'],
  ['<b>Versatility</b>: many holding tools are useful in the kitchen, the workshop and around the home']]),
 ('5-1-financial-services', 2, 'Investment, transfers and exchange', 'What other services do financial institutions offer?', [
  ['<b>Investment services</b>: options such as mutual funds or retirement plans help people grow their wealth over time'],
  ['<b>Money transfers</b>: local and international, including mobile money such as <b>M-Pesa</b>'],
  ['<b>Foreign exchange</b>: banks and some microfinance institutions let people buy or sell foreign currency for travel or business']]),
 ('5-1-financial-services', 3, 'How financial services grow a business', 'How do entrepreneurs use financial services?', [
  ['<b>Access to capital</b>: loans from banks, SACCOs and microfinance institutions buy equipment and pay workers'],
  ['<b>Financial advice</b>: help with budgeting, investment and managing risk'],
  ['<b>Business insurance</b>: protects against theft, fire and other losses'],
  ['<b>Payment and collection systems</b>: mobile money and bank accounts make it easy to be paid and to pay suppliers'],
  ['<b>Savings for growth</b>: savings accounts keep money aside for future investment']]),
 ('5-2-government-and-business', 0, 'More reasons for government involvement', 'Why does the government get involved in business?', [
  ['To <b>advise producers and traders</b> and to <b>promote trade</b> and economic development'],
  ['To <b>protect consumers</b> from exploitation and to <b>prevent foreign dominance</b> of the economy'],
  ['To <b>create jobs</b> through projects such as electricity generation and to <b>attract foreign investment</b>'],
  ['To provide goods and services that private firms will not, or cannot, provide because of low profits, high risk or huge start-up capital, for example an airline']]),
 ('5-2-government-and-business', 1, 'Licensing and other ways', 'In what ways does the government get involved in business?', [
  ['<b>Licensing</b>: a licence is a document showing a business is allowed to operate. Reasons: to control the number of businesses, stop illegal ones, control goods entering and leaving the country, raise revenue, and make sure professionals meet requirements'],
  ['<b>Subsidies</b>: financial support to businesses, especially in important sectors such as agriculture'],
  ['<b>Nationalisation</b>: taking control of industries important to national interests'],
  ['<b>Enforcing standards</b> through bodies such as KEBS; <b>legislation</b> such as banning hawking in certain areas'],
  ['<b>Training</b> through seminars and courses, mainly by the Kenya Business Training Institute (KBTI); and <b>trade promotion</b> to encourage local people to enter business']]),
 ('5-2-government-and-business', 2, 'Why we pay taxes', 'Why is it important to pay taxes in Kenya?', [
  ['A <b>tax</b> is a compulsory payment to the government. <b>Taxation</b> is the process by which the Kenya Revenue Authority (KRA) collects it'],
  ['Taxes fund <b>government services</b> (schools, hospitals, roads, security), <b>economic development</b> and <b>social programmes</b>'],
  ['They support <b>economic stability</b>, <b>social security</b> such as pensions, and <b>job creation</b>'],
  ['They fund <b>law and order</b>, the <b>Sustainable Development Goals</b>, and help Kenya meet international commitments and attract foreign investment'],
  ['Paying taxes builds <b>national pride</b>: every citizen contributes to the development of the country']]),
 ('5-2-government-and-business', 4, 'Why comply with regulations', 'Why should businesses comply with government regulations?', [
  ['<b>Avoid penalties</b>: fines, closure or legal action'],
  ['<b>Build trust</b>: customers and investors trust a business that follows the rules'],
  ['<b>Ensure sustainability</b>: the business contributes to the social and environmental well-being of the community'],
  ['<b>Access government services</b>: compliance is needed to benefit from programmes, subsidies or support']]),
 ('5-3-business-plan', 0, 'Uses of a business plan', 'What is a business plan used for?', [
  ['<b>Guidance for start-ups</b>: it shows the steps to take and resources needed to launch'],
  ['<b>Funding and loans</b>: it is used to apply to banks, investors or government programmes'],
  ['<b>Tracking growth</b>: compare actual performance with goals and adjust'],
  ['<b>Risk mitigation</b>: it helps identify and plan for possible risks and challenges']]),
]

def plain(s): return re.sub(r'<[^>]+>', '', s)

def run():
    n = 0
    for fn, ti, title, rvh, steps in MORE:
        path = os.path.join(DIR, fn + '.json'); m = json.load(open(path, encoding='utf-8')); t = m['topics'][ti]
        nt = next((i for i in t['items'] if i['id'] == 'nc'), None) or next(i for i in t['items'] if i['id'] == 'nt'); rv = next(i for i in t['items'] if i['id'] == 'rv')['pages'][0]
        if any(p.get('title') == title for p in nt['pages']): continue
        guide = (m.get('hero') or 'amani')
        nt['pages'].append(card(title, guide, steps))
        rv['sections'].append({'t': 'q', 'h': rvh, 'kiq': False, 'b': [{'k': 'ul', 'items': [s[0] if len(s) == 1 else ' '.join(s) for s in steps]}]})
        json.dump(m, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); n += 1; print('added', fn, '-', title)
    print(n, 'pages added')

if __name__ == '__main__': run()
