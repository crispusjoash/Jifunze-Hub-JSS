"""Arabic Grade 9: 3.8 Guided Writing, Imaginative composition (weather and environment)"""
from _h import *

ID, TITLE = "3-8", "Imaginative Composition: Weather"
KIQ = ["How do you make a composition creative?"]
OUT = [("a", "Gather key ideas about the weather and what people do in it"), ("b", "Compose an imaginative text about the weather"), ("c", "Embrace creativity in writing")]
GLOSS = [("خيال (khayal)", "Imagination."), ("قصة خيالية (qissa khayaliyya)", "An imaginative story."), ("موسم (mawsim)", "A season."), ("Setting", "The time and place of a story."), ("Plot", "The events of a story in order."), ("Vivid", "Full of detail so that the reader can picture it.")]

T = [
 tp("Gathering Ideas on Weather",
    ("Watch a video about weather and note what people do in each weather. In the rain: يحمل الناس المظلات, people carry umbrellas. In the sun: نلبس القبعات, we wear hats. In the cold: نلبس المعاطف, we wear coats.", "Weather and people", "المطر: umbrellas|الشمس: hats|البرد: coats|list activities"),
    ("Seasons: الصيف summer, الشتاء winter, الربيع spring, الخريف autumn. Kenya has long rains and short rains. Gather ideas in a chart: weather, how it feels, what people do, how people feel.", "Idea chart", "الصيف والشتاء: summer, winter|رعد: thunder|برق: lightning|use the five senses"),
    ("Word", [("رعد", "Thunder"), ("برق", "Lightning"), ("مظلة", "Umbrella"), ("معطف", "Coat")]),
    ("Idea chart", "Collect ideas about a rainy day.", "Write what you see.|Write what you hear.|Write what people do.|Write how people feel."),
    ("How do you gather ideas for a composition?", "Observe the <b>weather</b> with the senses.|Note what people <b>do</b>.|Make a <b>chart</b> of ideas."),
    ("Write the Arabic word for lightning. (1 mark)", "برق (barq)."),
    (("In the cold, we wear:", "معاطف", "قبعات|مظلات|نظارات"), ("رعد means:", "thunder", "lightning|rain|wind"), ("The senses can give ideas for writing.", True))),
 tp("Writing an Imaginative Story",
    ("An imaginative story has a setting, characters and a plot. Setting: يوم ممطر في القرية. Characters: طفل صغير اسمه عمر. Plot: خرج عمر إلى الحقل فجاء المطر والرعد. ركض إلى الشجرة ثم رأى قوس قزح, he saw a rainbow.", "Story parts", "setting: a rainy day|characters: Omar|problem: thunder and rain|ending: a rainbow"),
    ("Make the story vivid. Do not just say الجو ممطر; say انهمر المطر بغزارة وملأ الطريق ماء, the rain poured and filled the road with water. Use adjectives and verbs that show action.", "Vivid writing", "show, do not just tell|use strong verbs|write in order|add a title"),
    ("Part", [("الزمان والمكان", "Setting"), ("الشخصيات", "Characters"), ("الحدث", "Plot"), ("الخاتمة", "Ending")]),
    ("Write a story", "Write a short rainy-day story.", "Choose the setting.|Name a character.|Add a problem.|Write the ending."),
    ("How do you make a composition creative?", "Use <b>imagination</b>.|Add <b>vivid</b> details.|Include a <b>problem</b> and an ending."),
    ("Say in Arabic: rainbow. (1 mark)", "قوس قزح (qaws quzah)."),
    (("The ending of a story in Arabic is:", "الخاتمة", "الشخصيات|العنوان|المطر"), ("A vivid story gives:", "detail the reader can picture", "no details|only a title|only names"), ("A story needs a setting.", True))),
 tp("Embracing Creativity",
    ("Be creative. Try changing the story: what if the rainbow could speak? What if the storm were a giant? Imagination makes writing fun, and new ideas make your work special. Keep an ideas notebook, and write whenever an idea comes to you.", "Be creative", "ask what if|try a new ending|keep an ideas notebook|write whenever you can"),
    ("Share stories in class and give praise first. Then suggest one detail to add. Display the stories under the heading قصصنا الخيالية, our imaginative stories.", "Share and celebrate", "read stories aloud|praise first|suggest one detail|add an environment message"),
    ("Idea", [("ماذا لو؟", "What if?"), ("خيال", "Imagination"), ("قصصنا", "Our stories"), ("رسالة", "A message")]),
    ("Share", "Share your story with the class.", "Read aloud.|Listen to feedback.|Add one detail.|Display your story."),
    ("Why do we embrace creativity in writing?", "It makes writing <b>fun</b>.|It gives <b>new</b> ideas.|It helps us to <b>express</b> ourselves."),
    ("Say in Arabic: imagination. (1 mark)", "خيال (khayal)."),
    (("ماذا لو means:", "what if", "who is|where is|how many"), ("Praise should come:", "first", "never|last only|as a joke"), ("There is only one right way to be creative.", False))),
]
GAME = [("Imagination, in Arabic", "khayal"), ("Thunder, in Arabic", "ra'd"), ("Winter, in Arabic", "shita'"), ("The time and place of a story", "setting")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
