"""Extra Grade 8 Social Studies content merged into existing modules; wording is our own.
Corrections to the notes: small scale maps show large areas with little detail and large scale maps show small areas in detail (the notes' scale ranges overlap);
mountain vegetation is described with the zones of Mt Kenya."""
EXTRA = {
('3-1', 1): dict(
  beats=[("Darwin's theory says living things changed slowly over millions of years from simple to complex forms. Three ideas explain this: mutation (changes in genes), natural selection (the fittest survive and have young) and adaptation (survivors fit their environment).",
          "Mutation, natural selection, adaptation", ["mutation: gene changes", "natural selection: the fittest survive", "adaptation: fit the environment", "slow change over millions of years"]),
         ("Stages of human evolution: Aegyptopithecus (Egypt, on four limbs, with a tail), Dryopithecus (Rusinga Island), Kenyapithecus or Ramapithecus (Fort Ternan, on two legs), Australopithecus, Homo habilis, Homo erectus, Homo sapiens and Homo sapiens sapiens, the modern human.",
          "Stages of human evolution", ["Aegyptopithecus, Dryopithecus", "Kenyapithecus (Fort Ternan)", "Australopithecus, Homo habilis", "Homo erectus, Homo sapiens"])],
  revs=[('tb', 'What marks each stage of human evolution?', ['Stage', 'Where found', 'Key feature'],
         [['Aegyptopithecus', 'Egypt', 'Four limbs, tail'], ['Dryopithecus', 'Rusinga Island, Kenya', 'Four limbs, larger canines'], ['Kenyapithecus', 'Fort Ternan, Kenya', 'Walked on two legs'], ['Homo habilis', 'Olduvai Gorge, Tanzania', 'Used tools, longer arms'], ['Homo erectus', 'Turkana Basin, Olduvai', 'Used fire, brain about 850 cm³'], ['Homo sapiens', 'Omo, Eliye Springs', 'Larger brain, upright']])],
  quiz=[("m", "Survival of the fittest is called:", "natural selection", ["mutation", "migration", "adaptation only"]),
        ("m", "Fossils of Kenyapithecus were found at:", "Fort Ternan", ["Taung", "Hadar", "Giza"]),
        ("t", "Homo erectus discovered the use of fire.", True)]),
('4-1', 1): dict(
  beats=[("The margin of a topographical map gives marginal information: the title, the map series and sheet number, the key, the scale, the compass direction, the grid reference system, the publisher, the copyright, and the edition, which tells when it was published.",
          "Marginal information", ["title and sheet number", "key and scale", "compass direction", "publisher, edition, copyright"])],
  quiz=[("m", "The part of the margin that explains the symbols is the:", "key", ["scale", "title", "edition"]),
        ("t", "The edition tells when the map was published.", True)]),
('4-1', 2): dict(
  beats=[("There are three kinds of scale. A statement scale is in words: 1 cm represents 100 km. A representative fraction or ratio scale is written as 1:50,000. A linear scale is a line or bar marked in map distance and ground distance. Small scale maps cover large areas with little detail; large scale maps cover small areas in detail.",
          "Statement, representative and linear scales", ["statement: 1 cm to 100 km", "RF: 1:50,000", "linear: a bar marked in km", "large scale = more detail"]),
         ("To measure a curved road or river, lay a string or the edge of paper along it, then straighten it against the scale. To find the area of an irregular shape, divide it into triangles and rectangles, or into strips of equal width, or count grid squares: whole squares plus half the number of part squares, each square being 1 km² on a 1:50,000 map.",
          "Distance and area of irregular shapes", ["curved line: string or paper strip", "divide into triangles and rectangles", "strips of equal width", "grid squares: full + half of part squares"])],
  worked=[("A forest covers 18 full grid squares and 19 part squares on a 1:50,000 map (1 square = 1 km²). Find its area.",
           [("Full squares: 18 × 1 km² = 18 km²", "Count each complete square."), ("Part squares: 19 ÷ 2 = 9.5", "Treat two part squares as one."), ("9.5 × 1 km² = 9.5 km²", "Area of the part squares."), ("18 + 9.5", "Add both areas.")], "Area = 27.5 km²")],
  quiz=[("m", "A scale written as 1:50,000 is a:", "representative fraction", ["statement scale", "linear scale", "key"]),
        ("m", "To measure the length of a winding river on a map we use:", "a piece of string", ["a compass", "a magnet", "a clock"]),
        ("t", "A large scale map shows a small area in much detail.", True)]),
('4-1', 3): dict(
  beats=[("Relief is the shape and height of the land. Contour lines join places of equal height. Concentric closed contours show a hill, widely spaced contours show gentle slopes or a plain, close contours show a steep slope, and contours that touch show a cliff. Hachures are short lines for steep slopes or depressions.",
          "Showing relief on a map", ["contours join equal heights", "hill: closed rings", "close together: steep; wide: gentle", "hachures: short lines for steep slopes"])],
  quiz=[("m", "Contour lines very close together show:", "a steep slope", ["a plain", "a lake", "a road"]),
        ("t", "Widely spaced contours show a gentle slope.", True)]),
('4-2', 2): dict(
  beats=[("Equatorial climate has high temperatures of about 26°C all year with a small daily range, high humidity, and heavy convectional rain of about 2,000 mm that falls mostly in the afternoon. Desert climate is hot and dry with very high evaporation, as in the Sahara, Nubian and Kalahari deserts.",
          "Equatorial and desert climates", ["equatorial: about 26°C all year", "convectional rain in the afternoon", "heavy rain, about 2,000 mm", "desert: hot, dry, high evaporation"]),
         ("Modified equatorial climate lies near large water bodies and has long rains from March to May and short rains from October to December. Modified tropical climate is found in the highlands such as the Ethiopian and Kenyan highlands, where altitude makes it cooler. Tropical climate has wet and dry seasons.",
          "Modified climates", ["long rains: March to May", "short rains: October to December", "highlands are cooler", "tropical: wet and dry seasons"])],
  quiz=[("m", "Rain that falls mostly in the afternoon in the equatorial region is:", "convectional rain", ["relief rain", "frontal rain", "snow"]),
        ("t", "The Sahara has a desert climate.", True)]),
('4-3', 2): dict(
  beats=[("Savannah vegetation is tall grassland with scattered trees such as acacia and baobab. Trees are deciduous and shed leaves in the dry season, and roots are deep. It has distinct wet and dry seasons and is home to elephants, giraffes and zebras. Tropical rainforest is evergreen, dense and has a canopy of hardwoods like mahogany.",
          "Savannah and rainforest", ["savannah: grass, acacia, baobab", "deciduous trees, deep roots", "rainforest: evergreen hardwoods", "emergent layer of giant trees"]),
         ("Vegetation changes with altitude on a high mountain such as Mt Kenya: savannah and farmland at the base, then montane forest, bamboo, heath and moorland with giant lobelia, and finally bare rock and snow near the peak. Mediterranean vegetation has thick bark and waxy leaves and grows citrus, olives and grapes.",
          "Mountain and Mediterranean vegetation", ["zones change with altitude", "forest, bamboo, moorland", "giant lobelia near the top", "Mediterranean: waxy leaves, olives"])],
  quiz=[("m", "A tree typical of savannah vegetation is:", "acacia", ["mahogany", "pine", "olive"]),
        ("t", "Vegetation on a high mountain changes as altitude increases.", True)]),
('4-4', 3): dict(
  beats=[("Historical sites such as Fort Jesus, Kilwa, Great Zimbabwe, the Giza pyramids, Meroe, Timbuktu and Robben Island earn foreign exchange, create jobs, preserve culture, architecture and history and are centres of research. Robben Island is a symbol of the struggle for human rights; Timbuktu keeps old manuscripts.",
          "Why sites matter", ["tourism earns foreign exchange", "jobs for local people", "preserve culture and architecture", "research and education"]),
         ("We conserve sites by cleaning and monitoring them, not writing on the walls, repairing worn parts carefully, obeying laws that govern them, and teaching the community to care for them. Careless visitors, pollution and weather can damage monuments.",
          "Conserving sites", ["clean and monitor", "never write on the walls", "repair with care", "laws and community awareness"])],
  quiz=[("m", "A way to conserve a historical site is:", "to avoid writing on its walls", ["to paint graffiti", "to remove bricks", "to ignore damage"]),
        ("t", "Tourism at historical sites earns a country foreign exchange.", True)]),
('5-3', 3): dict(
  beats=[("A global citizen is aware of the wider world and works to make it more peaceful, fair and sustainable. Responsibilities: respecting human rights and diversity, valuing others' dignity, supporting sustainable development and understanding global issues. Qualities: open-mindedness, empathy, courage and patience.",
          "Global citizen: responsibilities and qualities", ["respect human rights and diversity", "support sustainable development", "open-minded, empathetic", "courageous and patient"]),
         ("Wangari Maathai and Mahatma Gandhi both used non-violent action and civil disobedience, supported women's rights and tackled social problems: Maathai through the Green Belt Movement and tree planting, Gandhi in the struggle for India's independence. Both showed global citizenship.",
          "Maathai and Gandhi", ["non-violent resistance", "Maathai: Green Belt Movement", "Gandhi: India's independence", "both championed women's rights"])],
  revs=[('tb', 'How did Maathai and Gandhi respond to injustice?', ['Point', 'Wangari Maathai', 'Mahatma Gandhi'],
         [['Country', 'Kenya', 'India'], ['Method', 'Non-violent protest, tree planting', 'Non-violence, civil disobedience'], ['Issue', 'Deforestation, democracy, women’s rights', 'Poverty, caste, independence'], ['Result', 'Green Belt Movement, Nobel Peace Prize 2004', 'Led India to independence']])],
  quiz=[("m", "The movement started by Wangari Maathai is the:", "Green Belt Movement", ["Red Cross", "Boy Scouts", "Peace Corps"]),
        ("t", "Gandhi and Maathai both used non-violent methods.", True)]),
('2-1', 1): dict(
  beats=[("To find a need in the community we can hold class discussions, visit community centres, shelters and NGOs, conduct surveys with questionnaires, and study local news and social media. Then we choose the problem that matters most and that we can really help to solve.",
          "Finding community needs", ["class discussions", "field trips and interviews", "surveys and questionnaires", "news and social media"])],
  quiz=[("m", "A questionnaire is used in a:", "survey", ["map", "game", "treaty"]),
        ("t", "We should ask the community about its needs before planning a project.", True)]),
('3-6', 2): dict(
  beats=[("Non-violent ways of solving family conflict: negotiation to meet everyone's needs, problem-solving to find the cause and a lasting answer, mediation with a neutral third person, apologising, and forgiving. A peaceful family shares support, honest talk and quality time.",
          "Non-violent family conflict resolution", ["negotiation", "problem-solving", "mediation by a neutral person", "apology and forgiveness"])],
  quiz=[("m", "A neutral person who helps two sides reach agreement is a:", "mediator", ["judge only", "rival", "prosecutor"]),
        ("t", "Forgiveness helps restore peace in a family.", True)]),
('5-1', 2): dict(
  beats=[("The Legislature (Parliament: National Assembly and Senate) makes laws; the Executive (President, Deputy President, Cabinet) carries them out; the Judiciary (courts headed by the Chief Justice) interprets the law. They work together: the executive proposes, the legislature approves, the courts check that laws follow the constitution, and Parliament can impeach officials for serious misconduct.",
          "How the three arms work together", ["legislature makes laws", "executive implements them", "judiciary interprets them", "each arm checks the others"])],
  quiz=[("m", "The arm of government that interprets the law is the:", "Judiciary", ["Executive", "Legislature", "County assembly"]),
        ("t", "The Senate represents the counties.", True)]),
}
GLOSS = {
 '3-1': [("Mutation", "A change in the genes of a living thing."), ("Natural selection", "The survival and breeding of the fittest."), ("Adaptation", "A feature that helps a living thing survive in its environment.")],
 '4-1': [("Marginal information", "Facts printed in the margin of a map such as title, key, scale and edition."), ("Linear scale", "A bar on a map marked in ground distances."), ("Contour line", "A line joining places of equal height.")],
 '4-2': [("Convectional rain", "Rain from warm air rising, cooling and forming clouds, common in the afternoon at the equator.")],
}
