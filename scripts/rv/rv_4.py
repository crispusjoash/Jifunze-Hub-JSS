"""Strand 4 revision notes: 4.1 Holding tools, 4.2 Driving tools, 4.3 Project"""

def build(h):
    Q, P, UL, OL, TB, BOX, FIG, LAB, GAL, DIA = (h[k] for k in ('Q', 'P', 'UL', 'OL', 'TB', 'BOX', 'FIG', 'LAB', 'GAL', 'DIA'))
    R = {}

    # ===================================================== 4.1 HOLDING TOOLS
    R['4-1', 't1'] = [
        Q('What are holding tools?',
          P('<b>Holding tools</b> are tools that <b>grip, clamp or support</b> an object while we work on it or move it.'),
          UL('They keep the work <b>still and steady</b>, so we can saw, drill, file or glue it accurately.', 'They <b>protect our hands</b> from heat, sharp edges and splinters.', 'They <b>free both hands</b> for the job, so we work safely.', 'We use them every day: at <b>home, on the farm, in workshops and in offices</b>.'),
          BOX('Holding tools do not strike or turn. That is the job of <b>driving tools</b> such as the hammer, screwdriver and spanner.')),
        Q('Which holding tools are used in day-to-day life?',
          GAL('Meet the holding tools', 'Common holding tools'),
          TB(['Tool', 'What it does', 'Everyday examples'],
             ['<b>Pliers</b>', 'Two jaws joined at a pivot; grip, bend, twist and cut wire', 'Electrical work, wire work, repairs'],
             ['<b>G-clamp</b>', 'G-shaped frame with a screw; presses pieces together or holds work still', 'Holding glued wood while the glue dries'],
             ['<b>Bench vice</b>', 'Bolted to a bench; its jaws hold work firmly', 'Sawing, filing or drilling wood and metal'],
             ['<b>Tongs</b>', 'Two long arms for lifting hot or small items', 'Moving hot charcoal in the kitchen or a workshop'],
             ['<b>Bulldog clip</b>', 'A spring clip that holds light items', 'Holding papers together'])),
        Q('What are the parts of a pair of pliers?',
          LAB('Parts of a pair of pliers')),
    ]
    R['4-1', 't2'] = [
        Q('How do you select holding tools for performing given tasks?',
          DIA('flow', 'Questions to ask before choosing a holding tool', steps=['What is the task? What must be held, and for how long?', 'What are the size and shape of the work?', 'What is the material: wood, metal, paper or food?', 'Is there heat or danger to the hands?', 'Is the tool in good condition and does it fit your hand?'], col='b'),
          TB(['Task', 'Best holding tool', 'Why'],
             ['Pick up hot charcoal', '<b>Tongs</b>', 'Your hand stays far from the heat'],
             ['Hold glued pieces of wood together', '<b>G-clamp</b>', 'Presses the pieces together while the glue dries'],
             ['Hold a big plank while sawing', '<b>Bench vice</b>', 'Holds big work firmly on the bench'],
             ['Bend or cut thin wire', '<b>Pliers</b>', 'Grip small, thin work and cut wire'],
             ['Keep papers together', '<b>Bulldog clip</b>', 'A light clip for light items'])),
    ]
    R['4-1', 't3'] = [
        Q('How do you use pliers?',
          OL('Open the jaws a little wider than the work, then <b>close them on it</b>.', 'Grip the wire firmly and <b>bend it slowly</b>.', 'Cut wire with the <b>cutting edge near the pivot</b>.', 'Hold the loose end so that it does not fly off.', 'Use <b>insulated pliers</b> for electrical work, with the power off.', 'Wear <b>goggles</b> when you cut wire.'),
          BOX('Do not use pliers as a hammer: the pivot can crack.', 'Warning')),
        Q('How do you use a G-clamp?',
          DIA('flow', 'Using a G-clamp', steps=['Put the two glued pieces together on the bench', 'Put a scrap of wood between each jaw and the work', 'Fit the clamp over the pieces', 'Turn the handle to tighten until the pieces are held firmly', 'Leave it until the glue dries, then loosen the handle'], col='g'),
          LAB('Parts of a G-clamp')),
        Q('How do you use a bench vice?',
          OL('Fix the vice <b>securely to a strong bench</b>.', 'Open the jaws, put the work in, and <b>turn the handle</b> to close the jaws on it.', 'Protect soft work with <b>scrap wood</b> between the jaws.'),
          BOX('Never hammer on the vice or its handle, and do not over-tighten it.', 'Warning')),
        Q('How do you use tongs and clips?',
          UL('Hold tongs <b>near the end of the arms</b> and grip the item firmly.', 'Keep your <b>face and body away</b> from hot items.', 'Wear <b>gloves and goggles</b>.', 'Put hot items down on a <b>heat-proof surface</b>.', 'Check that a clip grips firmly before you let go.')),
    ]
    R['4-1', 't4'] = [
        Q('How do you care for holding tools?',
          OL('<b>Clean</b> tools after use: wipe off dust, glue and dirt.', '<b>Dry</b> them well, because damp causes rust.', '<b>Oil</b> the pivot, screw and moving parts lightly.', '<b>Check</b> for cracks, loose joints and damaged grips, and report them.', '<b>Never misuse</b> a tool: no hammering with pliers, no prying with a clamp.')),
        Q('How are holding tools stored safely?',
          UL('Keep tools in a <b>toolbox or on a rack</b>, each in its place.', 'Store them in a <b>dry place</b>, away from rain and damp.', 'Hang heavy or sharp tools safely, <b>out of reach of small children</b>.', 'Return them after use so they are not lost.')),
    ]
    R['4-1', 't5'] = [
        Q('How are holding tools used in day-to-day life?',
          UL('They <b>keep work steady</b>, so we cut, drill and join accurately.', 'They <b>protect our hands</b> from heat, sharp edges and splinters.', 'They <b>free both hands</b> to work.', 'They help us at <b>home, on the farm and in workshops</b>.', 'They help us work <b>faster</b> and make <b>better items</b>.'), kiq=True),
    ]

    # ===================================================== 4.2 DRIVING TOOLS
    R['4-2', 't1'] = [
        Q('What are driving tools?',
          P('<b>Driving tools</b> are tools that <b>strike, turn or drive</b> something into place.'),
          UL('They <b>drive nails</b>, <b>turn screws</b> and <b>tighten nuts and bolts</b>.', 'Some also <b>mark or sink</b> metal and nails (punches).', 'We use them at home, in workshops, on the farm and in garages.')),
        Q('Which driving tools are used in day-to-day life?',
          GAL('Meet the driving tools', 'Common driving tools'),
          TB(['Tool', 'What it does'],
             ['<b>Hammer</b>', 'Drives nails into wood; the claw pulls nails out'],
             ['<b>Mallet</b>', 'A large wooden head that taps chisels and joints without damaging them'],
             ['<b>Screwdriver</b>', 'Flat-blade for slotted screws, cross-head for cross-slotted screws'],
             ['<b>Spanner</b>', 'Fits a nut or bolt head to tighten or loosen it'],
             ['<b>Punch</b>', 'A centre punch marks metal before drilling; a nail punch sinks nail heads'])),
        Q('What are the parts of a claw hammer and a mallet?',
          LAB('Parts of a claw hammer'), LAB('A wooden mallet')),
        Q('What are the parts of a centre punch, a spanner and a screwdriver?',
          LAB('A centre punch'), LAB('A double-ended open spanner'), LAB('A screwdriver')),
    ]
    R['4-2', 't2'] = [
        Q('How do you select driving tools for performing given tasks?',
          UL('Match the tool to the <b>fastener</b>: nail, screw, nut or bolt.', 'Match the <b>size</b>: the tip or jaws must fit snugly.', 'Think about the <b>material</b>: use a mallet to avoid damaging wood.', 'Think about the <b>force</b> needed, and use a tool in good condition.'),
          TB(['Task', 'Driving tool'],
             ['Drive a nail into wood', 'Claw hammer'],
             ['Pull out a nail', 'Claw of a hammer'],
             ['Tap a wooden joint or chisel', 'Mallet'],
             ['Tighten a cross-head screw', 'Cross-head screwdriver'],
             ['Tighten a nut', 'Spanner of the right size'],
             ['Mark metal before drilling', 'Centre punch and hammer'],
             ['Sink a nail head below the surface', 'Nail punch'])),
    ]
    R['4-2', 't3'] = [
        Q('How do you use a hammer safely?',
          OL('Hold the handle <b>near the end</b> and keep your eye on the nail head.', 'Start with <b>light taps</b>, then use firmer blows.', 'Strike <b>squarely</b> with the face; a slanting blow bends the nail.', 'Hold small nails with <b>pliers</b> to protect your fingers.', 'Wear <b>goggles</b> and check that the head is tight on the handle.'),
          LAB('Builders hammering at a school site')),
        Q('How do you use a screwdriver and a spanner?',
          UL('Choose the <b>right type and size</b> of screwdriver for the screw.', 'Press firmly in line with the screw and turn <b>clockwise to tighten</b>.', 'Hold the work in a <b>vice or clamp</b>, not in your hand.', 'Never use a screwdriver as a chisel or lever.', 'Use a spanner that <b>fits snugly</b> and <b>pull it towards you</b>, rather than push.', 'Do not slip a pipe over the handle to get extra force.'),
          LAB('An adjustable spanner')),
        Q('How do you use a mallet and punches?',
          UL('Use a mallet to tap <b>chisels and wooden joints</b>, not to hit metal.', 'Hold a centre punch <b>upright</b> on the mark and strike its top with a hammer.', 'Use a nail punch to sink a nail head slightly below the wood surface.', 'Wear <b>goggles</b>: chips can fly from a struck punch.', 'Replace a <b>mushroomed</b> punch head.')),
    ]
    R['4-2', 't4'] = [
        Q('How do you care for driving tools?',
          UL('Check handles for <b>cracks</b> and keep the heads <b>tight</b>.', 'Replace <b>mushroomed or chipped</b> heads and tips.', '<b>Wipe and dry</b> tools after use to stop rust.', '<b>Oil metal parts</b> lightly; keep wooden handles dry.', 'Keep screwdriver tips square and clean; do not misuse them.')),
        Q('How are driving tools stored safely?',
          UL('Store in a <b>toolbox or on a rack</b>, tips and heads protected.', 'Keep tools <b>dry</b> and away from damp.', 'Store heavy and sharp tools <b>low and safe</b>.', 'Do not leave tools on the floor where people can trip or step on them.', '<b>Report</b> damaged tools and do not use them.')),
    ]
    R['4-2', 't5'] = [
        Q('How are driving tools used in day-to-day life?',
          UL('They let us <b>build and repair</b> furniture, houses and machines.', 'They <b>save effort</b>: a hammer or spanner gives far more force than our hands.', 'They make <b>strong, neat joints</b> with nails, screws and bolts.', 'They are used in trades and farms such as <b>carpentry, mechanics and building</b>.', 'They help us make items that <b>solve problems</b> in the community.'), kiq=True),
    ]

    # ===================================================== 4.3 PROJECT
    R['4-3', 't1'] = [
        Q('How do you identify a problem in the locality that can be solved?',
          OL('Look around the <b>school, home and village</b> for things that are untidy, broken or missing.', '<b>Ask</b> classmates, teachers and neighbours what is difficult for them.', '<b>List</b> the problems you find.', 'Pick problems you can solve with the <b>skills and tools</b> you have learned.', 'Check that a solution is <b>safe, affordable and possible with local materials</b>.')),
        Q('What are examples of problems we can solve?',
          TB(['Problem', 'Item that can solve it'],
             ['Shoes piled up outside the classroom', 'Shoe rack'],
             ['Loose notices blowing around', 'Notice board'],
             ['Tools lying on the ground', 'Tool rack'],
             ['A broken bench', 'Repair with planks and nails'],
             ['Litter everywhere', 'Wooden litter bins'],
             ['Seedlings eaten by animals', 'Protective frame'])),
    ]
    R['4-3', 't2'] = [
        Q('How do you select an item that can be made to solve the problem?',
          DIA('flow', 'Choosing the item to make', steps=['Brainstorm: write down many ideas without judging them', 'Search books or the internet for similar items', 'Ask people who use or make such items', 'Discuss each idea in your group', 'Choose one item to make'], col='p')),
        Q('How do you choose the best item?',
          TB(['Ask yourself', 'Why it matters'],
             ['Does it solve the problem?', 'The item must meet the need'],
             ['Can we make it from local materials?', 'Materials must be easy to find'],
             ['Is it affordable and can we finish in time?', 'Cost and time limit what we can do'],
             ['Is it safe to make and to use?', 'Safety comes first'],
             ['Do we have the skills and tools?', 'We must be able to make it'],
             ['Is it strong, useful and attractive?', 'A good item is well made and pleasant to use'])),
        Q('What does a solution look like?',
          LAB('A shoe rack in use')),
    ]
    R['4-3', 't3'] = [
        Q('How do you plan before making the item?',
          OL('Make a clear <b>sketch with measurements</b>.', 'Write a <b>cutting list</b>: the pieces of wood, their sizes and numbers.', 'List the <b>materials and tools</b> you need.', 'Check which materials are <b>available locally</b>.', 'Work out the <b>cost</b> and plan your <b>time</b>.', 'Share <b>roles</b> fairly if you work in a group.')),
        Q('How do you make the item safely?',
          DIA('flow', 'Making the item', steps=['Wear goggles and keep the workspace tidy', 'Hold the work steady with a clamp or vice', 'Measure twice, mark carefully, then saw along the line', 'Join with glue and nails using a hammer correctly', 'Sand rough edges and finish with paint or varnish', 'Reuse off-cuts and put waste in the right place'], col='g')),
        Q('How do you use resources wisely?',
          UL('Use <b>locally available materials</b>, such as local softwood.', 'Buy <b>only what you need</b>, to avoid waste.', '<b>Reuse</b> off-cuts and old wood where it is safe.', 'Handle waste correctly: <b>sort it and dispose of it properly</b>.', '<b>Care for tools</b> and return them clean.')),
    ]
    R['4-3', 't4'] = [
        Q('How are skills acquired in Pre-Technical Studies used to solve problems in the community?',
          DIA('hub', 'Skills used in a project', centre='Project', items=['Safety with tools and materials (Strand 1)', 'Drawing: oblique sketches of the item (Strand 2)', 'Visual programming: a reminder or a checklist (Strand 2)', 'Choosing wood and handling waste (Strand 3)', 'Using holding and driving tools safely (Strand 4)', 'Budgeting, costing and selling (Strand 5)'], col='b'),
          UL('We <b>identify a real problem</b> and plan a solution.', 'We use <b>drawing skills</b> to sketch the item.', 'We use knowledge of <b>materials and tools</b> to make it safely.', 'We handle <b>waste responsibly</b> and use local materials wisely.', 'We use <b>budgeting</b> to cost and price the item.', 'We <b>present</b> the result and use feedback to improve, so that the community benefits.'), kiq=True),
        Q('How do you present your item for feedback?',
          OL('Show the finished item and say <b>what problem it solves</b>.', 'Explain the <b>materials, tools and cost</b>.', '<b>Demonstrate</b> how it is used safely.', '<b>Listen</b> to feedback politely, and write it down.', '<b>Improve</b> the item, using the suggestions.', '<b>Thank</b> everyone who helped.')),
    ]
    return R
