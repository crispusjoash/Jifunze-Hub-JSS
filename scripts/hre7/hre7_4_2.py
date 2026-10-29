"""HRE Grade 7: 4.2 Festivals at Places of Worship"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-2", "Festivals at Places of Worship"
KIQ = ["How do festival celebrations at places of worship help in teaching moral values?", "Why is it important to celebrate festivals at places of worship?"]
OUT = [("a", "Outline the practices of Durga Pooja"), ("a", "Outline the practices of Ayambil"), ("b", "Illustrate the practices of Vesak and Gur Purab"), ("c", "Acknowledge the commonalities in the practices of the four faiths")]
GLOSS = [("Festival", "A special time of celebration for a community."), ("Durga Pooja", "A Hindu festival honouring Goddess Durga's victory of good over evil."), ("Ayambil", "A Jain practice of eating one simple meal a day without oil, salt, spices or sugar."), ("Vesak", "A Buddhist festival remembering the birth, enlightenment and passing of the Buddha."), ("Gur Purab", "A Sikh celebration of the birth anniversary of a Guru."),
         ("Langar", "A free community meal in a gurdwara.")]
T = [
 dict(name="Durga Pooja",
  beats=[("Durga Pooja is a Hindu festival that honours Goddess Durga, who defeated the demon Mahishasura. It shows the victory of good over evil. Hindus gather at the mandir (temple) or in decorated halls, where an image of the Goddess is worshipped with prayers, mantras, aarti, flowers and fasting.", "Durga Pooja", ["Honours Goddess Durga", "Victory over evil", "Prayers and aarti", "Flowers and fasting"]),
         ("The festival lasts several days and ends with the immersion of the image or celebrations of Vijayadashami. Families visit the temple, share prasad, sing and meet each other. It teaches courage, honesty, and that goodness finally wins. It also builds community.", "Practices", ["Several days", "Prasad shared", "Songs and meetings", "Teaches courage and goodness"])],
  prac=[("sort", "Is this part of Durga Pooja?", [("y", "Yes"), ("n", "No")], [("Prayers and aarti to the Goddess", "y"), ("Sharing prasad", "y"), ("Eating one meal without oil and salt", "n"), ("Lighting lanterns for the Buddha", "n")]), ("act", "Create", "Make an artwork showing good winning over evil.", ["Plan the picture.", "Draw the Goddess or a symbol.", "Show the victory.", "Explain it."])],
  rev=("ul", "Durga Pooja", ["Honours <b>Goddess Durga</b>.", "Shows <b>good over evil</b>.", "Practices: <b>prayers, aarti, prasad</b>.", "Teaches <b>courage and community</b>."], True),
  ex=("What does Durga Pooja teach? (2 marks)", "That good wins over evil; courage and honesty."),
  quiz=[("m", "Durga Pooja is a:", "Hindu festival", ["Jain festival", "Sikh festival", "Buddhist festival"]), ("m", "Durga defeated:", "Mahishasura", ["Krishna", "Dara Shikoh", "Neminath"]), ("t", "Prasad is shared during the festival.", True)]),
 dict(name="Ayambil",
  beats=[("Ayambil is a Jain practice of self-discipline. A person eats only one simple meal a day, boiled or plain food without oil, salt, spices, sugar, milk products or fruit and vegetables. Ayambil is kept especially during the Oli periods, twice a year, and is commonly done in the derasar or upashraya (Jain temple and hall).", "Ayambil", ["One simple meal", "No oil, salt, spices or sugar", "Oli periods twice a year", "At derasar or upashraya"]),
         ("The aim is to control the senses and desire for taste, to practise detachment and to purify the mind. Prayers, chanting and study go with the fast. It teaches self-control, gratitude for food and compassion for people who go hungry.", "Meaning", ["Control the senses", "Detachment", "Purify the mind", "Gratitude for food"])],
  prac=[("sort", "Is it part of Ayambil?", [("y", "Yes"), ("n", "No")], [("One plain meal a day", "y"), ("Food without oil or salt", "y"), ("A big feast with sweets", "n"), ("Chanting and study", "y")]), ("act", "Reflect", "Write how Ayambil can teach gratitude for food.", ["Think about hunger.", "Think about plain food.", "Write 3 lines.", "Share."])],
  rev=("ul", "Ayambil", ["A <b>Jain</b> self-discipline practice.", "<b>One plain meal</b> without oil, salt, spices or sugar.", "Aims at <b>self-control</b>.", "Teaches <b>gratitude and compassion</b>."], True),
  ex=("Describe the Ayambil meal. (2 marks)", "One simple meal a day without oil, salt, spices or sugar."),
  quiz=[("m", "Ayambil is practised by the:", "Jains", ["Sikhs", "Buddhists", "Christians"]), ("m", "Ayambil teaches:", "self-control", ["greed", "waste", "pride"]), ("t", "The meal includes plenty of sweets.", False)]),
 dict(name="Vesak and Gur Purab",
  beats=[("Vesak is the Buddhist festival held on the full moon of May. It remembers the birth, enlightenment and passing of the Buddha. Buddhists visit the vihara, bring flowers, light lamps and incense, listen to the Dhamma, meditate and decorate with lanterns. They also do kind acts, such as giving food and helping the poor.", "Vesak", ["Full moon of May", "Birth, enlightenment, passing", "Flowers, lamps, incense", "Acts of kindness"]),
         ("Gur Purab celebrates the birth anniversary of a Sikh Guru, especially Guru Nanak. Sikhs gather at the gurdwara for kirtan (hymn singing), the reading of the Guru Granth Sahib and langar, the free meal for all. Processions, called nagar kirtan, may pass through the streets. It teaches equality, service and devotion.", "Gur Purab", ["Birth of a Guru", "Kirtan and readings", "Langar for all", "Nagar kirtan"])],
  prac=[("match", "Match the festival", [("Vesak", "Lanterns and the Buddha's life"), ("Gur Purab", "Kirtan and langar at the gurdwara"), ("Durga Pooja", "Aarti to the Goddess"), ("Ayambil", "One plain meal")]), ("act", "Illustrate", "Draw the main practices of Vesak or Gur Purab.", ["Choose a festival.", "Draw the place of worship.", "Show two practices.", "Explain the value."])],
  rev=("ul", "Two festivals", ["<b>Vesak</b>: Buddha's birth, enlightenment, passing.", "<b>Gur Purab</b>: birth of a Guru.", "Both include <b>prayer, giving and community</b>.", "Both promote <b>kindness and service</b>."], True),
  ex=("What is langar? (1 mark)", "A free meal shared by everyone at the gurdwara."),
  quiz=[("m", "Vesak is celebrated by:", "Buddhists", ["Jains", "Hindus", "Sikhs only"]), ("m", "Langar is at the:", "gurdwara", ["vihara", "derasar", "mandir"]), ("t", "Gur Purab celebrates the birth of a Guru.", True)]),
 dict(name="What the Festivals Share",
  beats=[("The four festivals, Durga Pooja, Ayambil, Vesak and Gur Purab, are held at places of worship: the mandir, derasar or upashraya, vihara and gurdwara. In each, people pray, listen to teachings, share food or give to others, and behave with respect. Each festival teaches moral values such as courage, self-control, kindness and equality.", "Common Practices", ["Places of worship", "Prayer and teaching", "Sharing and giving", "Moral values"]),
         ("Knowing what the faiths share helps us respect one another and live together peacefully. Learners can attend a festival with permission, talk to a resource person and make artwork showing the common ideas. Respect for other faiths builds community and national unity.", "Respect", ["Learn from each other", "Visit with permission", "Show common ideas in art", "Unity and peace"])],
  prac=[("sort", "Common to all four festivals?", [("y", "Yes"), ("n", "No")], [("Prayer or worship", "y"), ("Sharing and kindness", "y"), ("Anger towards other faiths", "n"), ("Learning moral values", "y")]), ("act", "Artwork", "Create artwork showing what the four faiths' festivals have in common.", ["List common practices.", "Choose symbols.", "Draw them together.", "Explain to class."])],
  rev=("ul", "Commonalities", ["All are held at <b>places of worship</b>.", "All include <b>prayer, teaching and sharing</b>.", "All teach <b>moral values</b>.", "Respecting others builds <b>unity</b>."], True),
  ex=("State two things common to the four festivals. (2 marks)", "They are held at places of worship; they include prayer and teach moral values (also sharing)."),
  quiz=[("m", "The festivals are held at:", "places of worship", ["the market", "the stadium", "the farm"]), ("t", "The four faiths share moral values.", True), ("t", "We should not learn about other faiths.", False)])
]
GAME = [("Hindu festival honouring Durga", "durga pooja"), ("Jain practice of one plain meal", "ayambil"), ("Buddhist festival of the full moon of May", "vesak"), ("Free meal in the gurdwara", "langar")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='amani')
