"""Extra Grade 8 Pre-Technical Studies content merged into existing modules; wording is our own (from the rationalised Grade 8 Pre-Technical Studies notes).
Corrections to the notes: first aid for burns uses cool running water for at least 20 minutes (the notes say both 10 and 20 minutes), and fire class labels differ between countries, so learners follow the labels on the local extinguisher."""
EXTRA = {
('1-1', 1): dict(
  beats=[("Common fire hazards: faulty or overloaded electrical wiring, unattended cooking and grease, faulty heaters and fires placed near combustible items, smoking materials on bedding, flammable liquids and gases such as petrol and cooking gas, combustible dust in workshops, arson and bush fires.",
          "Common fire hazards", ["electrical faults and overloading", "unattended cooking and grease", "heaters near combustibles, smoking", "flammable liquids, gas and dust"]),
         ("Prevent fire by fire risk assessments, storing flammable materials in labelled containers with ventilation, fire-resistant materials, smoke detectors and alarms, extinguishers and sprinklers, escape plans and drills, safe hot work with a fire-watcher, and good housekeeping: no litter, clear exits, materials returned to stores.",
          "Fire prevention measures", ["risk assessment and safe storage", "detectors, alarms, extinguishers", "escape plans and fire drills", "good housekeeping and clear exits"])],
  revs=[('tb', 'What causes fires and how are they prevented?', ['Cause', 'Prevention'],
         [['Faulty or overloaded wiring', 'Inspect wiring; do not overload sockets'], ['Unattended cooking', 'Never leave cooking; clean grease'], ['Heaters near combustibles', 'Keep a safe distance; service heaters'], ['Smoking in bed', 'Do not smoke in bed; use ashtrays'], ['Flammable liquids and gas', 'Store labelled, ventilated, away from heat'], ['Waste and clutter', 'Good housekeeping; clear escape routes']])],
  quiz=[("m", "The leading cause of home fires is:", "unattended cooking", ["rain", "wind", "moonlight"]),
        ("t", "Good housekeeping reduces the risk of fire.", True)]),
('1-1', 2): dict(
  beats=[("If your clothes catch fire: stop, drop, cover your face and roll to smother the flames, or smother them with a blanket, and move away from the heat. For a burn, cool it with cool running water for at least 20 minutes, remove rings and tight clothing, cover loosely with a clean dressing, never use ice, butter or creams, and get medical help for big or blistered burns.",
          "Stop, drop and roll; first aid for burns", ["stop, drop, cover, roll", "cool running water 20 minutes", "no ice, butter or creams", "cover loosely and get help"]),
         ("For smoke inhalation, move the person to fresh air and get medical help if breathing is difficult. Evacuate calmly: raise the alarm, assess the situation, use the nearest safe exit, crawl low under smoke, never use lifts, and go to the assembly point.",
          "Smoke and evacuation", ["fresh air for smoke inhalation", "raise the alarm", "crawl low under smoke", "assembly point; no lifts"]),
         ("Classes of fire by fuel: A ordinary materials such as wood and paper (water); B flammable liquids (foam or CO₂); C live electrical equipment (switch off power; use CO₂ or dry powder); D combustible metals (special powders). Fire is put out by cooling, isolating the fuel, or smothering to remove air.",
          "Classes of fire and ways of putting them out", ["A: wood, paper: water", "B: liquids: foam or CO₂", "C: electrical: power off first", "cool, isolate, smother"]),
         ("Safety equipment must be maintained: sprinklers inspected, alarms tested and batteries changed, extinguishers serviced yearly, easy to reach and clearly labelled. Schools should hold fire drills, keep exits clear and marked, and have an assembly area.",
          "Maintaining fire equipment", ["test alarms; replace batteries", "service extinguishers yearly", "keep exits marked and clear", "drills and an assembly area"])],
  revs=[('tb', 'Which extinguisher for which fire?', ['Class', 'Fuel', 'Put it out with'],
         [['A', 'Wood, paper, cloth', 'Water or foam'], ['B', 'Petrol, oil, paint', 'Foam, CO₂ or dry powder'], ['C', 'Live electrical equipment', 'Switch off power; CO₂ or dry powder'], ['D', 'Combustible metals', 'Special dry powder']]),
        ('ul', 'What are the three methods of putting out a fire?', ["<b>Cooling</b>: lower the temperature below the ignition point (water).", "<b>Isolation</b>: remove the fuel or block its supply.", "<b>Smothering</b> (asphyxiation): cut off oxygen with sand, a wet blanket or foam."])],
  prac=[("order", "Put in order: fire escape", ["Raise the alarm", "Assess the way out", "Crawl low under smoke", "Leave by the nearest safe exit", "Gather at the assembly point"])],
  quiz=[("m", "Using sand or a wet blanket to put out a fire is:", "smothering", ["cooling", "isolation", "ignition"]),
        ("m", "First aid for a burn includes:", "cool running water for at least 20 minutes", ["rubbing on butter", "applying ice", "bursting blisters"]),
        ("t", "Under smoke you should crawl low where the air is cleaner.", True)]),
('3-1', 1): dict(
  beats=[("A composite material combines two or more materials with different properties to make one that is stronger, lighter or more resistant. Common composites are reinforced concrete (concrete with steel bars), plywood, particle board, engineered bamboo, fibreglass, wood-plastic composite, carbon fibre reinforced plastic, papier-mâché and plastic-coated paper.",
          "Examples of composites", ["reinforced concrete", "plywood and particle board", "fibreglass, carbon fibre", "papier-mâché, coated paper"])],
  revs=[('tb', 'What are common composite materials made of?', ['Composite', 'Made of', 'Use'],
         [['Reinforced concrete', 'Concrete + steel bars', 'Buildings, bridges'], ['Plywood', 'Thin wood layers glued at angles', 'Furniture, doors'], ['Fibreglass', 'Glass fibre + plastic', 'Boats, water tanks'], ['Carbon fibre plastic', 'Carbon fibre + plastic', 'Sports equipment, aircraft parts'], ['Papier-mâché', 'Paper + adhesive', 'Crafts and models']])],
  quiz=[("m", "Reinforced concrete is concrete strengthened with:", "steel bars", ["sand only", "water", "paper"]),
        ("t", "Plywood is made by gluing thin layers of wood together.", True)]),
('3-1', 3): dict(
  beats=[("Careers in the plastics and fibreglass industry: a grinder breaks plastics into small pieces; a blow-moulding technician runs machines that shape plastic by blowing air; a patternmaker makes patterns; a mould maker makes precise moulds; a quality control technician checks dimensions and defects; assemblers, production supervisors and maintenance managers keep production running safely.",
          "Careers with composites and plastics", ["grinder; blow-moulding technician", "patternmaker; mould maker", "quality control technician", "assembler, supervisor, maintenance"]),
         ("Careers in the paper and printing industry: production operators and workers run and pack products, print technicians and press operators set up printers and presses, screen printers make stencils and prints, printers design books and labels, bindery operators bind books, and print managers supervise quality.",
          "Careers in paper and printing", ["production operator, press operator", "print technician, screen printer", "printer and bindery operator", "print manager"])],
  quiz=[("m", "A person who inspects finished plastic goods for defects is a:", "quality control technician", ["grinder", "driver", "cook"]),
        ("t", "Production supervisors plan work schedules and lead production staff.", True)]),
('3-2', 3): dict(
  beats=[("Careers related to ceramics include ceramic engineer, ceramic and glass designer, product designer, model maker, design studio assistant and lecturer in ceramic design. They design, model and make pottery, tiles, sanitary ware, glass and technical ceramics.",
          "Careers in ceramics", ["ceramic engineer", "ceramic and glass designer", "model maker, product designer", "design studio assistant, lecturer"])],
  quiz=[("m", "A person who designs pottery and glass articles is a:", "ceramic and glass designer", ["welder", "driver", "printer"]),
        ("t", "Ceramic engineers work with ceramic materials.", True)]),
}
GLOSS = {
 '1-1': [("Fire hazard", "Anything that can cause a fire or make one worse."), ("Housekeeping", "Keeping a workplace tidy and free of waste so that fires cannot spread."), ("Fire drill", "A practice of the fire escape plan.")],
 '3-1': [("Reinforced concrete", "Concrete strengthened with steel bars."), ("Plywood", "A board made of thin wood layers glued at different angles.")],
}
