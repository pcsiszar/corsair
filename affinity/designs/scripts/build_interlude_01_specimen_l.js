// ============================================================================
// CORSAIR CORE RULEBOOK — INTERLUDE I: MUNICIPAL ROADBLOCK (SPECIMEN L)
// Centered Single-Column Literary Layout (1750 px measure on 300 DPI A4)
// ============================================================================

const { Application } = require('/application.js');
const { Document, NewDocumentOptions, RasterFormat, ColourSpaceType } = require('/document.js');
const { FontFamily } = require('/fonts.js');
const { GlyphAtts } = require('/glyphatts.js');
const { ParagraphAtts, ParagraphAlignXType } = require('/paragraphatts.js');
const { StoryBuilder } = require('/storybuilder.js');
const { Bitmap } = require('/rasterobject.js');
const { Rectangle, Transform } = require('/geometry.js');
const { Shape, ShapeType, ShapeCornerType } = require('/shapes.js');
const { ShapeNodeDefinition, FrameTextNodeDefinition, ImageNodeDefinition } = require('/nodes.js');
const { RGBA8, Gradient, ColourStop } = require('/colours.js');
const { FillDescriptor, GradientFill, GradientFillType, BlendMode } = require('/fills.js');
const { OuterShadowLayerEffect } = require('/layereffects.js');
const { Selection } = require('/selections.js');
const { DocumentCommand } = require('/commands.js');
const { LTRB } = require('/documentproperties.js');

const AST = {"id": "interlude_01_municipal_roadblock", "type": "interlude", "part": null, "chapter_number": null, "title": "Municipal Roadblock", "afpub": "affinity/chapters/01b_Interlude_Municipal_Roadblock.afpub", "layout": "single_column", "total_words": 2397, "estimated_2col_pages": 4.4, "sections": [{"source_file": "interludes/01_municipal_roadblock.md", "word_count": 2397, "blocks": [{"type": "heading", "level": 1, "text": "Municipal Roadblock", "runs": [{"style": "regular", "text": "Municipal Roadblock"}]}, {"type": "paragraph", "text": "*A Corsair Story*", "runs": [{"style": "italic", "text": "A Corsair Story"}]}, {"type": "paragraph", "text": "More than 500 years ago, this moon was a perfectly suitable place for life, except without all the luxuries that civilization has come to know. Then a couple of ships offloaded their denizens and they quickly took to filling the gap. Mind you, it wasn't easy, but the fruits of their labor were now fully realized with picturesque cities dotting the landscape, with one being even more picturesque than the rest: Crossroads.", "runs": [{"style": "regular", "text": "More than 500 years ago, this moon was a perfectly suitable place for life, except without all the luxuries that civilization has come to know. Then a couple of ships offloaded their denizens and they quickly took to filling the gap. Mind you, it wasn't easy, but the fruits of their labor were now fully realized with picturesque cities dotting the landscape, with one being even more picturesque than the rest: Crossroads."}]}, {"type": "paragraph", "text": "It had the good fortune of being the first, and with a lot of things, that is usually all the advantage you need. But next to that, they had a special variety of local fauna that was very keen on giving society all the help it needed and more to trudge along. This fauna with a heart of gold was called Goldheart. For all intents and purposes, it had the body of a dragon, a mythical giant lizard with wings that could fly and breathe fire, strangely enough appearing in almost all the mythologies of the Newcomer races. This one could do all that plus more; for one, it could fly off to space if it wanted to, and keep being jolly well alive.", "runs": [{"style": "regular", "text": "It had the good fortune of being the first, and with a lot of things, that is usually all the advantage you need. But next to that, they had a special variety of local fauna that was very keen on giving society all the help it needed and more to trudge along. This fauna with a heart of gold was called Goldheart. For all intents and purposes, it had the body of a dragon, a mythical giant lizard with wings that could fly and breathe fire, strangely enough appearing in almost all the mythologies of the Newcomer races. This one could do all that plus more; for one, it could fly off to space if it wanted to, and keep being jolly well alive."}]}, {"type": "paragraph", "text": "But for some strange reason it preferred to keep the Newcomers company. He derived some sort of strange, twisted pleasure from seeing the smallfolk flourish around him, and giving them a nudge in the right direction when they needed it. His favorite pastime, and this is what really had people confused, was engaging in bureaucracy. If you asked Goldheart, he would say that there's beauty in seeing people debate even the most mundane of things, especially if it was for the good of society, or so they believed. He likened it to watching someone try to fold a legal document into an origami so that you could read a haiku off the back of a paper swan. Try being the operative word, but there was beauty even in the attempt.", "runs": [{"style": "regular", "text": "But for some strange reason it preferred to keep the Newcomers company. He derived some sort of strange, twisted pleasure from seeing the smallfolk flourish around him, and giving them a nudge in the right direction when they needed it. His favorite pastime, and this is what really had people confused, was engaging in bureaucracy. If you asked Goldheart, he would say that there's beauty in seeing people debate even the most mundane of things, especially if it was for the good of society, or so they believed. He likened it to watching someone try to fold a legal document into an origami so that you could read a haiku off the back of a paper swan. Try being the operative word, but there was beauty even in the attempt."}]}, {"type": "paragraph", "text": "As it happens, Goldheart was enjoying this most mundane of pastimes, watching over a municipal council meeting in Crossroads, where an intense debate was being held over the construction of new rail lines leading from the city towards the outskirts, where the major industrial buildings were. Crossroads made it a point not to mix heavy industry with day-to-day living spaces, and kept the two as far from each other as possible, but the price for that was long commutes. The point of debate was whether to pay a significant sum of money to help cut that time down for thousands of people, or spend the money somewhere else. Or keep it for a rainy day.", "runs": [{"style": "regular", "text": "As it happens, Goldheart was enjoying this most mundane of pastimes, watching over a municipal council meeting in Crossroads, where an intense debate was being held over the construction of new rail lines leading from the city towards the outskirts, where the major industrial buildings were. Crossroads made it a point not to mix heavy industry with day-to-day living spaces, and kept the two as far from each other as possible, but the price for that was long commutes. The point of debate was whether to pay a significant sum of money to help cut that time down for thousands of people, or spend the money somewhere else. Or keep it for a rainy day."}]}, {"type": "paragraph", "text": "At the head of the chamber sat Jesse Haddon, Speaker of the Crossroads Council. Jesse was fifty-eight years old, which was old enough to know that the universe was enormously large, profoundly strange, and mostly interested in generating paperwork. He sat behind a heavy cedar table that he had planed and varnished with his own two hands thirty years ago, watching the afternoon light slowly fade through the high arched windows. Outside, the twin world of Nimbus—a swirling sphere of purple and gold sixty thousand miles across—was casually drifting toward the sun. In about twenty minutes, it would block the light entirely. The thirty-hour day would pause, the valley would plunge into a sudden, freezing twilight, and the gas lamps out in the square would click on for *The Pause*. To a poet, it was an awe-inspiring celestial dance. To Jesse, it meant he had exactly twenty minutes to get five very stubborn people to agree on a train budget before the room went dark and his tea went cold.", "runs": [{"style": "regular", "text": "At the head of the chamber sat Jesse Haddon, Speaker of the Crossroads Council. Jesse was fifty-eight years old, which was old enough to know that the universe was enormously large, profoundly strange, and mostly interested in generating paperwork. He sat behind a heavy cedar table that he had planed and varnished with his own two hands thirty years ago, watching the afternoon light slowly fade through the high arched windows. Outside, the twin world of Nimbus—a swirling sphere of purple and gold sixty thousand miles across—was casually drifting toward the sun. In about twenty minutes, it would block the light entirely. The thirty-hour day would pause, the valley would plunge into a sudden, freezing twilight, and the gas lamps out in the square would click on for "}, {"style": "italic", "text": "The Pause"}, {"style": "regular", "text": ". To a poet, it was an awe-inspiring celestial dance. To Jesse, it meant he had exactly twenty minutes to get five very stubborn people to agree on a train budget before the room went dark and his tea went cold."}]}, {"type": "paragraph", "text": "\"It is not merely a question of convenience, Jesse,\" rumbled Brom of the Stone-Carvers Guild, his voice sounding like a wheelbarrow of river rocks being tipped into a creek. Brom was a Craggen, which meant his skin was solid grey granite, his eyes were cut gemstones, and his patience was usually measured in centuries, though today it was wearing noticeably thin. \"Half the city's machinists and foundry crews spend three hours a day rattling back and forth to the industrial basin on overcrowded buses. If we lay the express tracks now, we cut that commute to twenty minutes. Happy workers lay better stone and pour cleaner steel. The line will pay for itself in ten years.\"", "runs": [{"style": "regular", "text": "\"It is not merely a question of convenience, Jesse,\" rumbled Brom of the Stone-Carvers Guild, his voice sounding like a wheelbarrow of river rocks being tipped into a creek. Brom was a Craggen, which meant his skin was solid grey granite, his eyes were cut gemstones, and his patience was usually measured in centuries, though today it was wearing noticeably thin. \"Half the city's machinists and foundry crews spend three hours a day rattling back and forth to the industrial basin on overcrowded buses. If we lay the express tracks now, we cut that commute to twenty minutes. Happy workers lay better stone and pour cleaner steel. The line will pay for itself in ten years.\""}]}, {"type": "paragraph", "text": "\"It will pay for itself by emptying the municipal reserve fund today,\" countered Councilwoman Vaelith, leaning forward across the table. She was a tall Sylvan elder with leafy green hair and long, pointed ears, peering down her nose through a pair of tiny brass spectacles. \"That reserve is meant for civic maintenance, school roofs, and the autumn flood barriers—literally for a rainy day, Brom. If we pour half the treasury into gravel and iron rails just so the factory shifts can sleep an extra hour in the morning, what happens when the mountain runoff swells the river? Do we ask the foundry workers to bail out the lower wards with their lunch pails?\"", "runs": [{"style": "regular", "text": "\"It will pay for itself by emptying the municipal reserve fund today,\" countered Councilwoman Vaelith, leaning forward across the table. She was a tall Sylvan elder with leafy green hair and long, pointed ears, peering down her nose through a pair of tiny brass spectacles. \"That reserve is meant for civic maintenance, school roofs, and the autumn flood barriers—literally for a rainy day, Brom. If we pour half the treasury into gravel and iron rails just so the factory shifts can sleep an extra hour in the morning, what happens when the mountain runoff swells the river? Do we ask the foundry workers to bail out the lower wards with their lunch pails?\""}]}, {"type": "paragraph", "text": "\"Call the vote, Jesse,\" hissed Magistrate Ssisera. She was a slender Naga judge, currently coiled in a tight, shivering knot on top of the room's single cast-iron steam radiator, her scaly crest flushed an irritable yellow. \"It is the twenty-seventh hour. I am cold, my crest is peeling, and if Nimbus covers the sun before I get a hot bowl of broth, I am going to bite the next person who mentions rolling stock. Spend the money or stuff it under a mattress, just call the question so I can go home.\"", "runs": [{"style": "regular", "text": "\"Call the vote, Jesse,\" hissed Magistrate Ssisera. She was a slender Naga judge, currently coiled in a tight, shivering knot on top of the room's single cast-iron steam radiator, her scaly crest flushed an irritable yellow. \"It is the twenty-seventh hour. I am cold, my crest is peeling, and if Nimbus covers the sun before I get a hot bowl of broth, I am going to bite the next person who mentions rolling stock. Spend the money or stuff it under a mattress, just call the question so I can go home.\""}]}, {"type": "paragraph", "text": "From the open terrace behind the council table, a deep, resonant voice chimed in.", "runs": [{"style": "regular", "text": "From the open terrace behind the council table, a deep, resonant voice chimed in."}]}, {"type": "paragraph", "text": "\"At the risk of sounding like a dragon protecting its hoard,\" Goldheart rumbled, \"it is wise not to empty your coffers.\" It was a magnificent sound, like a cathedral pipe organ being played through three feet of warm honey. His massive golden chin was resting comfortably on the marble balustrade of the terrace, his great horned head taking up most of the archway. \"Still, Brom has a point about the time, Jesse. Mortals have remarkably short lives as it is; spending a tenth of it staring at the back of someone else's neck on a bus seems terribly wasteful.\"", "runs": [{"style": "regular", "text": "\"At the risk of sounding like a dragon protecting its hoard,\" Goldheart rumbled, \"it is wise not to empty your coffers.\" It was a magnificent sound, like a cathedral pipe organ being played through three feet of warm honey. His massive golden chin was resting comfortably on the marble balustrade of the terrace, his great horned head taking up most of the archway. \"Still, Brom has a point about the time, Jesse. Mortals have remarkably short lives as it is; spending a tenth of it staring at the back of someone else's neck on a bus seems terribly wasteful.\""}]}, {"type": "paragraph", "text": "\"Thank you, Goldheart,\" Jesse said mildly, tapping his wooden gavel. \"Your thoughts on fiscal prudence and mortal longevity are, as always, deeply valued. The chair recognizes the dragon's remark. Now, all those in favor of the industrial rail appropriation—\"", "runs": [{"style": "regular", "text": "\"Thank you, Goldheart,\" Jesse said mildly, tapping his wooden gavel. \"Your thoughts on fiscal prudence and mortal longevity are, as always, deeply valued. The chair recognizes the dragon's remark. Now, all those in favor of the industrial rail appropriation—\""}]}, {"type": "paragraph", "text": "A horrible, high-pitched whistling shriek tore through the clouds outside.", "runs": [{"style": "regular", "text": "A horrible, high-pitched whistling shriek tore through the clouds outside."}]}, {"type": "paragraph", "text": "It wasn't the polite hum of a cargo hauler. It was the frantic, coughing howl of a stolen hopper that was on fire, missing half its thrusters, and falling out of the sky far too fast.", "runs": [{"style": "regular", "text": "It wasn't the polite hum of a cargo hauler. It was the frantic, coughing howl of a stolen hopper that was on fire, missing half its thrusters, and falling out of the sky far too fast."}]}, {"type": "paragraph", "text": "Jesse looked up. Through the hall's stained-glass skylight—an antique window commemorating the First Landing—he saw a streak of greasy black smoke, followed immediately by a pair of frantically kicking boots. An instant later, the skylight gave way with a sound like a greenhouse being dropped from a crane, showering shards of leaded glass and splintered roof tiles across the chamber.", "runs": [{"style": "regular", "text": "Jesse looked up. Through the hall's stained-glass skylight—an antique window commemorating the First Landing—he saw a streak of greasy black smoke, followed immediately by a pair of frantically kicking boots. An instant later, the skylight gave way with a sound like a greenhouse being dropped from a crane, showering shards of leaded glass and splintered roof tiles across the chamber."}]}, {"type": "paragraph", "text": "A body struck the center of Jesse's beloved cedar table with the dull, heavy thud of a side of beef dropped from a butcher's hook, snapping the center plank clean in half and sending water pitchers, ink pots, and tax ledgers flying in all directions.", "runs": [{"style": "regular", "text": "A body struck the center of Jesse's beloved cedar table with the dull, heavy thud of a side of beef dropped from a butcher's hook, snapping the center plank clean in half and sending water pitchers, ink pots, and tax ledgers flying in all directions."}]}, {"type": "paragraph", "text": "Jesse closed his eyes, took a deep breath, and counted slowly to three. When he opened them, a twitchy young man in a grease-stained leather jacket was groaning and scrambling upright amidst the wreckage of the table, shaking glass dust out of his hair and clutching a dented, ugly little machine pistol in a white-knuckled grip.", "runs": [{"style": "regular", "text": "Jesse closed his eyes, took a deep breath, and counted slowly to three. When he opened them, a twitchy young man in a grease-stained leather jacket was groaning and scrambling upright amidst the wreckage of the table, shaking glass dust out of his hair and clutching a dented, ugly little machine pistol in a white-knuckled grip."}]}, {"type": "paragraph", "text": "Councilwoman Vaelith stared at the splintered timber, her brass spectacles askew on her nose. \"Young man,\" she said in a tone of voice that could freeze boiling water, \"you have just ruined a thirty-year-old finish.\"", "runs": [{"style": "regular", "text": "Councilwoman Vaelith stared at the splintered timber, her brass spectacles askew on her nose. \"Young man,\" she said in a tone of voice that could freeze boiling water, \"you have just ruined a thirty-year-old finish.\""}]}, {"type": "paragraph", "text": "\"Shut up! Nobody move!\" the fugitive shrieked, his eyes wild and bloodshot as he waved the pistol around the room. Two steel cables dropped through the gaping hole in the roof, and two figures slid down to the stone floor with the heavy thud of armored boots.", "runs": [{"style": "regular", "text": "\"Shut up! Nobody move!\" the fugitive shrieked, his eyes wild and bloodshot as he waved the pistol around the room. Two steel cables dropped through the gaping hole in the roof, and two figures slid down to the stone floor with the heavy thud of armored boots."}]}, {"type": "paragraph", "text": "They were Corsairs. Their armor was scratched and streaked with soot, and they looked thoroughly, profoundly exhausted. The leader brought a shotgun up to her shoulder in one smooth motion, while her elven partner leveled a taser rifle.", "runs": [{"style": "regular", "text": "They were Corsairs. Their armor was scratched and streaked with soot, and they looked thoroughly, profoundly exhausted. The leader brought a shotgun up to her shoulder in one smooth motion, while her elven partner leveled a taser rifle."}]}, {"type": "paragraph", "text": "\"Iron on the floor, kid,\" the lead Corsair rasped through her helmet. \"Don't do anything stupid. Stupid is what got you into this mess. Putting down the gun, now that's a smart thing to do.\"", "runs": [{"style": "regular", "text": "\"Iron on the floor, kid,\" the lead Corsair rasped through her helmet. \"Don't do anything stupid. Stupid is what got you into this mess. Putting down the gun, now that's a smart thing to do.\""}]}, {"type": "paragraph", "text": "The kid panicked. Looking around desperately for a way out, his eyes landed on the nearest person within arm's reach—who happened to be Jesse, still sitting calmly in his chair behind the ruined halves of his table. Before anyone could blink, the fugitive lunged across the broken planks, grabbed a fistful of Jesse's tweed waistcoat, and yanked the Speaker up in front of him as a human shield, jamming the barrel of the pistol firmly against Jesse's ribs.", "runs": [{"style": "regular", "text": "The kid panicked. Looking around desperately for a way out, his eyes landed on the nearest person within arm's reach—who happened to be Jesse, still sitting calmly in his chair behind the ruined halves of his table. Before anyone could blink, the fugitive lunged across the broken planks, grabbed a fistful of Jesse's tweed waistcoat, and yanked the Speaker up in front of him as a human shield, jamming the barrel of the pistol firmly against Jesse's ribs."}]}, {"type": "paragraph", "text": "\"Back off!\" the boy screamed, dragging Jesse a step backward toward the open terrace. \"Tell these badges to drop their guns! I'm not going to prison! You take one step closer and the old man gets it right through the ribs! I want a clear path to the street, now!\"", "runs": [{"style": "regular", "text": "\"Back off!\" the boy screamed, dragging Jesse a step backward toward the open terrace. \"Tell these badges to drop their guns! I'm not going to prison! You take one step closer and the old man gets it right through the ribs! I want a clear path to the street, now!\""}]}, {"type": "paragraph", "text": "Jesse sighed. He reached up with one hand, carefully straightened his bent spectacles, and brushed a sliver of stained glass off his lapel.", "runs": [{"style": "regular", "text": "Jesse sighed. He reached up with one hand, carefully straightened his bent spectacles, and brushed a sliver of stained glass off his lapel."}]}, {"type": "paragraph", "text": "\"Young man,\" Jesse said politely, \"you are already facing counts of grand larceny, reckless flying, and the destruction of a handcrafted cedar table. Adding the kidnapping of a sitting municipal official during a budget vote is not going to improve your legal representation.\"", "runs": [{"style": "regular", "text": "\"Young man,\" Jesse said politely, \"you are already facing counts of grand larceny, reckless flying, and the destruction of a handcrafted cedar table. Adding the kidnapping of a sitting municipal official during a budget vote is not going to improve your legal representation.\""}]}, {"type": "paragraph", "text": "The kid's face twisted into frantic desperation, shaking Jesse by the collar as he backed blindly toward the sunlit archway of the terrace. \"Shut up, old man! I swear to God, I'll pull the trigger! Back off, all of you, or I—\"", "runs": [{"style": "regular", "text": "The kid's face twisted into frantic desperation, shaking Jesse by the collar as he backed blindly toward the sunlit archway of the terrace. \"Shut up, old man! I swear to God, I'll pull the trigger! Back off, all of you, or I—\""}]}, {"type": "paragraph", "text": "He didn't finish.", "runs": [{"style": "regular", "text": "He didn't finish."}]}, {"type": "paragraph", "text": "Because in his blind retreat toward the balcony, the boy had entirely failed to notice what was resting on the balustrade behind him.", "runs": [{"style": "regular", "text": "Because in his blind retreat toward the balcony, the boy had entirely failed to notice what was resting on the balustrade behind him."}]}, {"type": "paragraph", "text": "From the terrace outside, a massive golden foreleg—roughly the thickness of an ancient redwood trunk—reached smoothly through the archway. With the gentle, practiced care of a gardener plucking a particularly noisy beetle off a prized rosebush, Goldheart curled his enormous paw around the boy from behind and lifted him six inches clean off the floorboards.", "runs": [{"style": "regular", "text": "From the terrace outside, a massive golden foreleg—roughly the thickness of an ancient redwood trunk—reached smoothly through the archway. With the gentle, practiced care of a gardener plucking a particularly noisy beetle off a prized rosebush, Goldheart curled his enormous paw around the boy from behind and lifted him six inches clean off the floorboards."}]}, {"type": "paragraph", "text": "Jesse stepped neatly out of the way, smoothing his waistcoat, while the fugitive found his arms pinned helplessly to his ribs inside a cage of golden, mirror-polished talons. He squirmed. He kicked his heels against empty air. He might as well have been trying to wrestle a mountain range.", "runs": [{"style": "regular", "text": "Jesse stepped neatly out of the way, smoothing his waistcoat, while the fugitive found his arms pinned helplessly to his ribs inside a cage of golden, mirror-polished talons. He squirmed. He kicked his heels against empty air. He might as well have been trying to wrestle a mountain range."}]}, {"type": "paragraph", "text": "Goldheart lowered his enormous horned head into the room. His golden eyes, each the size of a tavern tabletop, blinked down at the suspended criminal with mild, grandfatherly reproach. When he exhaled, a warm, fragrant gust of air smelling of cinnamon and woodsmoke gently ruffled the boy's greasy hair and blew his cap across the floor.", "runs": [{"style": "regular", "text": "Goldheart lowered his enormous horned head into the room. His golden eyes, each the size of a tavern tabletop, blinked down at the suspended criminal with mild, grandfatherly reproach. When he exhaled, a warm, fragrant gust of air smelling of cinnamon and woodsmoke gently ruffled the boy's greasy hair and blew his cap across the floor."}]}, {"type": "paragraph", "text": "\"I wouldn't shoot Jesse if I were you,\" the dragon rumbled pleasantly, the deep vibration rattling the boy's back teeth. \"He made that table himself, you know. If anything, you should apologies for breaking it.\"", "runs": [{"style": "regular", "text": "\"I wouldn't shoot Jesse if I were you,\" the dragon rumbled pleasantly, the deep vibration rattling the boy's back teeth. \"He made that table himself, you know. If anything, you should apologies for breaking it.\""}]}, {"type": "paragraph", "text": "The boy stared into an eye the size of a wagon wheel. His fingers went completely limp. The pistol slipped from his hand and clattered harmlessly against the floorboards. In a barely audible whimper, he mouthed something that all onlookers understood as \"Sorry\".", "runs": [{"style": "regular", "text": "The boy stared into an eye the size of a wagon wheel. His fingers went completely limp. The pistol slipped from his hand and clattered harmlessly against the floorboards. In a barely audible whimper, he mouthed something that all onlookers understood as \"Sorry\"."}]}, {"type": "paragraph", "text": "\"Thank you, honored dragon,\" the lead Corsair murmured, exhaling in immense relief. Stepping in swiftly, she kicked the pistol into the corner and snapped handcuffs over the kid's wrists as Goldheart gently set him back onto his feet.", "runs": [{"style": "regular", "text": "\"Thank you, honored dragon,\" the lead Corsair murmured, exhaling in immense relief. Stepping in swiftly, she kicked the pistol into the corner and snapped handcuffs over the kid's wrists as Goldheart gently set him back onto his feet."}]}, {"type": "paragraph", "text": "The room fell dead silent, save for the tick of the wall clock and the cold afternoon wind whistling through the shattered skylight.", "runs": [{"style": "regular", "text": "The room fell dead silent, save for the tick of the wall clock and the cold afternoon wind whistling through the shattered skylight."}]}, {"type": "paragraph", "text": "Only now, with their fugitive secured, did the two Corsairs seem to fully realize where their chase had ended. They looked around at the vaulted rafters, the stone-faced Craggen, the tall Sylvan elder, the Naga magistrate shivering on her radiator, and finally up at the colossal golden dragon resting his chin on the balcony.", "runs": [{"style": "regular", "text": "Only now, with their fugitive secured, did the two Corsairs seem to fully realize where their chase had ended. They looked around at the vaulted rafters, the stone-faced Craggen, the tall Sylvan elder, the Naga magistrate shivering on her radiator, and finally up at the colossal golden dragon resting his chin on the balcony."}]}, {"type": "paragraph", "text": "The lead Corsair hurriedly unlatched her helmet and pulled it off to reveal a soot-streaked face and eyes wide with sudden, flustered mortification. Her posture snapped straight, instantly shifting from hardened lawman to an apologetic schoolchild who had just kicked a ball through a cathedral's finest stained glass.", "runs": [{"style": "regular", "text": "The lead Corsair hurriedly unlatched her helmet and pulled it off to reveal a soot-streaked face and eyes wide with sudden, flustered mortification. Her posture snapped straight, instantly shifting from hardened lawman to an apologetic schoolchild who had just kicked a ball through a cathedral's finest stained glass."}]}, {"type": "paragraph", "text": "\"Speaker Haddon... Council elders... Goldheart,\" she said, dropping into a hasty, respectful bow. \"We are... profoundly sorry. For the roof, for the table, and—most especially—for him. We had him boxed in over the reservoir, but his thruster blew.\"", "runs": [{"style": "regular", "text": "\"Speaker Haddon... Council elders... Goldheart,\" she said, dropping into a hasty, respectful bow. \"We are... profoundly sorry. For the roof, for the table, and—most especially—for him. We had him boxed in over the reservoir, but his thruster blew.\""}]}, {"type": "paragraph", "text": "Beside her, her elven partner tilted his head back, stared up through the gaping crater in the ceiling, and muttered under his breath: \"Fuck me, is that coming out of our paycheck?\"", "runs": [{"style": "regular", "text": "Beside her, her elven partner tilted his head back, stared up through the gaping crater in the ceiling, and muttered under his breath: \"Fuck me, is that coming out of our paycheck?\""}]}, {"type": "paragraph", "text": "\"Shut up,\" she hissed out the side of her mouth, bowing even lower toward Jesse.", "runs": [{"style": "regular", "text": "\"Shut up,\" she hissed out the side of her mouth, bowing even lower toward Jesse."}]}, {"type": "paragraph", "text": "Jesse looked at the broken glass littering the floor. Then he looked up through the hole in the ceiling.", "runs": [{"style": "regular", "text": "Jesse looked at the broken glass littering the floor. Then he looked up through the hole in the ceiling."}]}, {"type": "paragraph", "text": "Outside, the enormous dark curve of Nimbus was sliding cleanly across the face of the sun. The amber daylight faded into a soft, bruised violet. Down in the square, the gas streetlamps lit with a series of muffled pops, their yellow flames flickering in the chilly breeze. *The Pause* had begun.", "runs": [{"style": "regular", "text": "Outside, the enormous dark curve of Nimbus was sliding cleanly across the face of the sun. The amber daylight faded into a soft, bruised violet. Down in the square, the gas streetlamps lit with a series of muffled pops, their yellow flames flickering in the chilly breeze. "}, {"style": "italic", "text": "The Pause"}, {"style": "regular", "text": " had begun."}]}, {"type": "paragraph", "text": "Jesse picked up the handle of his broken gavel and tapped it once against the splintered stump of his cedar table.", "runs": [{"style": "regular", "text": "Jesse picked up the handle of his broken gavel and tapped it once against the splintered stump of his cedar table."}]}, {"type": "paragraph", "text": "\"Well,\" Jesse said, \"I guess fiscal responsibility is out the window, then. Or the hole in the ceiling in this case.\"", "runs": [{"style": "regular", "text": "\"Well,\" Jesse said, \"I guess fiscal responsibility is out the window, then. Or the hole in the ceiling in this case.\""}]}, {"type": "paragraph", "text": "On the terrace outside, Goldheart gave a contented purr that hummed through the stone, and raised his massive head to gaze at the eclipse. \"It'll all work out in the end, I'm sure.\"", "runs": [{"style": "regular", "text": "On the terrace outside, Goldheart gave a contented purr that hummed through the stone, and raised his massive head to gaze at the eclipse. \"It'll all work out in the end, I'm sure.\""}]}], "link_warnings": []}]};
const START_FOLIO = 19;
const PAGE_COUNT = 3;

for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

const assetsDir  = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar     = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');

function resolveFontByName(familyName, preferBold = true) {
    const fam = FontFamily.all.find(f => f.name === familyName);
    if (!fam) return null;
    const cands = [];
    for (let i = 0; i < 16; i++) {
        try {
            const f = fam.getFont(i);
            if (!f) break;
            const ps = (f.postscriptName || String(f) || '').toLowerCase();
            cands.push({ f, ps, weight: Number(f.weight || 0) });
        } catch (e) { break; }
    }
    if (!cands.length) return null;
    if (preferBold) {
        return (cands.find(c => c.ps.includes('bold') && !c.ps.includes('semi'))
            || cands.find(c => c.weight >= 700)
            || cands[cands.length - 1]).f;
    }
    return (cands.find(c => c.ps.includes('semibold') || c.ps.includes('semi'))
        || cands.find(c => c.weight === 600)
        || cands[0]).f;
}

const fontHeroBold    = resolveFontByName('Goldman', true);
const fontDisplayBold = resolveFontByName('Chakra Petch', true);
const fontDisplaySemi = resolveFontByName('Chakra Petch', false) || fontDisplayBold;

const bahnFam     = FontFamily.all.find(f => f.name === 'Bahnschrift');
const corbelFam   = FontFamily.all.find(f => f.name === 'Corbel');
const consolasFam = FontFamily.all.find(f => f.name === 'Consolas');

const fontBody     = bahnFam     ? bahnFam.getFont(8)     : null;
const fontBodyBold = bahnFam     ? bahnFam.getFont(14)    : null;
const fontBodyItal = corbelFam   ? corbelFam.getFont(3)   : null;
const fontMonoBold = consolasFam ? consolasFam.getFont(2) : null;

const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colBorder     = RGBA8(178, 198, 222);

const opts = NewDocumentOptions.createDefault();
opts.width = 210; opts.height = 297; opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB; opts.format = RasterFormat.RGBA8;
opts.isFacing = true; opts.isMultiPage = true; opts.pageCount = PAGE_COUNT;
opts.createMaster = false; opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const spreads = Array.from(doc.spreads);
console.log('SPREAD_COUNT=' + spreads.length);

const PW        = 2480.31;
const PH        = 3507.87;
const M_OUTER   = 160.0;
const M_GUTTER  = 190.0;
const CONTENT_W = 2130.0;
const SINGLE_W  = 1750.0;

const L_X = M_OUTER;
const R_X = PW + M_GUTTER;
const S0_X = M_GUTTER; // Single Recto page 1

const trackedFrames = [];

function toFillDesc(f) {
    if (!f) return null;
    return f instanceof FillDescriptor ? f : FillDescriptor.createSolid(f);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.22, radius = 22.0, offset = 10.0, angle = -0.85) {
    const sh = OuterShadowLayerEffect.create();
    sh.enabled = true; sh.colour = col; sh.opacity = opacity;
    sh.radius = radius; sh.offset = offset; sh.angle = angle;
    doc.executeCommand(DocumentCommand.createSetOuterShadowLayerEffect(Selection.create(doc, [node]), sh, 0));
}

function addImage(sp, x, y, w, h, bm) {
    const imgDef = ImageNodeDefinition.create(RasterFormat.RGBA8);
    imgDef.bitmap = bm;
    imgDef.transform = Transform.createScale(w / bm.width, h / bm.height).translate(x, y);
    doc.addNode(imgDef, sp);
    return sp.lastChild;
}

function addCoverImage(sp, boxX, boxY, boxW, boxH, bm) {
    const scale = Math.max(boxW / bm.width, boxH / bm.height);
    const w = bm.width * scale, h = bm.height * scale;
    return addImage(sp, boxX + (boxW - w) / 2, boxY + (boxH - h) / 2, w, h, bm);
}

function addRect(sp, x, y, w, h, fillOrDesc, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), toFillDesc(fillOrDesc), stroke, strokeCol ? strokeW : null, null), sp);
    return sp.lastChild;
}

function addFrame(sp, x, y, w, h, sb, label) {
    doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x, y, width: w, height: h }, sb), sp);
    const node = sp.lastChild;
    if (label) trackedFrames.push({ label, node });
    return node;
}

function mkG(font, size, col, charSpacing = 0) {
    const g = GlyphAtts.create();
    if (font) g.font = font;
    g.height = size;
    if (charSpacing) g.characterSpacing = charSpacing;
    g.brushFill = FillDescriptor.createSolid(col);
    return g;
}

function mkP(spaceBefore, spaceAfter, relLead, align = ParagraphAlignXType.Left) {
    const p = ParagraphAtts.create();
    p.spaceBefore = spaceBefore; p.spaceAfter = spaceAfter;
    p.relativeLeading = relLead; p.isSumBeforeAndAfterSpace = true;
    p.alignXType = align;
    return p;
}

function appendRuns(sb, runs, styles) {
    for (const r of runs) {
        const st = r.style || 'regular';
        if (st === 'bold') sb.setGlyphAtts(styles.bold);
        else if (st === 'italic') sb.setGlyphAtts(styles.italic);
        else if (st === 'bold_italic') sb.setGlyphAtts(styles.boldItalic);
        else if (st === 'mono') sb.setGlyphAtts(styles.mono);
        else sb.setGlyphAtts(styles.regular);
        sb.addText(r.text);
    }
}

const BODY_STYLES = {
    regular:    mkG(fontBody, 33.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

function decoratePageChrome(sp, pageOriginX, isVerso, folioNum, rightTitle) {
    addCoverImage(sp, pageOriginX, 0, PW, PH, bmBgSphere);
    addRect(sp, pageOriginX, 0, PW, PH, colSphereVeil);
    addRect(sp, pageOriginX, 0, PW, 10, colCobalt);
    addRect(sp, pageOriginX, 10, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 15, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 10, PW, 10, colCobalt);

    const contentX = pageOriginX + (isVerso ? M_OUTER : M_GUTTER);

    // Running Header
    if (isVerso) {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, contentX, 82, 1000, 36, sb, `P${folioNum}_Head`);
        addRect(sp, contentX, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, contentX, 129, 180, 4.0, colOrange);
    } else {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sb.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sb.addText(rightTitle.toUpperCase());
        addFrame(sp, contentX + CONTENT_W - 1200, 82, 1200, 36, sb, `P${folioNum}_Head`);
        addRect(sp, contentX, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, contentX + CONTENT_W - 180, 129, 180, 4.0, colOrange);
    }

    // Running Footer
    addRect(sp, contentX, 3330, CONTENT_W, 2.0, colBorder);
    const fStarH = 44;
    const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));

    if (isVerso) {
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX, 3346, 140, 44, sbNum, `P${folioNum}_Folio`);

        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, contentX + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${folioNum}_Foot`);
        addImage(sp, contentX + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    } else {
        addImage(sp, contentX, 3342, fStarW, fStarH, bmStar);
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.addText(rightTitle.toUpperCase());
        addFrame(sp, contentX + fStarW + 16, 3350, 1050, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 140, 3346, 140, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// Build ordered page slots across spreads (Page 1 = Spread 0 Recto; Pages 2..N = Spreads 1..)
const PAGES = [];
let pNum = 0;
for (let sIdx = 0; sIdx < spreads.length; sIdx++) {
    const sp = spreads[sIdx];
    doc.currentSpread = sp;
    if (sIdx === 0) {
        // Single Recto page 1
        pNum++;
        const folio = START_FOLIO + pNum - 1;
        decoratePageChrome(sp, 0, false, folio, 'Interlude — Municipal Roadblock');
        const cx = S0_X + (CONTENT_W - SINGLE_W) / 2;
        PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 388, botY: 3260 });
    } else {
        // Verso page
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, 'Interlude — Municipal Roadblock');
            const cx = L_X + (CONTENT_W - SINGLE_W) / 2;
            PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 196, botY: 3260 });
        }
        // Recto page
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, 'Interlude — Municipal Roadblock');
            const cx = R_X + (CONTENT_W - SINGLE_W) / 2;
            PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 196, botY: 3260 });
        }
    }
}

// --- PAGE 1 INTERLUDE OPENER BANNER ---
{
    const sp = spreads[0];
    doc.currentSpread = sp;
    const bx = PAGES[0].x, by = 178, bw = SINGLE_W, bh = 166;
    const grad = makeLinearGrad(bx, by, bw, bh, colHull, colCobalt);
    const bar = addRect(sp, bx, by, bw, bh, grad);
    applyDropShadow(bar, colHull, 0.24, 24.0, 12.0, -0.85);
    addRect(sp, bx, by, 14, bh, colOrange);
    addRect(sp, bx, by + bh - 5, bw, 5, colOrange);

    const starH = 104;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const stNode = addImage(sp, bx + 44, by + Math.round((bh - 5 - starH) / 2), starW, starH, bmStar);
    applyDropShadow(stNode, RGBA8(0, 0, 0), 0.40, 10.0, 4.0, -0.85);
    addRect(sp, bx + 68 + starW, by + 30, 2.5, bh - 65, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontDisplaySemi, 24, colSkyBright, 0.08));
    sb.setParagraphAtts(mkP(0, 10, 1.1));
    sb.addText('INTERLUDE I');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontHeroBold, 54, colWhite, 0.025));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText('MUNICIPAL ROADBLOCK');
    addFrame(sp, bx + 96 + starW, by + 34, bw - (124 + starW), 110, sb, 'Interlude_Title');
}

// Build single continuous StoryBuilder for all 45 narrative paragraphs and thread across all pages!
const sec = AST.sections[0];
const sbStory = StoryBuilder.create();
sbStory.setToFrameTextDefaultStyle(doc.dpi, doc.format);

let firstPara = true;
for (const blk of sec.blocks) {
    if (blk.type === 'paragraph') {
        if (!firstPara) sbStory.addParagraphBreak();
        firstPara = false;
        sbStory.setParagraphAtts(mkP(0, 18, 1.40));
        appendRuns(sbStory, blk.runs, BODY_STYLES);
    }
}

// Create linked single-column frames across all pages
const frameNodes = [];
for (let i = 0; i < PAGES.length; i++) {
    const pg = PAGES[i];
    doc.currentSpread = pg.sp;
    const h = pg.botY - pg.topY;
    let node;
    if (i === 0) {
        node = addFrame(pg.sp, pg.x, pg.topY, SINGLE_W, h, sbStory, `Interlude_P${pg.pageIdx}`);
    } else {
        const sbEmpty = StoryBuilder.create();
        sbEmpty.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        node = addFrame(pg.sp, pg.x, pg.topY, SINGLE_W, h, sbEmpty, `Interlude_P${pg.pageIdx}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(frameNodes[i - 1], node));
    }
    frameNodes.push(node);
}

// Overflow audit on final linked frame
let overflowCount = 0;
const lastFrame = frameNodes[frameNodes.length - 1];
const lastOv = lastFrame.textFrameInterface.textFlow.getOverflowInfo().state.toString();
console.log('FINAL_FRAME_OVERFLOW=' + lastOv);
if (lastOv !== 'None' && lastOv !== 'Safe') {
    overflowCount++;
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

console.log('SESSION_UUID=' + doc.sessionUuid);
const savePath = Application.userDesktopPath + '/01b_Interlude_Municipal_Roadblock_1797276420.afpub';
doc.saveAs(savePath);
console.log('SAVED=' + savePath);
