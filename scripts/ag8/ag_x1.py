"""Extra Grade 8 Agriculture content merged into existing modules; wording is our own (from the rationalised Grade 8 Agriculture notes).
Corrections to the notes: examples of harvest maturity are given for Kenyan markets, and burning crop refuse is discouraged because it harms soil life and fertility."""
EXTRA = {
('1-1', 1): dict(
  beats=[("Soil conservation protects and manages soil so that it stays productive. Threats include chemical contamination from pesticides and toxic fertilisers, slash-and-burn farming that clears forest for short-term use, overgrazing and over-cutting of trees, and overuse of land.",
          "Threats to soil", ["chemical contamination", "slash and burn", "overgrazing and over-cutting", "overuse of land"]),
         ("Soil conservation keeps farming productive, protects biodiversity and habitats, keeps water clean by filtering it and stopping silt, stores carbon and so helps fight climate change, and reduces erosion that strips the fertile topsoil.",
          "Importance of soil conservation", ["sustains yields and food security", "protects ecosystems", "keeps water clean", "stores carbon, reduces erosion"])],
  quiz=[("m", "Burning and clearing forest for farmland is called:", "slash and burn", ["terracing", "mulching", "crop rotation"]),
        ("t", "Healthy soil helps to filter and clean water.", True)]),
('1-1', 2): dict(
  beats=[("More soil conservation methods: grass waterways, wide shallow channels with permanent grass where runoff gathers; stone lines and trash lines along the contour; bunds across the slope; contour ploughing; terraces; windbreaks of trees; strip cropping; cover crops; mulching; buffer strips; and crop rotation.",
          "Methods of soil conservation", ["grass waterways, stone lines, trash lines", "bunds, terraces, contour ploughing", "windbreaks and strip cropping", "cover crops, mulching, buffer strips"]),
         ("Conservation tillage reduces soil disturbance, as in no-till and minimum tillage. Nutrient management applies fertiliser according to soil tests to avoid runoff. Wetland restoration and re-establishing forest cover protect land from floods, and earthworms improve the soil by recycling nutrients and opening air channels.",
          "Tillage, nutrients, wetlands and earthworms", ["minimum tillage keeps structure", "test soil, then fertilise", "restore wetlands and forests", "earthworms loosen and enrich soil"])],
  revs=[('tb', 'How do the soil conservation methods work?', ['Method', 'How it works'],
         [['Grass waterway', 'Permanent grass in a channel slows runoff'], ['Stone or trash line', 'Slows runoff along the contour and traps soil'], ['Bund', 'An embankment across the slope that holds water'], ['Terrace', 'Level platforms on a steep slope'], ['Windbreak', 'Trees slow the wind and reduce wind erosion'], ['Cover crop and mulch', 'Protect the soil and add organic matter'], ['Crop rotation', 'Keeps fertility and reduces pests']])],
  quiz=[("m", "Trees planted across wind-exposed fields are called:", "windbreaks", ["bunds", "trash lines", "terraces"]),
        ("t", "Earthworms help to improve soil structure.", True)]),
('1-2', 1): dict(
  beats=[("Rainwater harvesting is collecting and storing rain instead of letting it run off, using roofs and gutters into tanks, or shallow pans, ponds and groundwater ponds lined with a membrane. It helps farms during dry seasons because rain-fed farming alone is unreliable.",
          "Rainwater harvesting", ["roof, gutters and tank", "shallow pans and ponds", "lined groundwater ponds", "water for dry seasons"]),
         ("Other techniques: sand dams across seasonal rivers store water in the sand; contour trenching or fanya juu traps runoff and silt; grey water from baths and sinks is reused on gardens; fog harvesting uses mesh nets in cold, misty areas to collect droplets into gutters and tanks.",
          "Sand dams, fanya juu, grey water, fog nets", ["sand dam: water stored in sand", "fanya juu: trench and bank on the contour", "grey water: bath and sink water", "fog nets in misty highlands"])],
  revs=[('tb', 'What are the water harvesting techniques?', ['Technique', 'What it does'],
         [['Roof and gutter', 'Collects rain into a tank'], ['Shallow pan or pond', 'Holds runoff for animals and irrigation'], ['Sand dam', 'Stores water in sand behind a dam in a river'], ['Fanya juu', 'Traps runoff and soil on a slope'], ['Grey water recycling', 'Reuses water from baths and sinks'], ['Fog harvesting', 'Net collects water droplets from fog']])],
  quiz=[("m", "A technique that uses trenches and soil banks along the contour is:", "fanya juu", ["fog harvesting", "grey water recycling", "sand dam"]),
        ("t", "Grey water can be reused to water crops.", True)]),
('2-1', 2): dict(
  beats=[("Square foot gardening divides a small raised bed into squares of one foot (30 cm) each, often a 4 by 4 foot bed of sixteen squares, so a small area gives a high yield. Choose a flat, sunny spot with 6 to 8 hours of sun, build a bed at least 6 inches (15 cm) deep, and fill it with soil mixed with compost.",
          "Square foot gardening", ["1 foot squares in a raised bed", "flat, sunny place", "bed at least 15 cm deep", "soil mixed with compost"]),
         ("Plant by size: one extra-large plant per square, four large, nine medium or sixteen small plants. For example one tomato vine, four lettuces, nine onions or sixteen radishes. Water each plant by hand, weed regularly, and check daily for pests.",
          "Plants per square", ["1 large vine per square", "4 cabbages or lettuces", "9 onions", "16 radishes"])],
  worked=[("A 4 ft by 4 ft square foot bed is full of radishes at 16 plants per square. How many radishes are in the bed?",
           [("Squares: 4 × 4", "Each square is one foot by one foot."), ("= 16 squares", "Count the squares."), ("16 squares × 16 radishes", "Sixteen small plants per square."), ("= 256 radishes", "Multiply.")], "256 radishes")],
  quiz=[("m", "How many onions go in one square foot?", "nine", ["one", "four", "sixteen"]),
        ("t", "A square foot garden is made up of squares 30 cm by 30 cm.", True)]),
('2-3', 1): dict(
  beats=[("A pest is any organism that damages crops. Pests include insects, birds, rodents, monkeys, nematodes and people. Insect pests are grouped by how they feed: biting and chewing (grasshoppers, locusts, termites, armyworms, beetles), piercing and sucking (aphids, whiteflies, mealybugs) and boring or burrowing (weevils, stem borers).",
          "Types of pests", ["insects, birds, rodents, monkeys", "chewing: locusts, armyworms", "sucking: aphids, whiteflies", "boring: weevils, stem borers"]),
         ("Pests cut yields, spoil the look and market value of produce, spread diseases, raise the cost of production and reduce income. Not all insects are pests: ladybirds, hoverflies, lacewings, ground beetles, spiders and praying mantises are beneficial because they eat pests.",
          "Effects and beneficial insects", ["lower yields and quality", "spread diseases", "extra cost to control", "beneficial: ladybirds, lacewings, spiders"])],
  revs=[('tb', 'How are insect pests classified?', ['Type', 'How they feed', 'Examples'],
         [['Biting and chewing', 'Bite plant parts', 'Locusts, armyworms, beetles'], ['Piercing and sucking', 'Suck sap through a proboscis', 'Aphids, whiteflies, mealybugs'], ['Boring', 'Burrow in stems, fruits or seeds', 'Weevils, stem borers']])],
  quiz=[("m", "An aphid is a:", "piercing and sucking insect", ["biting and chewing insect", "boring insect", "rodent"]),
        ("t", "Ladybirds are beneficial insects.", True)]),
('2-3', 2): dict(
  beats=[("Pests can be controlled by cultural, mechanical, biological, chemical and legal methods. Cultural control includes crop rotation, resistant varieties, clean cultivation, right planting dates, trap crops and destroying crop residues. Mechanical control includes hand-picking, traps, barriers and heat or cold treatment.",
          "Cultural and mechanical control", ["crop rotation, resistant varieties", "clean cultivation, trap crops", "hand-picking and traps", "barriers, heat or cold"]),
         ("Biological control uses natural enemies such as predators, parasites and diseases of the pest. Chemical control uses pesticides in several formulations, such as dusts, sprays, granules and baits, with safety rules. Legal control means quarantine and rules that stop pests from spreading.",
          "Biological, chemical and legal control", ["natural enemies of the pest", "pesticide dusts, sprays, granules", "follow safety rules", "quarantine and laws"])],
  quiz=[("m", "Planting a few rows of a crop the pest prefers, away from the main crop, is a:", "trap crop", ["cover crop", "windbreak", "hedge"]),
        ("t", "Quarantine is a form of legal pest control.", True)]),
}
GLOSS = {
 '1-1': [("Soil conservation", "Protecting and managing soil to stay productive."), ("Slash and burn", "Clearing and burning forest for short-term farmland."), ("Windbreak", "A row of trees or shrubs that slows the wind.")],
 '1-2': [("Sand dam", "A dam across a seasonal river that stores water in the sand."), ("Fanya juu", "A trench with the soil thrown uphill to form a bank, along the contour."), ("Grey water", "Used water from baths, sinks and washing.")],
 '2-3': [("Pest", "Any organism that damages crops."), ("Beneficial insect", "An insect that eats pests or helps pollinate."), ("Trap crop", "A crop planted to attract pests away from the main crop.")],
}
