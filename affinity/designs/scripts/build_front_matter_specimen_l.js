// ============================================================================
// CORSAIR CORE RULEBOOK — 00 FRONT MATTER (SPECIMEN L: CORSAIR HULL & DATAPAD)
// Auto-generated from compiled AST (`front_matter_bundle.json`) for 100% verbatim fidelity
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

const BUNDLE = {"book_title": "Corsair Roleplaying Game", "version": "0.0.1", "toc_groups": [{"part_title": "Front Matter & Setting Primer", "items": [{"label": "Preamble: A Note From the Author", "page": "2"}, {"label": "Welcome to Corsair & Reader's Guide", "page": "4"}, {"label": "Welcome to the Sphere", "page": "6"}, {"label": "The Corsairs of the Sphere", "page": "7"}]}, {"part_title": "Part I: Core Rules & Engine", "items": [{"label": "Chapter 1: Core Mechanics", "page": "9"}, {"label": "Interlude — Municipal Roadblock", "page": "23"}]}, {"part_title": "Part II: Character Creation & Classes", "items": [{"label": "Chapter 2: Player Characters", "page": "29"}, {"label": "Chapter 3: Classes & The MANTLE System", "page": "51"}, {"label": "Interlude — Post War Head- and Heartaches", "page": "87"}]}, {"part_title": "Part III: Tactical Operations, Hardware & Voidcraft", "items": [{"label": "Chapter 4: Tactical Combat", "page": "97"}, {"label": "Chapter 5: Personal Armory & Gear", "page": "107"}, {"label": "Chapter 6: Starships & Space Combat", "page": "123"}, {"label": "Chapter 7: Downtime & Crew Operations", "page": "149"}, {"label": "Interlude — The Mathematics of the Great Tithe", "page": "159"}]}, {"part_title": "Part IV: Worlds of the Sphere", "items": [{"label": "Chapter 8: The Sphere", "page": "167"}, {"label": "Chapter 9: Factions of the Sphere", "page": "195"}, {"label": "Interlude — Space Tourism", "page": "219"}]}, {"part_title": "Part V: Running the Game & Classified Vault", "items": [{"label": "Chapter 10: Running the Game", "page": "235"}, {"label": "Chapter 11: Adversaries, Contracts & Exotic Hardware", "page": "293"}, {"label": "Chapter 12: The Forbidden Archives", "page": "335"}]}, {"part_title": "Back Matter", "items": [{"label": "Appendix: Glossary", "page": "355"}]}], "sections": [{"source_file": "00_front_matter/01_preamble_and_credits.md", "word_count": 613, "blocks": [{"type": "heading", "level": 1, "text": "Preamble: A Note From the Author", "runs": [{"style": "regular", "text": "Preamble: A Note From the Author"}]}, {"type": "paragraph", "text": "Funnily enough, my first tabletop roleplaying game wasn't Dungeons & Dragons. It was some obscure game called M.A.G.U.S., which if anything, helped me get a feel what I don't want from a roleplaying game. My second, and the first one I learned to run as a GM was Shadowrun. You might be able to spot a few influences here and there. I thoroughly fell in love with the setting but the rules were a bit too crunchy for my taste. That's when I started to experiment with rulesets. I probably tried to hack Shadowrun to be more friendly at least three separate times if not more.", "runs": [{"style": "regular", "text": "Funnily enough, my first tabletop roleplaying game wasn't Dungeons & Dragons. It was some obscure game called M.A.G.U.S., which if anything, helped me get a feel what I don't want from a roleplaying game. My second, and the first one I learned to run as a GM was Shadowrun. You might be able to spot a few influences here and there. I thoroughly fell in love with the setting but the rules were a bit too crunchy for my taste. That's when I started to experiment with rulesets. I probably tried to hack Shadowrun to be more friendly at least three separate times if not more."}]}, {"type": "paragraph", "text": "Along the lines I discovered other games, systems, and game designers, each bringing something new to the table, but my other big muse was Blades in the Dark. John Harper's brilliant work was exactly on the opposite end of the spectrum when it came to complexity. You could create a character in less than fifteen minutes if you wanted to, and both you and your group had a clear identity and goal you were working toward. I still hope one day I get to be a player and not a game master in a Forged in the Dark game. That said...", "runs": [{"style": "regular", "text": "Along the lines I discovered other games, systems, and game designers, each bringing something new to the table, but my other big muse was Blades in the Dark. John Harper's brilliant work was exactly on the opposite end of the spectrum when it came to complexity. You could create a character in less than fifteen minutes if you wanted to, and both you and your group had a clear identity and goal you were working toward. I still hope one day I get to be a player and not a game master in a Forged in the Dark game. That said..."}]}, {"type": "paragraph", "text": "I still found myself tinkering with the rules, trying to make them more complex this time around. I realised what I really wanted was somewhere in the middle. Something that could elegantly handle all the curveballs that players could throw at it with relatively simple mechanics. And somewhere along the line I ended up thinking, \"what if I tried my hand at making my own system from scratch?\" This is the result of that thought.", "runs": [{"style": "regular", "text": "I still found myself tinkering with the rules, trying to make them more complex this time around. I realised what I really wanted was somewhere in the middle. Something that could elegantly handle all the curveballs that players could throw at it with relatively simple mechanics. And somewhere along the line I ended up thinking, \"what if I tried my hand at making my own system from scratch?\" This is the result of that thought."}]}, {"type": "paragraph", "text": "But this is the furthest I can go on without admitting how I'm standing on the shoulders of giants. I've already mentioned Shadowrun, and Blades in the Dark, but Dungeons and Dragons, Daggerheart, the Star Wars TTRPGs by Fantasy Flight Games were all crucial inputs to the final mechanics.", "runs": [{"style": "regular", "text": "But this is the furthest I can go on without admitting how I'm standing on the shoulders of giants. I've already mentioned Shadowrun, and Blades in the Dark, but Dungeons and Dragons, Daggerheart, the Star Wars TTRPGs by Fantasy Flight Games were all crucial inputs to the final mechanics."}]}, {"type": "paragraph", "text": "As far as the setting goes, where to even begin? I loved Destiny, Horizon Zero Dawn, Mass Effect, Guardians of the Galaxy, The Expanse and many more. I knew there were many other sci-fi settings out there, but I was really hoping that this specific idea of blending space fantasy with hard sci-fi would be original enough to stand out.", "runs": [{"style": "regular", "text": "As far as the setting goes, where to even begin? I loved Destiny, Horizon Zero Dawn, Mass Effect, Guardians of the Galaxy, The Expanse and many more. I knew there were many other sci-fi settings out there, but I was really hoping that this specific idea of blending space fantasy with hard sci-fi would be original enough to stand out."}]}, {"type": "paragraph", "text": "That said, it would have amounted to nothing if I didn't have help. From Large Language models too, putting so much words to, well, not paper but disk, but also, those people that listened to my pitches, rants, and ramblings, and gave me feedback along the way. Who were kind enough to sit down and play this with me when it was even bigger of a mess than it is now. I know most of you never expected yourself to appear in any sort of credits, but I hope this brings you some joy, or at least a good chuckle.", "runs": [{"style": "regular", "text": "That said, it would have amounted to nothing if I didn't have help. From Large Language models too, putting so much words to, well, not paper but disk, but also, those people that listened to my pitches, rants, and ramblings, and gave me feedback along the way. Who were kind enough to sit down and play this with me when it was even bigger of a mess than it is now. I know most of you never expected yourself to appear in any sort of credits, but I hope this brings you some joy, or at least a good chuckle."}]}, {"type": "paragraph", "text": "Special thanks to: Fábián János, Bangó Dávid", "runs": [{"style": "bold", "text": "Special thanks to:"}, {"style": "regular", "text": " Fábián János, Bangó Dávid"}]}, {"type": "paragraph", "text": "And an even bigger thanks to my wife and love of my life, Farkas Ágnes. I borrowed your ear more times than I can count, and you played a bigger role in making this a reality than anyone else.", "runs": [{"style": "regular", "text": "And an even bigger thanks to my wife and love of my life, "}, {"style": "bold", "text": "Farkas Ágnes"}, {"style": "regular", "text": ". I borrowed your ear more times than I can count, and you played a bigger role in making this a reality than anyone else."}]}, {"type": "heading", "level": 2, "text": "Legal & Licensing", "runs": [{"style": "regular", "text": "Legal & Licensing"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Author & Lead Designer: Péter Csiszár", "runs": [{"style": "bold", "text": "Author & Lead Designer:"}, {"style": "regular", "text": " Péter Csiszár"}]}, {"indent": 0, "text": "Version: 0.0.1", "runs": [{"style": "bold", "text": "Version:"}, {"style": "regular", "text": " 0.0.1"}]}, {"indent": 0, "text": "License: Corsair is published under the Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0).", "runs": [{"style": "bold", "text": "License:"}, {"style": "regular", "text": " "}, {"style": "italic", "text": "Corsair"}, {"style": "regular", "text": " is published under the Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0)."}]}, {"indent": 0, "text": "Copyright: © Péter Csiszár. You are free to share, copy, redistribute, and adapt this material in any medium or format for non-commercial purposes, provided appropriate credit is given.", "runs": [{"style": "bold", "text": "Copyright:"}, {"style": "regular", "text": " © Péter Csiszár. You are free to share, copy, redistribute, and adapt this material in any medium or format for non-commercial purposes, provided appropriate credit is given."}]}]}], "link_warnings": []}, {"source_file": "00_front_matter/02_welcome_to_corsair.md", "word_count": 1399, "blocks": [{"type": "heading", "level": 1, "text": "Welcome to Corsair", "runs": [{"style": "regular", "text": "Welcome to Corsair"}]}, {"type": "callout", "variant": "callout", "title": "The Elevator Pitch", "text": "***Corsair*** is a tabletop roleplaying game of high-stakes frontier adventure, tactical problem-solving, and found-family camaraderie, set against the vast backdrop of a macro-engineered cosmos. \n\nYou and your crew portray a **Corsair Cell**: licensed, independent operatives flying a versatile starship with a cross-jurisdictional charter. When local planetary law ends at the clouds and the naval peacekeepers of the Flotilla are light-hours away, your sponsors call on you. Whether you are investigating corporate sabotage in a spinning orbital arcology, braving derelict Precursor ruins for lost technology, negotiating tense standoffs across a fraying border, or scraping together enough fuel credits to keep your reaction thrusters burning, your crew stands as the thin line holding a young civilization together.", "paragraphs": [[{"style": "bold_italic", "text": "Corsair"}, {"style": "regular", "text": " is a tabletop roleplaying game of high-stakes frontier adventure, tactical problem-solving, and found-family camaraderie, set against the vast backdrop of a macro-engineered cosmos. "}], [{"style": "regular", "text": "You and your crew portray a "}, {"style": "bold", "text": "Corsair Cell"}, {"style": "regular", "text": ": licensed, independent operatives flying a versatile starship with a cross-jurisdictional charter. When local planetary law ends at the clouds and the naval peacekeepers of the Flotilla are light-hours away, your sponsors call on you. Whether you are investigating corporate sabotage in a spinning orbital arcology, braving derelict Precursor ruins for lost technology, negotiating tense standoffs across a fraying border, or scraping together enough fuel credits to keep your reaction thrusters burning, your crew stands as the thin line holding a young civilization together."}]]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "About the Game", "runs": [{"style": "regular", "text": "About the Game"}]}, {"type": "paragraph", "text": "Five hundred years ago, humanity found a new home amongst the stars, in an engineered solar system they called the Sphere. Its orange sun is orbited by gas giants on a shared orbit, each gas giant orbited by binary moons, each a habitable planet like Earth once was. The ships of old Earth and three other alien races all made their way towards one such moon and made it their home. Centuries later, their civilization now spans multiple worlds, protected by an independent spacefaring peacekeeper force called the Flotilla. But as with all things, it's not all sunshine and rainbows. The Newcomers as they came to call themselves are not alone in the Sphere, and many of its secrets are still to be discovered. Moreover, the peace maintained by the Flotilla is starting to fray at the edges, as forces both from within and without threaten to unwind the carefully woven fabric of their society. Chief among them being plain and ordinary crime.", "runs": [{"style": "regular", "text": "Five hundred years ago, humanity found a new home amongst the stars, in an engineered solar system they called the Sphere. Its orange sun is orbited by gas giants on a shared orbit, each gas giant orbited by binary moons, each a habitable planet like Earth once was. The ships of old Earth and three other alien races all made their way towards one such moon and made it their home. Centuries later, their civilization now spans multiple worlds, protected by an independent spacefaring peacekeeper force called the "}, {"style": "bold", "text": "Flotilla"}, {"style": "regular", "text": ". But as with all things, it's not all sunshine and rainbows. The Newcomers as they came to call themselves are not alone in the Sphere, and many of its secrets are still to be discovered. Moreover, the peace maintained by the Flotilla is starting to fray at the edges, as forces both from within and without threaten to unwind the carefully woven fabric of their society. Chief among them being plain and ordinary crime."}]}, {"type": "heading", "level": 3, "text": "The Corsairs", "runs": [{"style": "regular", "text": "The Corsairs"}]}, {"type": "paragraph", "text": "Civilization across the moons is divided by a historic treaty: planetary governments hold total jurisdiction within their atmospheric gravity wells, while the Flotilla polices the open void and interplanetary shipping lanes. This separation creates a glaring legal seam. Smugglers, corporate raiders, rogue mercenaries, and political conspirators routinely commit crimes under planetary clouds and burn into orbit, daring local authorities to chase them past their legal boundaries.", "runs": [{"style": "regular", "text": "Civilization across the moons is divided by a historic treaty: planetary governments hold total jurisdiction within their atmospheric gravity wells, while the Flotilla polices the open void and interplanetary shipping lanes. This separation creates a glaring legal seam. Smugglers, corporate raiders, rogue mercenaries, and political conspirators routinely commit crimes under planetary clouds and burn into orbit, daring local authorities to chase them past their legal boundaries."}]}, {"type": "paragraph", "text": "To bridge this seam, authorities grant independent charters to Corsairs—small, autonomous crews given cross-jurisdictional warrants to cross from planetary mud to the cold vacuum of orbit without getting bogged down in red tape. You are free to roam the vastness of space so long as you don't breach the laws you exist to uphold (or aren't seen doing so anyways), and keep on taking and completing the various contracts and jobs that come your way from your sponsors, the powers that be that have various interests to protect across the Sphere, and a vested interest in keeping things orderly.", "runs": [{"style": "regular", "text": "To bridge this seam, authorities grant independent charters to "}, {"style": "bold", "text": "Corsairs"}, {"style": "regular", "text": "—small, autonomous crews given cross-jurisdictional warrants to cross from planetary mud to the cold vacuum of orbit without getting bogged down in red tape. You are free to roam the vastness of space so long as you don't breach the laws you exist to uphold (or aren't seen doing so anyways), and keep on taking and completing the various contracts and jobs that come your way from your sponsors, the powers that be that have various interests to protect across the Sphere, and a vested interest in keeping things orderly."}]}, {"type": "paragraph", "text": "As players, you form a Corsair Cell—a tight-knit crew of 3 to 5 specialists sharing an agile starship. You might be in it for the money, for the thrill, for the cause, or for a hundred other reasons, but one thing is for sure: you're in it together.", "runs": [{"style": "regular", "text": "As players, you form a "}, {"style": "bold", "text": "Corsair Cell"}, {"style": "regular", "text": "—a tight-knit crew of 3 to 5 specialists sharing an agile starship. You might be in it for the money, for the thrill, for the cause, or for a hundred other reasons, but one thing is for sure: you're in it together."}]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "What is a Roleplaying Game?", "runs": [{"style": "regular", "text": "What is a Roleplaying Game?"}]}, {"type": "paragraph", "text": "A roleplaying game (RPG) is a collaborative storytelling experience. You and your friends create characters to portray, and together you navigate a living world full of adventure, intrigue, and danger.", "runs": [{"style": "regular", "text": "A roleplaying game (RPG) is a collaborative storytelling experience. You and your friends create characters to portray, and together you navigate a living world full of adventure, intrigue, and danger."}]}, {"type": "paragraph", "text": "One player takes on the role of the Game Master (GM). The GM is the primary storyteller, the referee of the rules, and the voice of the non-player characters (NPCs) that inhabit the void. The other players portray the Player Characters (PCs), the specialist operatives who make up the Corsair crew and drive the story forward.", "runs": [{"style": "regular", "text": "One player takes on the role of the "}, {"style": "bold", "text": "Game Master (GM)"}, {"style": "regular", "text": ". The GM is the primary storyteller, the referee of the rules, and the voice of the non-player characters (NPCs) that inhabit the void. The other players portray the "}, {"style": "bold", "text": "Player Characters (PCs)"}, {"style": "regular", "text": ", the specialist operatives who make up the Corsair crew and drive the story forward."}]}, {"type": "paragraph", "text": "The game unfolds through a natural conversation:", "runs": [{"style": "regular", "text": "The game unfolds through a natural conversation:"}]}, {"type": "list", "ordered": true, "items": [{"indent": 0, "text": "The GM describes the situation: The environment, the sensory details of the scene, and any imminent hazards or NPCs present.", "runs": [{"style": "bold", "text": "The GM describes the situation:"}, {"style": "regular", "text": " The environment, the sensory details of the scene, and any imminent hazards or NPCs present."}]}, {"indent": 0, "text": "The players declare their intent: You state what your characters do, say, or attempt—whether moving into cover, overriding an airlock seal, or negotiating terms with a tense frontier marshal.", "runs": [{"style": "bold", "text": "The players declare their intent:"}, {"style": "regular", "text": " You state what your characters do, say, or attempt—whether moving into cover, overriding an airlock seal, or negotiating terms with a tense frontier marshal."}]}, {"indent": 0, "text": "The mechanics determine uncertain outcomes: When an action is routine, it simply succeeds. But when an outcome is uncertain, dangerous, or contested, the dice hit the table using the rules outlined in this book.", "runs": [{"style": "bold", "text": "The mechanics determine uncertain outcomes:"}, {"style": "regular", "text": " When an action is routine, it simply succeeds. But when an outcome is uncertain, dangerous, or contested, the dice hit the table using the rules outlined in this book."}]}, {"indent": 0, "text": "The GM describes the consequences: The fiction moves forward, the scene shifts, and the conversation continues.", "runs": [{"style": "bold", "text": "The GM describes the consequences:"}, {"style": "regular", "text": " The fiction moves forward, the scene shifts, and the conversation continues."}]}]}, {"type": "paragraph", "text": "There are no winners or losers in a roleplaying game. The goal is to collaborate, face tactical challenges, and tell a memorable, cinematic story together.", "runs": [{"style": "regular", "text": "There are no winners or losers in a roleplaying game. The goal is to collaborate, face tactical challenges, and tell a memorable, cinematic story together."}]}, {"type": "heading", "level": 3, "text": "What You'll Need to Play", "runs": [{"style": "regular", "text": "What You'll Need to Play"}]}, {"type": "paragraph", "text": "To play Corsair, you will need a few essentials:", "runs": [{"style": "regular", "text": "To play Corsair, you will need a few essentials:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Dice: The game uses three standard polyhedral die types: eight-sided (d8), ten-sided (d10), and twelve-sided (d12) dice. A handful of each die type (especially d10s, which form the primary resolution dice pool) is ideal for the table.", "runs": [{"style": "bold", "text": "Dice:"}, {"style": "regular", "text": " The game uses three standard polyhedral die types: eight-sided ("}, {"style": "bold", "text": "d8"}, {"style": "regular", "text": "), ten-sided ("}, {"style": "bold", "text": "d10"}, {"style": "regular", "text": "), and twelve-sided ("}, {"style": "bold", "text": "d12"}, {"style": "regular", "text": ") dice. A handful of each die type (especially d10s, which form the primary resolution dice pool) is ideal for the table."}]}, {"indent": 0, "text": "Character & Crew Sheets: Printable sheets for recording your operative's attributes, skills, equipment, and your starship's modules.", "runs": [{"style": "bold", "text": "Character & Crew Sheets:"}, {"style": "regular", "text": " Printable sheets for recording your operative's attributes, skills, equipment, and your starship's modules."}]}, {"indent": 0, "text": "Pencils & Scratch Paper: For tracking notes, tactical sketches, and fluctuating game states (Action Points, Light Wounds, Aggravated Wounds, and ammunition).", "runs": [{"style": "bold", "text": "Pencils & Scratch Paper:"}, {"style": "regular", "text": " For tracking notes, tactical sketches, and fluctuating game states (Action Points, Light Wounds, Aggravated Wounds, and ammunition)."}]}, {"indent": 0, "text": "Tokens or Markers: Simple counters (coins, poker chips, or glass beads) are useful for tracking Action Points and tactical positions during moment-to-moment encounters.", "runs": [{"style": "bold", "text": "Tokens or Markers:"}, {"style": "regular", "text": " Simple counters (coins, poker chips, or glass beads) are useful for tracking Action Points and tactical positions during moment-to-moment encounters."}]}, {"indent": 0, "text": "A Group of Friends: Corsair is designed for 3 to 5 players, including the Game Master.", "runs": [{"style": "bold", "text": "A Group of Friends:"}, {"style": "regular", "text": " Corsair is designed for "}, {"style": "bold", "text": "3 to 5 players"}, {"style": "regular", "text": ", including the Game Master."}]}]}, {"type": "callout", "variant": "callout", "title": "The Principle of Narration", "text": "Dice never roll in a vacuum. A roll represents physical friction: boots catching against grated decking, capacitors whining under peak load, or thruster gimbal bearings fighting reaction torque. Describe what your character physically does before picking up the dice.", "paragraphs": [[{"style": "regular", "text": "Dice never roll in a vacuum. A roll represents physical friction: boots catching against grated decking, capacitors whining under peak load, or thruster gimbal bearings fighting reaction torque. Describe what your character physically does before picking up the dice."}]]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "Reader's Guide: How to Use This Book", "runs": [{"style": "regular", "text": "Reader's Guide: How to Use This Book"}]}, {"type": "paragraph", "text": "This rulebook is organized into five functional parts designed to take you from foundational mechanics to active campaign play, interleaved with narrative fiction capturing the lived reality of the void:", "runs": [{"style": "regular", "text": "This rulebook is organized into five functional parts designed to take you from foundational mechanics to active campaign play, interleaved with narrative fiction capturing the lived reality of the void:"}]}, {"type": "heading", "level": 3, "text": "Part I: Core Rules & Engine", "runs": [{"style": "regular", "text": "Part I: Core Rules & Engine"}]}, {"type": "paragraph", "text": "The fundamental mechanics that power every test, decision, and scene in the game.", "runs": [{"style": "regular", "text": "The fundamental mechanics that power every test, decision, and scene in the game."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chapter 1 — Core Mechanics: The foundational rules of Attributes, Attribute Pairs, Simple Tests (binary success), Success Tests (degree of achievement), Complex Tests (action and quality), Upgrades & Downgrades, Gambits, Contests, Teamwork, Pacing & Action Points, and Effects.", "runs": [{"style": "bold", "text": "Chapter 1 — Core Mechanics:"}, {"style": "regular", "text": " The foundational rules of Attributes, Attribute Pairs, Simple Tests (binary success), Success Tests (degree of achievement), Complex Tests (action and quality), Upgrades & Downgrades, Gambits, Contests, Teamwork, Pacing & Action Points, and Effects."}]}, {"indent": 0, "text": "Interlude: Municipal Roadblock", "runs": [{"style": "bold", "text": "Interlude:"}, {"style": "regular", "text": " "}, {"style": "italic", "text": "Municipal Roadblock"}]}]}, {"type": "heading", "level": 3, "text": "Part II: Character Creation & Classes", "runs": [{"style": "regular", "text": "Part II: Character Creation & Classes"}]}, {"type": "paragraph", "text": "Everything you need to conceive, build, and advance your character.", "runs": [{"style": "regular", "text": "Everything you need to conceive, build, and advance your character."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chapter 2 — Player Characters: Core Attributes, Derived Attributes, Skills, Condition (wounds and stress), step-by-step Character Creation, origin lineages, Traits, and Character Advancement.", "runs": [{"style": "bold", "text": "Chapter 2 — Player Characters:"}, {"style": "regular", "text": " Core Attributes, Derived Attributes, Skills, Condition (wounds and stress), step-by-step Character Creation, origin lineages, Traits, and Character Advancement."}]}, {"indent": 0, "text": "Chapter 3 — Classes & MANTLE Rigs: The five operational chassis: the energy-channeling Conduit, the biochemical Hazard, the drone-linking Pilot, the frontline bulwark Vanguard, and the nanite-weaving Weaver.", "runs": [{"style": "bold", "text": "Chapter 3 — Classes & MANTLE Rigs:"}, {"style": "regular", "text": " The five operational chassis: the energy-channeling "}, {"style": "bold", "text": "Conduit"}, {"style": "regular", "text": ", the biochemical "}, {"style": "bold", "text": "Hazard"}, {"style": "regular", "text": ", the drone-linking "}, {"style": "bold", "text": "Pilot"}, {"style": "regular", "text": ", the frontline bulwark "}, {"style": "bold", "text": "Vanguard"}, {"style": "regular", "text": ", and the nanite-weaving "}, {"style": "bold", "text": "Weaver"}, {"style": "regular", "text": "."}]}, {"indent": 0, "text": "Interlude: Post War Head- and Heartaches", "runs": [{"style": "bold", "text": "Interlude:"}, {"style": "regular", "text": " "}, {"style": "italic", "text": "Post War Head- and Heartaches"}]}]}, {"type": "heading", "level": 3, "text": "Part III: Tactical Operations, Hardware & Voidcraft", "runs": [{"style": "regular", "text": "Part III: Tactical Operations, Hardware & Voidcraft"}]}, {"type": "paragraph", "text": "The tactical systems, armaments, voidcraft, and operational downtime that keep Corsairs alive and solvent.", "runs": [{"style": "regular", "text": "The tactical systems, armaments, voidcraft, and operational downtime that keep Corsairs alive and solvent."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chapter 4 — Tactical Combat: Movement, grid and abstract occupancy, close-quarters combat (CQC), dynamic cover, and damage resolution.", "runs": [{"style": "bold", "text": "Chapter 4 — Tactical Combat:"}, {"style": "regular", "text": " Movement, grid and abstract occupancy, close-quarters combat (CQC), dynamic cover, and damage resolution."}]}, {"indent": 0, "text": "Chapter 5 — Personal Armory & Gear: Load rules, field repairs, Melee Weapons, Firearms, Armor, and Tactical Gear.", "runs": [{"style": "bold", "text": "Chapter 5 — Personal Armory & Gear:"}, {"style": "regular", "text": " Load rules, field repairs, Melee Weapons, Firearms, Armor, and Tactical Gear."}]}, {"indent": 0, "text": "Chapter 6 — Starships & Space Combat: Starship operations, Newtonian macro-grid and dogfight combat, Ship Weapons, Internal Modules, and The Hangar Bay fleet registry.", "runs": [{"style": "bold", "text": "Chapter 6 — Starships & Space Combat:"}, {"style": "regular", "text": " Starship operations, Newtonian macro-grid and dogfight combat, Ship Weapons, Internal Modules, and The Hangar Bay fleet registry."}]}, {"indent": 0, "text": "Chapter 7 — Downtime & Crew Operations: The 24-hour downtime cycle, shifts, Supplies, medical recovery, starship maintenance, commercial bazaars, and the master d100 freelance odd jobs table.", "runs": [{"style": "bold", "text": "Chapter 7 — Downtime & Crew Operations:"}, {"style": "regular", "text": " The 24-hour downtime cycle, shifts, Supplies, medical recovery, starship maintenance, commercial bazaars, and the master d100 freelance odd jobs table."}]}, {"indent": 0, "text": "Interlude: The Mathematics of the Great Tithe", "runs": [{"style": "bold", "text": "Interlude:"}, {"style": "regular", "text": " "}, {"style": "italic", "text": "The Mathematics of the Great Tithe"}]}]}, {"type": "heading", "level": 3, "text": "Part IV: Worlds of the Sphere (The Setting & Lore)", "runs": [{"style": "regular", "text": "Part IV: Worlds of the Sphere (The Setting & Lore)"}]}, {"type": "paragraph", "text": "The celestial gazetteer, faction dossiers, and public history of the setting.", "runs": [{"style": "regular", "text": "The celestial gazetteer, faction dossiers, and public history of the setting."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chapter 8 — The Sphere: Macro-engineering of the Sphere, orbital corridors, Landfall and the Fume Cluster, the X'ara Cluster, and the lawless Wanabo Frontier.", "runs": [{"style": "bold", "text": "Chapter 8 — The Sphere:"}, {"style": "regular", "text": " Macro-engineering of the Sphere, orbital corridors, Landfall and the Fume Cluster, the X'ara Cluster, and the lawless Wanabo Frontier."}]}, {"indent": 0, "text": "Chapter 9 — Factions of the Sphere: Dossiers on the Flotilla, Sovereign Colonies, Megacorporations, Civilian Institutions, the Corsair Organization, Underworld Syndicates, Alien Powers, and the 518 AA Timeline.", "runs": [{"style": "bold", "text": "Chapter 9 — Factions of the Sphere:"}, {"style": "regular", "text": " Dossiers on the Flotilla, Sovereign Colonies, Megacorporations, Civilian Institutions, the Corsair Organization, Underworld Syndicates, Alien Powers, and the 518 AA Timeline."}]}, {"indent": 0, "text": "Interlude: Space Tourism", "runs": [{"style": "bold", "text": "Interlude:"}, {"style": "regular", "text": " "}, {"style": "italic", "text": "Space Tourism"}]}]}, {"type": "heading", "level": 3, "text": "Part V: Running the Game & Classified Vault (The GM Section)", "runs": [{"style": "regular", "text": "Part V: Running the Game & Classified Vault (The GM Section)"}]}, {"type": "paragraph", "text": "Procedures, campaign structures, threat rosters, high-tier prototypes, and cosmic secrets for the Game Master.", "runs": [{"style": "regular", "text": "Procedures, campaign structures, threat rosters, high-tier prototypes, and cosmic secrets for the Game Master."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chapter 10 — Running the Game: Tracks, Time Management, Social Interactions, Stealth & Infiltration, Investigation & Exploration, Chases & Pursuits, and NPC Guidelines.", "runs": [{"style": "bold", "text": "Chapter 10 — Running the Game:"}, {"style": "regular", "text": " Tracks, Time Management, Social Interactions, Stealth & Infiltration, Investigation & Exploration, Chases & Pursuits, and NPC Guidelines."}]}, {"indent": 0, "text": "Chapter 11 — Adversaries, Contracts & Exotic Hardware: The Bestiary, Adversary Voidcraft, Exotic Hardware prototypes and Precursor relics, and the procedural Mission Generator.", "runs": [{"style": "bold", "text": "Chapter 11 — Adversaries, Contracts & Exotic Hardware:"}, {"style": "regular", "text": " The Bestiary, Adversary Voidcraft, Exotic Hardware prototypes and Precursor relics, and the procedural Mission Generator."}]}, {"indent": 0, "text": "Chapter 12 — The Forbidden Archives: Strictly confidential Game Master dossier revealing the unredacted cosmic origins of the Sphere, the true history behind the Precursor ruins, and the hidden agendas moving beneath 518 AA.", "runs": [{"style": "bold", "text": "Chapter 12 — The Forbidden Archives:"}, {"style": "regular", "text": " Strictly confidential Game Master dossier revealing the unredacted cosmic origins of the Sphere, the true history behind the Precursor ruins, and the hidden agendas moving beneath 518 AA."}]}]}, {"type": "heading", "level": 3, "text": "Back Matter", "runs": [{"style": "regular", "text": "Back Matter"}]}, {"type": "paragraph", "text": "Quick-lookup reference material for play at the table.", "runs": [{"style": "regular", "text": "Quick-lookup reference material for play at the table."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Appendix A — Glossary: Alphabetical reference of mechanical rules terminology and public setting vocabulary across the Sphere.", "runs": [{"style": "bold", "text": "Appendix A — Glossary:"}, {"style": "regular", "text": " Alphabetical reference of mechanical rules terminology and public setting vocabulary across the Sphere."}]}]}], "link_warnings": []}, {"source_file": "00_front_matter/03_welcome_to_the_sphere.md", "word_count": 1018, "blocks": [{"type": "heading", "level": 1, "text": "Welcome to the Sphere", "runs": [{"style": "regular", "text": "Welcome to the Sphere"}]}, {"type": "callout", "variant": "callout", "title": "The Setting at a Glance", "text": "***Corsair*** is a tabletop roleplaying game of high-stakes frontier adventure, mystery, and intrigue, blending the mythic wonder of **Space Fantasy** with the grounded weight of **Hard Science Fiction**. Set within the **Sphere**—a breathtaking, macro-engineered solar system featuring more than a hundred habitable worlds locked in tight binary orbits around colossal gas giants—the setting pairs ancient cosmic dragons, forgotten alien vaults, and diverse lineages with the tangible reality of sub-light orbital mechanics and kinetic weaponry.\n\nYou and your crew play a **Corsair Cell**: licensed, independent operatives flying a nimble starship with a cross-jurisdictional charter. When planetary law ends at the clouds and the naval peacekeepers are light-minutes away, your sponsors call on you. Whether investigating corporate sabotage in an orbital arcology, braving hazardous Precursor ruins in search of lost technology, unmasking political conspiracies, or negotiating tense standoffs across a fraying frontier, your crew stands as the thin line holding a young civilization together.", "paragraphs": [[{"style": "bold_italic", "text": "Corsair"}, {"style": "regular", "text": " is a tabletop roleplaying game of high-stakes frontier adventure, mystery, and intrigue, blending the mythic wonder of "}, {"style": "bold", "text": "Space Fantasy"}, {"style": "regular", "text": " with the grounded weight of "}, {"style": "bold", "text": "Hard Science Fiction"}, {"style": "regular", "text": ". Set within the "}, {"style": "bold", "text": "Sphere"}, {"style": "regular", "text": "—a breathtaking, macro-engineered solar system featuring more than a hundred habitable worlds locked in tight binary orbits around colossal gas giants—the setting pairs ancient cosmic dragons, forgotten alien vaults, and diverse lineages with the tangible reality of sub-light orbital mechanics and kinetic weaponry."}], [{"style": "regular", "text": "You and your crew play a "}, {"style": "bold", "text": "Corsair Cell"}, {"style": "regular", "text": ": licensed, independent operatives flying a nimble starship with a cross-jurisdictional charter. When planetary law ends at the clouds and the naval peacekeepers are light-minutes away, your sponsors call on you. Whether investigating corporate sabotage in an orbital arcology, braving hazardous Precursor ruins in search of lost technology, unmasking political conspiracies, or negotiating tense standoffs across a fraying frontier, your crew stands as the thin line holding a young civilization together."}]]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "The Clockwork Heavens", "runs": [{"style": "regular", "text": "The Clockwork Heavens"}]}, {"type": "paragraph", "text": "Five hundred years ago, automated seed arks brought the survivors of four dying worlds into the Sphere. Rather than a naturally accreted stellar system, the Sphere is a marvel of celestial engineering: concentric rings of massive gas giants locked in gravitational harmony around a quiet Orange Dwarf star.", "runs": [{"style": "regular", "text": "Five hundred years ago, automated seed arks brought the survivors of four dying worlds into the "}, {"style": "bold", "text": "Sphere"}, {"style": "regular", "text": ". Rather than a naturally accreted stellar system, the Sphere is a marvel of celestial engineering: concentric rings of massive gas giants locked in gravitational harmony around a quiet Orange Dwarf star."}]}, {"type": "paragraph", "text": "Within the magnetic shelters of these gas giants, terrestrial worlds orbit in close-knit binary pairs. Separated by mere tens of thousands of kilometers, neighboring moons hang like colossal jewels in each other's skies. Yet for all its mythic grandeur, everyday survival in the Sphere is governed by strict, tangible physical laws:", "runs": [{"style": "regular", "text": "Within the magnetic shelters of these gas giants, terrestrial worlds orbit in close-knit binary pairs. Separated by mere tens of thousands of kilometers, neighboring moons hang like colossal jewels in each other's skies. Yet for all its mythic grandeur, everyday survival in the Sphere is governed by strict, tangible physical laws:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "No Faster-Than-Light Travel: Interplanetary transit relies entirely on continuous-thrust fusion engines burning along calculated Brachistochrone trajectories. Hopping between twin binary moons takes mere hours, while journeys across the deep void between neighboring gas giants take only a few days.", "runs": [{"style": "bold", "text": "No Faster-Than-Light Travel"}, {"style": "regular", "text": ": Interplanetary transit relies entirely on continuous-thrust fusion engines burning along calculated Brachistochrone trajectories. Hopping between twin binary moons takes mere hours, while journeys across the deep void between neighboring gas giants take only a few days."}]}, {"indent": 0, "text": "No Artificial Gravity: Stations and ships obey Newtonian physics. Gravity exists only when an engine is under thrust or when an orbital station's habitat rings are spinning. Everywhere else, life is defined by magnetic boots, safety tethers, and the silent float of microgravity.", "runs": [{"style": "bold", "text": "No Artificial Gravity"}, {"style": "regular", "text": ": Stations and ships obey Newtonian physics. Gravity exists only when an engine is under thrust or when an orbital station's habitat rings are spinning. Everywhere else, life is defined by magnetic boots, safety tethers, and the silent float of microgravity."}]}, {"indent": 0, "text": "Kinetic and Thermal Realities: In place of energy shields or disintegrator beams, ships and ground operatives rely on layered composite armor, point-defense lasers, and ballistic firearms. Every burning engine and fired weapon generates waste heat that must be carefully radiated into the vacuum through glowing thermal arrays.", "runs": [{"style": "bold", "text": "Kinetic and Thermal Realities"}, {"style": "regular", "text": ": In place of energy shields or disintegrator beams, ships and ground operatives rely on layered composite armor, point-defense lasers, and ballistic firearms. Every burning engine and fired weapon generates waste heat that must be carefully radiated into the vacuum through glowing thermal arrays."}]}, {"indent": 0, "text": "The Living Dragons: The titans of the void are not mere myths, but colossal, ancient biological entities that navigate the vacuum using internal bio-fusion dynamos. From gentle Goldheart watching over Landfall to the thunderous Stormdrinker circling the electrical storm-wells of Nimbus, dragons are sovereign beings whose presence and alliances shape the fate of entire worlds.", "runs": [{"style": "bold", "text": "The Living Dragons"}, {"style": "regular", "text": ": The titans of the void are not mere myths, but colossal, ancient biological entities that navigate the vacuum using internal bio-fusion dynamos. From gentle Goldheart watching over Landfall to the thunderous Stormdrinker circling the electrical storm-wells of Nimbus, dragons are sovereign beings whose presence and alliances shape the fate of entire worlds."}]}]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "Ten Lineages, Two Philosophies", "runs": [{"style": "regular", "text": "Ten Lineages, Two Philosophies"}]}, {"type": "paragraph", "text": "Newcomer civilization is composed of ten distinct lineages, reimagining classic fantasy archetypes through an evolutionary and biological lens. All trace their ancestry back to the four original seed arks: the adaptable Humans, the crest-bearing and cold-blooded Naga, the dense-skinned and crystalline-eyed Craggen, and the tall, chlorophyllic Sylvan.", "runs": [{"style": "regular", "text": "Newcomer civilization is composed of ten distinct lineages, reimagining classic fantasy archetypes through an evolutionary and biological lens. All trace their ancestry back to the four original seed arks: the adaptable "}, {"style": "bold", "text": "Humans"}, {"style": "regular", "text": ", the crest-bearing and cold-blooded "}, {"style": "bold", "text": "Naga"}, {"style": "regular", "text": ", the dense-skinned and crystalline-eyed "}, {"style": "bold", "text": "Craggen"}, {"style": "regular", "text": ", and the tall, chlorophyllic "}, {"style": "bold", "text": "Sylvan"}, {"style": "regular", "text": "."}]}, {"type": "paragraph", "text": "Over five centuries of shared survival on Landfall and across the moons, six natural hybrid lineages took root: the draconic Drakelings, graceful Elves, ingenious Gnomes, stout and enduring Dwarves, nimble Kobolds, and towering Trolls.", "runs": [{"style": "regular", "text": "Over five centuries of shared survival on Landfall and across the moons, six natural hybrid lineages took root: the draconic "}, {"style": "bold", "text": "Drakelings"}, {"style": "regular", "text": ", graceful "}, {"style": "bold", "text": "Elves"}, {"style": "regular", "text": ", ingenious "}, {"style": "bold", "text": "Gnomes"}, {"style": "regular", "text": ", stout and enduring "}, {"style": "bold", "text": "Dwarves"}, {"style": "regular", "text": ", nimble "}, {"style": "bold", "text": "Kobolds"}, {"style": "regular", "text": ", and towering "}, {"style": "bold", "text": "Trolls"}, {"style": "regular", "text": "."}]}, {"type": "paragraph", "text": "Yet, as the species intermingled, a profound philosophical rift divided Newcomer society:", "runs": [{"style": "regular", "text": "Yet, as the species intermingled, a profound philosophical rift divided Newcomer society:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Integrationism: The dominant cultural current, championed in metropolitan melting pots like Crossroads and Cloudspire. Integrationists believe that cultural blending, shared destiny, and inter-lineage solidarity represent the true future of the Sphere.", "runs": [{"style": "bold", "text": "Integrationism"}, {"style": "regular", "text": ": The dominant cultural current, championed in metropolitan melting pots like Crossroads and Cloudspire. Integrationists believe that cultural blending, shared destiny, and inter-lineage solidarity represent the true future of the Sphere."}]}, {"indent": 0, "text": "Preservationism: A traditionalist movement born from filial reverence for lost homeworlds. Preservationists maintain insular, single-lineage settlements on the outward frontiers, dedicated to keeping ancestral bloodlines, cultural rituals, and ancient languages pure to honor their forgotten ancestors.", "runs": [{"style": "bold", "text": "Preservationism"}, {"style": "regular", "text": ": A traditionalist movement born from filial reverence for lost homeworlds. Preservationists maintain insular, single-lineage settlements on the outward frontiers, dedicated to keeping ancestral bloodlines, cultural rituals, and ancient languages pure to honor their forgotten ancestors."}]}]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "The Law of the Void", "runs": [{"style": "regular", "text": "The Law of the Void"}]}, {"type": "paragraph", "text": "Order across the populated moons is governed by the Skyline Accords, a historic treaty that divided civilization into two distinct realms of legal authority:", "runs": [{"style": "regular", "text": "Order across the populated moons is governed by the "}, {"style": "bold", "text": "Skyline Accords"}, {"style": "regular", "text": ", a historic treaty that divided civilization into two distinct realms of legal authority:"}]}, {"type": "list", "ordered": true, "items": [{"indent": 0, "text": "The Sovereign Moons: Planetary governments hold total jurisdiction within their atmospheric gravity wells, enforcing their own local laws, taxation, and colonial charters.", "runs": [{"style": "bold", "text": "The Sovereign Moons"}, {"style": "regular", "text": ": Planetary governments hold total jurisdiction within their atmospheric gravity wells, enforcing their own local laws, taxation, and colonial charters."}]}, {"indent": 0, "text": "The Flotilla: A massive, neutral peacekeeping fleet that holds supreme jurisdiction over open space, orbital transfer corridors, Lagrange stations, and void shipping lanes.", "runs": [{"style": "bold", "text": "The Flotilla"}, {"style": "regular", "text": ": A massive, neutral peacekeeping fleet that holds supreme jurisdiction over open space, orbital transfer corridors, Lagrange stations, and void shipping lanes."}]}]}, {"type": "paragraph", "text": "While this separation prevented civil war, it created a dangerous legal seam. Smugglers, corporate raiders, rogue mercenaries, and political conspirators routinely commit crimes in planetary skies and burn into orbit, daring local authorities to chase them past their legal boundaries.", "runs": [{"style": "regular", "text": "While this separation prevented civil war, it created a dangerous legal seam. Smugglers, corporate raiders, rogue mercenaries, and political conspirators routinely commit crimes in planetary skies and burn into orbit, daring local authorities to chase them past their legal boundaries."}]}, {"type": "thematic_break"}, {"type": "heading", "level": 2, "text": "The New Wave: Your Role as Corsairs", "runs": [{"style": "regular", "text": "The New Wave: Your Role as Corsairs"}]}, {"type": "paragraph", "text": "To bridge this jurisdictional void, the Flotilla and colonial administrations established the Corsairs—autonomous specialist crews granted cross-jurisdictional mandates to operate seamlessly from planetary mud to the cold vacuum of deep orbit.", "runs": [{"style": "regular", "text": "To bridge this jurisdictional void, the Flotilla and colonial administrations established the "}, {"style": "bold", "text": "Corsairs"}, {"style": "regular", "text": "—autonomous specialist crews granted cross-jurisdictional mandates to operate seamlessly from planetary mud to the cold vacuum of deep orbit."}]}, {"type": "paragraph", "text": "The year is 518 AA. Exactly one decade ago, the apocalyptic Frontier War against the Orkish Empire and the catastrophic fall of the ancient alien super-dreadnought Evergaol shattered the Flotilla's veteran battle fleet. With naval hulls in short supply and the frontier fraying under piracy, corporate land-grabs, and border skirmishes, the Colonial Forum has issued emergency charters to recruit a New Wave of Corsairs.", "runs": [{"style": "regular", "text": "The year is "}, {"style": "bold", "text": "518 AA"}, {"style": "regular", "text": ". Exactly one decade ago, the apocalyptic Frontier War against the Orkish Empire and the catastrophic fall of the ancient alien super-dreadnought "}, {"style": "italic", "text": "Evergaol"}, {"style": "regular", "text": " shattered the Flotilla's veteran battle fleet. With naval hulls in short supply and the frontier fraying under piracy, corporate land-grabs, and border skirmishes, the Colonial Forum has issued emergency charters to recruit a "}, {"style": "bold", "text": "New Wave of Corsairs"}, {"style": "regular", "text": "."}]}, {"type": "heading", "level": 3, "text": "The Corsair Cell", "runs": [{"style": "regular", "text": "The Corsair Cell"}]}, {"type": "paragraph", "text": "As players, you form a Corsair Cell—a tight-knit crew of 3 to 5 specialists operating aboard an agile, multi-role starship. Every cell is unique:", "runs": [{"style": "regular", "text": "As players, you form a "}, {"style": "bold", "text": "Corsair Cell"}, {"style": "regular", "text": "—a tight-knit crew of 3 to 5 specialists operating aboard an agile, multi-role starship. Every cell is unique:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Diverse Sponsors: Legitimate Corsairs are backed by multiple Sponsors—such as a Flotilla naval officer, a planetary governor, a megacorporation, or an independent union. By drawing support from competing factions, your crew preserves its operational neutrality.", "runs": [{"style": "bold", "text": "Diverse Sponsors"}, {"style": "regular", "text": ": Legitimate Corsairs are backed by multiple Sponsors—such as a Flotilla naval officer, a planetary governor, a megacorporation, or an independent union. By drawing support from competing factions, your crew preserves its operational neutrality."}]}, {"indent": 0, "text": "The Oversight Committee: While your mandate gives you sweeping legal authority to carry arms, execute investigations, and use proportional force, you are not above the law. An Oversight Committee of retired veteran Corsairs and civilian delegates reviews contract petitions and investigates agent misconduct.", "runs": [{"style": "bold", "text": "The Oversight Committee"}, {"style": "regular", "text": ": While your mandate gives you sweeping legal authority to carry arms, execute investigations, and use proportional force, you are not above the law. An Oversight Committee of retired veteran Corsairs and civilian delegates reviews contract petitions and investigates agent misconduct."}]}, {"indent": 0, "text": "Total Freedom of Approach: Whether your crew operates as righteous investigators, daring explorers of lost Precursor ruins, gritty bounty hunters, diplomatic fixers, or razor-sharp corporate troubleshooters, how you resolve your contracts is entirely up to you.", "runs": [{"style": "bold", "text": "Total Freedom of Approach"}, {"style": "regular", "text": ": Whether your crew operates as righteous investigators, daring explorers of lost Precursor ruins, gritty bounty hunters, diplomatic fixers, or razor-sharp corporate troubleshooters, how you resolve your contracts is entirely up to you."}]}]}, {"type": "paragraph", "text": "Check your mag-boots, calibrate your drive plumes, and load your magazines. The void is waiting.", "runs": [{"style": "regular", "text": "Check your mag-boots, calibrate your drive plumes, and load your magazines. The void is waiting."}]}], "link_warnings": []}, {"source_file": "00_front_matter/04_the_corsairs_of_the_sphere.md", "word_count": 938, "blocks": [{"type": "heading", "level": 1, "text": "The Corsairs of the Sphere", "runs": [{"style": "regular", "text": "The Corsairs of the Sphere"}]}, {"type": "paragraph", "text": "The Corsair system was established to manage jurisdictional friction between the Flotilla and the Sovereign Moons. It provides a mechanism for cross-jurisdictional operations in cases where local laws and orbital regulations overlap.", "runs": [{"style": "regular", "text": "The Corsair system was established to manage jurisdictional friction between the "}, {"style": "bold", "text": "Flotilla"}, {"style": "regular", "text": " and the "}, {"style": "bold", "text": "Sovereign Moons"}, {"style": "regular", "text": ". It provides a mechanism for cross-jurisdictional operations in cases where local laws and orbital regulations overlap."}]}, {"type": "paragraph", "text": "Corsairs are operatives granted a cross-jurisdictional mandate to operate in both planetary and orbital environments.", "runs": [{"style": "regular", "text": "Corsairs are operatives granted a cross-jurisdictional mandate to operate in both planetary and orbital environments."}]}, {"type": "heading", "level": 2, "text": "Background and Origins", "runs": [{"style": "regular", "text": "Background and Origins"}]}, {"type": "paragraph", "text": "The Corsairs originated as a specialized division within the Patrol Wing following a landmark legal decision that established their jurisdiction to operate seamlessly across both orbital space and planetary surfaces. Initially, their mandate was focused on cross-jurisdictional investigations and bounty hunting. However, as the system proved its utility, both the Flotilla and the planetary colonies began offloading other critical duties. Today, Corsair cells are regularly tasked with localized law enforcement, reconnaissance, search and rescue, and recovery operations—missions ideally suited for a small, versatile crew.", "runs": [{"style": "regular", "text": "The Corsairs originated as a specialized division within the Patrol Wing following a landmark legal decision that established their jurisdiction to operate seamlessly across both orbital space and planetary surfaces. Initially, their mandate was focused on cross-jurisdictional investigations and bounty hunting. However, as the system proved its utility, both the Flotilla and the planetary colonies began offloading other critical duties. Today, Corsair cells are regularly tasked with localized law enforcement, reconnaissance, search and rescue, and recovery operations—missions ideally suited for a small, versatile crew."}]}, {"type": "heading", "level": 2, "text": "Organizational Structure", "runs": [{"style": "regular", "text": "Organizational Structure"}]}, {"type": "paragraph", "text": "The Corsair organization stands on three fundamental pillars: the Sponsors, the Oversight Committee, and the Corsair Cells.", "runs": [{"style": "regular", "text": "The Corsair organization stands on three fundamental pillars: the Sponsors, the Oversight Committee, and the Corsair Cells."}]}, {"type": "heading", "level": 3, "text": "The Sponsors", "runs": [{"style": "regular", "text": "The Sponsors"}]}, {"type": "paragraph", "text": "Behind every Corsair, there is a major power in the Sphere that sponsored their entry into the organization. The system could not exist without the sponsors who grant the means for it to operate, both in terms of granting them legal jurisdiction and in terms of funding their existence.", "runs": [{"style": "regular", "text": "Behind every Corsair, there is a major power in the Sphere that sponsored their entry into the organization. The system could not exist without the sponsors who grant the means for it to operate, both in terms of granting them legal jurisdiction and in terms of funding their existence."}]}, {"type": "paragraph", "text": "Being a sponsor grants you the right to bring matters to the attention of the Corsair Cells. When you need a perceived injustice or a threat investigated or handled, you can directly petition the organization to act.", "runs": [{"style": "regular", "text": "Being a sponsor grants you the right to bring matters to the attention of the Corsair Cells. When you need a perceived injustice or a threat investigated or handled, you can directly petition the organization to act."}]}, {"type": "paragraph", "text": "In exchange, they are required to fund the entry of at least one member into the Corsairs, the majority of which is for the ship they will be operating from. Sponsors handpick the individuals who become Corsair agents and provide their initial funding.", "runs": [{"style": "regular", "text": "In exchange, they are required to fund the entry of at least one member into the Corsairs, the majority of which is for the ship they will be operating from. Sponsors handpick the individuals who become Corsair agents and provide their initial funding."}]}, {"type": "paragraph", "text": "Furthermore, sponsors gain a voice in the organization's governance. Representatives from each sponsor sit on the Sponsor Board, allowing them to vote on broader decisions that concern the organization's overall policies, budget, and leadership.", "runs": [{"style": "regular", "text": "Furthermore, sponsors gain a voice in the organization's governance. Representatives from each sponsor sit on the Sponsor Board, allowing them to vote on broader decisions that concern the organization's overall policies, budget, and leadership."}]}, {"type": "paragraph", "text": "The biggest sponsors of the Corsairs are the Flotilla and the Colonies, but there are also a number of smaller organizations that have been granted sponsorship, such as corporations, NGOs, and even private individuals.", "runs": [{"style": "regular", "text": "The biggest sponsors of the Corsairs are the Flotilla and the Colonies, but there are also a number of smaller organizations that have been granted sponsorship, such as corporations, NGOs, and even private individuals."}]}, {"type": "heading", "level": 3, "text": "The Oversight Committee", "runs": [{"style": "regular", "text": "The Oversight Committee"}]}, {"type": "paragraph", "text": "To prevent sponsors from wielding the Corsairs as personal weapons or using them to advance partisan agendas, the organization is supervised by the Oversight Committee. This body is composed of former Corsair agents with exemplary service records, alongside civilian officials approved by the Sponsor Board.", "runs": [{"style": "regular", "text": "To prevent sponsors from wielding the Corsairs as personal weapons or using them to advance partisan agendas, the organization is supervised by the Oversight Committee. This body is composed of former Corsair agents with exemplary service records, alongside civilian officials approved by the Sponsor Board."}]}, {"type": "paragraph", "text": "The Committee's role is twofold:", "runs": [{"style": "regular", "text": "The Committee's role is twofold:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Contract Review: They evaluate all contracts submitted by sponsors to ensure they serve the public interest and the common good, filtering out requests that are purely self-serving or malicious.", "runs": [{"style": "bold", "text": "Contract Review"}, {"style": "regular", "text": ": They evaluate all contracts submitted by sponsors to ensure they serve the public interest and the common good, filtering out requests that are purely self-serving or malicious."}]}, {"indent": 0, "text": "Internal Investigations: They investigate allegations of misconduct or inappropriate behavior by active Corsair agents, holding the authority to hand down disciplinary actions or strip agents of their mandate if found guilty.", "runs": [{"style": "bold", "text": "Internal Investigations"}, {"style": "regular", "text": ": They investigate allegations of misconduct or inappropriate behavior by active Corsair agents, holding the authority to hand down disciplinary actions or strip agents of their mandate if found guilty."}]}]}, {"type": "heading", "level": 3, "text": "The Corsair Cell: The Fundamental Unit", "runs": [{"style": "regular", "text": "The Corsair Cell: The Fundamental Unit"}]}, {"type": "paragraph", "text": "The Corsair system is decentralized and operates through the Corsair Cell. Each cell is a small, autonomous group of 3 to 5 specialists based on a single, high-performance vessel.", "runs": [{"style": "regular", "text": "The Corsair system is decentralized and operates through the "}, {"style": "bold", "text": "Corsair Cell"}, {"style": "regular", "text": ". Each cell is a small, autonomous group of "}, {"style": "bold", "text": "3 to 5 specialists"}, {"style": "regular", "text": " based on a single, high-performance vessel."}]}, {"type": "paragraph", "text": "This small-scale structure is a strategic choice: a single vessel can operate in crowded spaceports like Pelagia, dock at Nimbus refineries, or land at fringe cliffside hangars on Karmine without the political implications of a military deployment. This versatility allows cells to handle investigations and tactical operations that would otherwise be complicated by interplanetary bureaucracy.", "runs": [{"style": "regular", "text": "This small-scale structure is a strategic choice: a single vessel can operate in crowded spaceports like "}, {"style": "bold", "text": "Pelagia"}, {"style": "regular", "text": ", dock at "}, {"style": "bold", "text": "Nimbus"}, {"style": "regular", "text": " refineries, or land at fringe cliffside hangars on "}, {"style": "bold", "text": "Karmine"}, {"style": "regular", "text": " without the political implications of a military deployment. This versatility allows cells to handle investigations and tactical operations that would otherwise be complicated by interplanetary bureaucracy."}]}, {"type": "paragraph", "text": "Collaborative Cell Structure & Impartiality: To ensure neutrality, every cell is a mandatory collaboration between different Sponsors. Candidates are typically placed into cells with mixed sponsorships. This structure provides a self-policing environment; because members represent different interests, the cell is discouraged from serving any single power's exclusive agenda, enforcing their impartiality.", "runs": [{"style": "bold", "text": "Collaborative Cell Structure & Impartiality:"}, {"style": "regular", "text": " To ensure neutrality, every cell is a mandatory collaboration between different "}, {"style": "bold", "text": "Sponsors"}, {"style": "regular", "text": ". Candidates are typically placed into cells with mixed sponsorships. This structure provides a self-policing environment; because members represent different interests, the cell is discouraged from serving any single power's exclusive agenda, enforcing their impartiality."}]}, {"type": "heading", "level": 2, "text": "Recruitment and Selection", "runs": [{"style": "regular", "text": "Recruitment and Selection"}]}, {"type": "paragraph", "text": "Becoming a Corsair agent is a prestigious but difficult path. There are two primary avenues for entering the organization:", "runs": [{"style": "regular", "text": "Becoming a Corsair agent is a prestigious but difficult path. There are two primary avenues for entering the organization:"}]}, {"type": "heading", "level": 3, "text": "The Institutional Path", "runs": [{"style": "regular", "text": "The Institutional Path"}]}, {"type": "paragraph", "text": "Candidates can enlist directly with a major sponsor—such as the Flotilla or a colonial law enforcement agency—and work their way through the ranks. Outstanding performance, dedication, and recommendations from superiors within these organizations can eventually lead to a nomination for sponsorship as a Corsair agent.", "runs": [{"style": "regular", "text": "Candidates can enlist directly with a major sponsor—such as the Flotilla or a colonial law enforcement agency—and work their way through the ranks. Outstanding performance, dedication, and recommendations from superiors within these organizations can eventually lead to a nomination for sponsorship as a Corsair agent."}]}, {"type": "heading", "level": 3, "text": "The Freelance Path", "runs": [{"style": "regular", "text": "The Freelance Path"}]}, {"type": "paragraph", "text": "Alternatively, individuals can build a reputation through bounty hunting, security consulting, or other freelance work across the Sphere. When a sponsor cannot find a suitable nominee within their own ranks, they often turn to established freelancers. To facilitate this, retired Corsairs run several smaller organizations and networks dedicated to mentoring promising freelancers; recommendations from these veterans carry significant weight with the Sponsor Board.", "runs": [{"style": "regular", "text": "Alternatively, individuals can build a reputation through bounty hunting, security consulting, or other freelance work across the Sphere. When a sponsor cannot find a suitable nominee within their own ranks, they often turn to established freelancers. To facilitate this, retired Corsairs run several smaller organizations and networks dedicated to mentoring promising freelancers; recommendations from these veterans carry significant weight with the Sponsor Board."}]}, {"type": "heading", "level": 2, "text": "Operational Variations: Freelancers and Rogue Cells", "runs": [{"style": "regular", "text": "Operational Variations: Freelancers and Rogue Cells"}]}, {"type": "paragraph", "text": "While the standard mandate establishes chartered cells sponsored by major powers and equipped with dedicated starships, two distinct operational variations operate across the Sphere:", "runs": [{"style": "regular", "text": "While the standard mandate establishes chartered cells sponsored by major powers and equipped with dedicated starships, two distinct operational variations operate across the Sphere:"}]}, {"type": "heading", "level": 3, "text": "Freelancer Crews (Aspirants)", "runs": [{"style": "regular", "text": "Freelancer Crews (Aspirants)"}]}, {"type": "paragraph", "text": "Not all who seek to become Corsairs have secured a charter or a ship. Freelancer crews operate on the ground level, taking contract security, planetary tracking, and low-level salvage to prove their capabilities to watching sponsor scouts. Without a personal vessel, they rely on commercial transport, cargo shuttles, and station transit across the Sovereign Moons, striving to build the reputation needed to earn a sponsor's backing.", "runs": [{"style": "regular", "text": "Not all who seek to become Corsairs have secured a charter or a ship. Freelancer crews operate on the ground level, taking contract security, planetary tracking, and low-level salvage to prove their capabilities to watching sponsor scouts. Without a personal vessel, they rely on commercial transport, cargo shuttles, and station transit across the Sovereign Moons, striving to build the reputation needed to earn a sponsor's backing."}]}, {"type": "heading", "level": 3, "text": "Rogue Corsairs (Outlaws)", "runs": [{"style": "regular", "text": "Rogue Corsairs (Outlaws)"}]}, {"type": "paragraph", "text": "At the opposite end of the spectrum are Rogue Corsairs—operatives who were stripped of their mandate by the Oversight Committee, broke strict neutrality protocols, or walked away from corrupt superiors. Operating unregistered, jury-rigged, or re-flagged starships, rogue cells take on high-risk, legally questionable contracts in the grey and black markets. Though officially hunted as outlaws, many maintain precarious backchannel contacts, mutual blackmail arrangements, or clandestine pipelines with their former sponsors.", "runs": [{"style": "regular", "text": "At the opposite end of the spectrum are Rogue Corsairs—operatives who were stripped of their mandate by the Oversight Committee, broke strict neutrality protocols, or walked away from corrupt superiors. Operating unregistered, jury-rigged, or re-flagged starships, rogue cells take on high-risk, legally questionable contracts in the grey and black markets. Though officially hunted as outlaws, many maintain precarious backchannel contacts, mutual blackmail arrangements, or clandestine pipelines with their former sponsors."}]}], "link_warnings": []}]};

// Close any existing documents to keep session clean
for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

// ----------------------------------------------------------------------------
// 1. LOAD ASSETS FROM DESKTOP SANDBOX
// ----------------------------------------------------------------------------
const assetsDir     = Application.userDesktopPath + '/corsair_generated_assets';
const bmCover       = Bitmap.loadFromFile(assetsDir + '/cover_active.jpg');
const bmBgSphere    = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar        = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter00   = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_00.png');
const bmBannerHull  = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmCallout     = Bitmap.loadFromFile(assetsDir + '/panel_hull_breach_callout.png');
const bmDiagOrbits  = Bitmap.loadFromFile(assetsDir + '/diag_orbits_atlas.png');

// ----------------------------------------------------------------------------
// 2. RESOLVE SPECIMEN L TYPOGRAPHY
// ----------------------------------------------------------------------------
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
const fontBodySemi = bahnFam     ? bahnFam.getFont(11)    : null;
const fontBodyBold = bahnFam     ? bahnFam.getFont(14)    : null;
const fontBodyItal = corbelFam   ? corbelFam.getFont(3)   : null;
const fontMono     = consolasFam ? consolasFam.getFont(0) : null;
const fontMonoBold = consolasFam ? consolasFam.getFont(2) : null;

if (!fontHeroBold || !fontDisplayBold || !fontDisplaySemi || !fontBody || !fontBodySemi || !fontBodyBold || !fontBodyItal || !fontMono || !fontMonoBold) {
    throw new Error('Missing required Specimen L font family');
}

// ----------------------------------------------------------------------------
// 3. SPECIMEN L PALETTE TOKENS
// ----------------------------------------------------------------------------
const colGlacier    = RGBA8(238, 243, 249);
const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colCardGlass  = RGBA8(255, 255, 255, 232);
const colIceTint    = RGBA8(228, 238, 249, 234);
const colHull       = RGBA8(11, 25, 46);
const colHullGlass  = RGBA8(11, 25, 46, 232);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colSlate      = RGBA8(84, 102, 128);
const colBorder     = RGBA8(178, 198, 222);

// ----------------------------------------------------------------------------
// 4. CREATE FACING-PAGES A4 DOCUMENT (8 PAGES = 5 SPREADS: P1 Cover, P2-3, P4-5, P6-7, P8 Verso)
// ----------------------------------------------------------------------------
const PAGE_COUNT = 8;
const opts = NewDocumentOptions.createDefault();
opts.width = 210;
opts.height = 297;
opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB;
opts.format = RasterFormat.RGBA8;
opts.isFacing = true;
opts.isMultiPage = true;
opts.pageCount = PAGE_COUNT;
opts.createMaster = false;
opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const spreads = Array.from(doc.spreads);
console.log('SPREAD_COUNT=' + spreads.length);

// Coordinate Invariants (300 DPI A4)
const PW        = 2480.31;
const PH        = 3507.87;
const M_OUTER   = 160.0;
const M_GUTTER  = 190.0;
const COL_W     = 1030.0;
const COL_GAP   = 70.0;
const CONTENT_W = COL_W * 2 + COL_GAP; // 2130.0

const L_X      = M_OUTER;                   // 160.0
const L_COL1_X = M_OUTER;                   // 160.0
const L_COL2_X = M_OUTER + COL_W + COL_GAP; // 1260.0

const R_X      = PW + M_GUTTER;                   // 2670.31
const R_COL1_X = PW + M_GUTTER;                   // 2670.31
const R_COL2_X = PW + M_GUTTER + COL_W + COL_GAP; // 3770.31

const COL_TOP_Y = 176.0;
const COL_BOT_Y = 3290.0;

const trackedFrames = [];

// ----------------------------------------------------------------------------
// 5. DRAWING & TYPOGRAPHY PRIMITIVES
// ----------------------------------------------------------------------------
function toFillDesc(fillOrDesc) {
    if (!fillOrDesc) return null;
    if (fillOrDesc instanceof FillDescriptor) return fillOrDesc;
    return FillDescriptor.createSolid(fillOrDesc);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.20, radius = 24.0, offset = 12.0, angle = -0.85) {
    const sh = OuterShadowLayerEffect.create();
    sh.enabled = true;
    sh.colour = col;
    sh.opacity = opacity;
    sh.radius = radius;
    sh.offset = offset;
    sh.angle = angle;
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
    const w = bm.width * scale;
    const h = bm.height * scale;
    const x = boxX + (boxW - w) / 2;
    const y = boxY + (boxH - h) / 2;
    return addImage(sp, x, y, w, h, bm);
}

function addRect(sp, x, y, w, h, fillOrDesc, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    const fill = toFillDesc(fillOrDesc);
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), fill, stroke, strokeCol ? strokeW : null, null), sp);
    return sp.lastChild;
}

function addChamferRect(sp, x, y, w, h, fillOrDesc, cutTR = 12) {
    const s = Shape.create(ShapeType.Rectangle);
    s.useSingleRadius = false;
    s.setAbsoluteSizes(true, w, h);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.Straight;
    s.topRight.setRadius(cutTR, w, h);
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), toFillDesc(fillOrDesc), null, null, null), sp);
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
    p.spaceBefore = spaceBefore;
    p.spaceAfter = spaceAfter;
    p.relativeLeading = relLead;
    p.isSumBeforeAndAfterSpace = true;
    p.alignXType = align;
    return p;
}

function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}

// Specimen L H2 Blue Banner (auto-fits long titles cleanly onto one line)
function addH2Banner(sp, x, y, w, rawTitle, label, h = 76, baseFontSize = 35) {
    const title = rawTitle.toUpperCase();
    let fontSize = baseFontSize;
    const availW = w - 44;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) {
        fontSize = Math.max(20, Math.floor(baseFontSize * (availW / estW)));
    }
    const ruleH = 4.0;
    const grad = makeLinearGrad(x, y, w, h, colHull, colCobalt);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 22, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

// Specimen L H3 Blaze Orange Banner
function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 58, baseFontSize = 27) {
    const title = rawTitle.toUpperCase();
    let fontSize = baseFontSize;
    const availW = w - 36;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) {
        fontSize = Math.max(18, Math.floor(baseFontSize * (availW / estW)));
    }
    const ruleH = 3.5;
    const grad = makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colHull);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

// Specimen L Section Opener Banner (for major sub-essays like Welcome to the Sphere / The Corsairs of the Sphere)
function addSectionBanner(sp, x, y, w, rawTitle, subtitle, label) {
    const h = 112;
    const ruleH = 5.0;
    const grad = makeLinearGrad(x, y, w, h, colHull, colCobalt);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.22, 20.0, 10.0, -0.85);
    addRect(sp, x, y, 14, h, colOrange);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);

    const starH = 74;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    addImage(sp, x + 36, y + Math.round((h - ruleH - starH) / 2), starW, starH, bmStar);
    addRect(sp, x + 54 + starW, y + 22, 2.5, h - ruleH - 44, colCerulean);

    const tx = x + 76 + starW;
    const tw = w - (tx - x) - 28;
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 44, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 6, 1.05));
    sb.addText(rawTitle.toUpperCase());
    if (subtitle) {
        sb.addParagraphBreak();
        sb.setGlyphAtts(mkG(fontDisplaySemi, 22, colSkyBright, 0.06));
        sb.setParagraphAtts(mkP(0, 0, 1.1));
        sb.addText(subtitle.toUpperCase());
    }
    addFrame(sp, tx, y + (subtitle ? 22 : 34), tw, 84, sb, label);
    return h;
}

// Add inline styled runs to a StoryBuilder
function appendRuns(sb, runs, styles) {
    for (const r of runs) {
        const st = r.style || 'regular';
        if (st === 'bold') sb.setGlyphAtts(styles.bold);
        else if (st === 'italic') sb.setGlyphAtts(styles.italic);
        else if (st === 'bold_italic') sb.setGlyphAtts(styles.boldItalic || styles.bold);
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

const CALLOUT_STYLES = {
    regular:    mkG(fontBody, 29.5, colWhite),
    bold:       mkG(fontBodyBold, 29.5, colSkyBright),
    italic:     mkG(fontBodyItal, 30.5, colWhite),
    boldItalic: mkG(fontBodyBold, 29.5, colOrange),
    mono:       mkG(fontMonoBold, 27.0, colOrange),
};

const DECK_STYLES = {
    regular:    mkG(fontBodyItal, 34.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

// Full-width editorial italic deck spanning both columns (for lead-in intros like Elevator Pitch & Setting at a Glance)
function addFullWidthItalicDeck(sp, x, y, w, blk, label) {
    doc.currentSpread = sp;
    const padX = 42;
    const padTop = 26;
    const padBot = 28;
    const textW = w - padX * 2 - 10;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 24, colCobalt, 0.04));
        sb.setParagraphAtts(mkP(0, 12, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    const paras = blk.paragraphs || [];
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 16, 1.38));
        appendRuns(sb, pRuns, DECK_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });

    // Estimate lines across full width (~112 chars/line at 34.5 px Corbel Italic on 2036 px)
    let estLines = 0;
    for (const pRuns of paras) {
        estLines += estimateLines(pRuns.map(r => r.text).join(''), 112);
    }
    const textH = Math.ceil((blk.title ? 46 : 0) + estLines * 48.0 + Math.max(0, paras.length - 1) * 16 + 10);
    const boxH = textH + padTop + padBot;

    const bg = addRect(sp, x, y, w, boxH, RGBA8(255, 255, 255, 196));
    applyDropShadow(bg, colHull, 0.10, 16.0, 6.0, -0.85);
    addRect(sp, x, y, 10, boxH, colOrange);
    addRect(sp, x + 10, y, w - 10, 2.0, colBorder);
    addRect(sp, x + 10, y + boxH - 2.0, w - 10, 2.0, colBorder);

    addFrame(sp, x + 10 + padX, y + padTop, textW, textH, sb, label);
    return boxH;
}

// Apply Specimen L background + running header/footer to a full facing spread (2 pages)
function decorateFacingSpread(sp, versoPageNum, rectoPageNum, rectoTitle) {
    doc.currentSpread = sp;

    // Background per page (cover-scaled bg_sphere.jpg + soft glacier veil)
    // Add to Left Page and Right Page cleanly (cover-scale across full spread width or per-page)
    addCoverImage(sp, 0, 0, PW, PH, bmBgSphere);
    addCoverImage(sp, PW, 0, PW, PH, bmBgSphere);
    addRect(sp, 0, 0, PW * 2, PH, colSphereVeil);

    // Top & Bottom Cobalt + Blaze trim bars across full spread
    addRect(sp, 0, 0, PW * 2, 10, colCobalt);
    addRect(sp, 0, 10, PW * 2, 5, colOrange);
    addRect(sp, 0, PH - 15, PW * 2, 5, colOrange);
    addRect(sp, 0, PH - 10, PW * 2, 10, colCobalt);

    // --- VERSO (LEFT PAGE) RUNNING HEADER ---
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X, 82, 1000, 36, sb, `P${versoPageNum}_Head`);
        addRect(sp, L_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, L_X, 129, 180, 4.0, colOrange);
    }

    // --- RECTO (RIGHT PAGE) RUNNING HEADER ---
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sb.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sb.addText(rectoTitle.toUpperCase());
        addFrame(sp, R_X + CONTENT_W - 1200, 82, 1200, 36, sb, `P${rectoPageNum}_Head`);
        addRect(sp, R_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, R_X + CONTENT_W - 180, 129, 180, 4.0, colOrange);
    }

    // --- VERSO (LEFT PAGE) RUNNING FOOTER ---
    {
        addRect(sp, L_X, 3330, CONTENT_W, 2.0, colBorder);
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(versoPageNum).padStart(2, '0'));
        addFrame(sp, L_X, 3346, 140, 44, sbNum, `P${versoPageNum}_Folio`);

        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${versoPageNum}_Foot`);
        addImage(sp, L_X + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    }

    // --- RECTO (RIGHT PAGE) RUNNING FOOTER ---
    {
        addRect(sp, R_X, 3330, CONTENT_W, 2.0, colBorder);
        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        addImage(sp, R_X, 3342, fStarW, fStarH, bmStar);

        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.addText(rectoTitle.toUpperCase());
        addFrame(sp, R_X + fStarW + 16, 3350, 1050, 36, sbT, `P${rectoPageNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(rectoPageNum).padStart(2, '0'));
        addFrame(sp, R_X + CONTENT_W - 140, 3346, 140, 44, sbNum, `P${rectoPageNum}_Folio`);
    }
}

// Apply Specimen L background + running header/footer to a single-page Verso spread (final even page)
function decorateSingleVersoSpread(sp, versoPageNum, pageTitle) {
    doc.currentSpread = sp;
    addCoverImage(sp, 0, 0, PW, PH, bmBgSphere);
    addRect(sp, 0, 0, PW, PH, colSphereVeil);

    addRect(sp, 0, 0, PW, 10, colCobalt);
    addRect(sp, 0, 10, PW, 5, colOrange);
    addRect(sp, 0, PH - 15, PW, 5, colOrange);
    addRect(sp, 0, PH - 10, PW, 10, colCobalt);

    // Running Header
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X, 82, 1000, 36, sb, `P${versoPageNum}_Head`);

        const sbR = StoryBuilder.create(); sbR.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbR.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sbR.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbR.addText(pageTitle.toUpperCase());
        addFrame(sp, L_X + CONTENT_W - 1050, 82, 1050, 36, sbR, `P${versoPageNum}_HeadR`);

        addRect(sp, L_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, L_X, 129, 180, 4.0, colOrange);
    }

    // Running Footer
    {
        addRect(sp, L_X, 3330, CONTENT_W, 2.0, colBorder);
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(versoPageNum).padStart(2, '0'));
        addFrame(sp, L_X, 3346, 140, 44, sbNum, `P${versoPageNum}_Folio`);

        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${versoPageNum}_Foot`);
        addImage(sp, L_X + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    }
}

// ============================================================================
// SPREAD 0 (PAGE 1): COVER PAGE — SPECIMEN L EDITION
// ============================================================================
{
    const sp = spreads[0];
    doc.currentSpread = sp;

    addCoverImage(sp, 0, 0, PW, PH, bmCover);

    // Subtle top & bottom dark gradient/trim accents
    addRect(sp, 0, 0, PW, 14, colCobalt);
    addRect(sp, 0, 14, PW, 6, colOrange);
    addRect(sp, 0, PH - 20, PW, 6, colOrange);
    addRect(sp, 0, PH - 14, PW, 14, colCobalt);

    // Top Title Hull Plate (raised cleanly into upper sky so both moons have full clearance)
    const topX = 140, topY = 105, topW = 2200, topH = 278;
    const topPlate = addRect(sp, topX, topY, topW, topH, colHullGlass);
    applyDropShadow(topPlate, RGBA8(0, 0, 0), 0.55, 36.0, 16.0, -0.85);
    addRect(sp, topX, topY, 18, topH, colOrange);
    addRect(sp, topX, topY, topW, 4, colCobalt);
    addRect(sp, topX, topY + topH - 6, topW, 6, colOrange);

    const cStarH = 192;
    const cStarW = Math.round(cStarH * (bmStar.width / bmStar.height));
    const cStarNode = addImage(sp, topX + 54, topY + Math.round((topH - cStarH) / 2), cStarW, cStarH, bmStar);
    applyDropShadow(cStarNode, RGBA8(0, 0, 0), 0.50, 16.0, 6.0, -0.85);

    addRect(sp, topX + 82 + cStarW, topY + 46, 3.0, topH - 92, colCerulean);

    const sbTitle = StoryBuilder.create(); sbTitle.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbTitle.setGlyphAtts(mkG(fontHeroBold, 136, colWhite, 0.05));
    sbTitle.setParagraphAtts(mkP(0, 10, 1.0));
    sbTitle.addText('CORSAIR');
    sbTitle.addParagraphBreak();
    sbTitle.setGlyphAtts(mkG(fontDisplaySemi, 27, colSkyBright, 0.07));
    sbTitle.setParagraphAtts(mkP(0, 0, 1.15));
    sbTitle.addText('A TABLETOP ROLEPLAYING GAME OF FRONTIER ADVENTURE & VOID SURVIVAL');
    addFrame(sp, topX + 118 + cStarW, topY + 40, topW - (148 + cStarW), 215, sbTitle, 'Cover_Title');

    // Bottom Core Rulebook Plate (compact on lower-left, completely clear of the Naga's knee and clawed foot)
    const botX = 120, botY = 3195, botW = 810, botH = 175;
    const botPlate = addRect(sp, botX, botY, botW, botH, colHullGlass);
    applyDropShadow(botPlate, RGBA8(0, 0, 0), 0.55, 32.0, 14.0, -0.85);
    addRect(sp, botX, botY, 14, botH, colOrange);
    addRect(sp, botX, botY + botH - 5, botW, 5, colCobalt);

    const sbBotL = StoryBuilder.create(); sbBotL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbBotL.setGlyphAtts(mkG(fontHeroBold, 36, colOrange, 0.04));
    sbBotL.setParagraphAtts(mkP(0, 6, 1.05));
    sbBotL.addText('CORE RULEBOOK');
    sbBotL.addParagraphBreak();
    sbBotL.setGlyphAtts(mkG(fontDisplaySemi, 22, colWhite, 0.04));
    sbBotL.setParagraphAtts(mkP(0, 4, 1.15));
    sbBotL.addText('AUTHOR & LEAD DESIGNER: PÉTER CSISZÁR');
    sbBotL.addParagraphBreak();
    sbBotL.setGlyphAtts(mkG(fontDisplaySemi, 20, colSkyBright, 0.06));
    sbBotL.setParagraphAtts(mkP(0, 0, 1.15));
    sbBotL.addText('VERSION ' + BUNDLE.version);
    addFrame(sp, botX + 40, botY + 26, botW - 60, 138, sbBotL, 'Cover_BotLeft');
}

// ============================================================================
// SPREAD 1 (PAGES 2–3): PREAMBLE & CREDITS (SINGLE-COL) + TABLE OF CONTENTS
// ============================================================================
{
    const sp = spreads[1];
    decorateFacingSpread(sp, 2, 3, 'Table of Contents');

    // --- PAGE 2 (VERSO): PREAMBLE & CREDITS (Centered 1750 px Single-Column) ---
    const sec01 = BUNDLE.sections[0];
    const P2_W = 1750.0;
    const P2_X = L_X + (CONTENT_W - P2_W) / 2; // 350.0
    let y = 186.0;

    // Heading 1 of Preamble
    const h1Block = sec01.blocks.find(b => b.type === 'heading' && b.level === 1);
    y += addH2Banner(sp, P2_X, y, P2_W, h1Block ? h1Block.text : 'Preamble: A Note From the Author', 'P2_PreambleH', 82, 36);
    y += 38;

    // Gather paragraphs before Legal & Licensing
    const sbPre = StoryBuilder.create(); sbPre.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    let inLegal = false;
    let legalHeading = 'Legal & Licensing';
    let legalList = null;
    let firstPrePara = true;

    for (const blk of sec01.blocks) {
        if (blk.type === 'heading' && blk.level === 1) continue;
        if (blk.type === 'heading' && blk.level === 2) {
            inLegal = true;
            legalHeading = blk.text;
            continue;
        }
        if (!inLegal && blk.type === 'paragraph') {
            if (!firstPrePara) sbPre.addParagraphBreak();
            firstPrePara = false;
            sbPre.setParagraphAtts(mkP(0, 22, 1.40));
            appendRuns(sbPre, blk.runs, BODY_STYLES);
        } else if (inLegal && blk.type === 'list') {
            legalList = blk;
        }
    }

    const preFrameH = 1810;
    addFrame(sp, P2_X, y, P2_W, preFrameH, sbPre, 'P2_PreambleBody');
    y += preFrameH + 56;

    // Subtle divider + Legal & Licensing H3 Blaze Banner
    addRect(sp, P2_X, y - 28, P2_W, 2.0, colBorder);
    addRect(sp, P2_X, y - 29, 160, 4.0, colOrange);
    y += addH3BlazeBanner(sp, P2_X, y, P2_W, legalHeading, 'P2_LegalH', 58, 27);
    y += 28;

    if (legalList) {
        const sbLeg = StoryBuilder.create(); sbLeg.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        legalList.items.forEach((item, idx) => {
            if (idx > 0) sbLeg.addParagraphBreak();
            sbLeg.setParagraphAtts(mkP(0, idx === legalList.items.length - 1 ? 0 : 14, 1.36));
            sbLeg.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sbLeg.addText('◈  ');
            appendRuns(sbLeg, item.runs, BODY_STYLES);
        });
        addFrame(sp, P2_X, y, P2_W, 440, sbLeg, 'P2_LegalBody');
    }

    // --- PAGE 3 (RECTO): TABLE OF CONTENTS ---
    let ty = 186.0;
    ty += addH2Banner(sp, R_X, ty, CONTENT_W, 'TABLE OF CONTENTS', 'P3_TOCH', 82, 38);
    ty += 42;

    function addTocCard(x, yStart, w, group, cardIdx) {
        const headH = 74;
        const rowH = 82;
        const totalH = headH + group.items.length * rowH;

        const base = addRect(sp, x, yStart, w, totalH, colWhite);
        applyDropShadow(base, colHull, 0.16, 20.0, 10.0, -0.85);

        // Gradient Header
        const grad = makeLinearGrad(x, yStart, w, headH, colHull, colCobalt);
        addRect(sp, x, yStart, w, headH, grad);

        const title = group.part_title.toUpperCase();
        let fs = 24;
        if (title.length > 34) fs = 19.5;
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontHeroBold, fs, colWhite, 0.015));
        sbH.setParagraphAtts(mkP(0, 0, 1.05));
        sbH.addText(title);
        addFrame(sp, x + 20, goldmanCenterY(yStart, headH - 4, fs), w - 40, Math.ceil(fs * 1.45), sbH, `TOC_H_${cardIdx}`);

        // Rows
        group.items.forEach((it, rIdx) => {
            const ry = yStart + headH + rIdx * rowH;
            const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
            addRect(sp, x, ry, w, rowH, bg, colBorder, 1.0);

            const isInterlude = it.label.startsWith('Interlude');
            const sbL = StoryBuilder.create(); sbL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbL.setGlyphAtts(isInterlude ? mkG(fontBodyItal, 28.5, colSlate) : mkG(fontBodySemi, 28, colBodyInk));
            sbL.setParagraphAtts(mkP(0, 0, 1.15));
            sbL.addText(it.label);
            addFrame(sp, x + 22, ry + 24, w - 130, 40, sbL, `TOC_R_${cardIdx}_${rIdx}`);

            const sbP = StoryBuilder.create(); sbP.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbP.setGlyphAtts(mkG(fontMonoBold, 27.5, colOrangeDeep));
            sbP.setParagraphAtts(mkP(0, 0, 1.15, ParagraphAlignXType.Right));
            sbP.addText(String(it.page));
            addFrame(sp, x + w - 110, ry + 25, 88, 38, sbP, null);
        });

        addRect(sp, x, yStart + headH - 2, w, 4.0, colOrange);
        addRect(sp, x, yStart, w, totalH, null, colCobalt, 2.0);
        return totalH;
    }

    const groups = BUNDLE.toc_groups;
    let ly = ty;
    for (let i = 0; i < 3 && i < groups.length; i++) {
        ly += addTocCard(R_COL1_X, ly, COL_W, groups[i], i) + 48;
    }

    let ry = ty;
    for (let i = 3; i < groups.length; i++) {
        ry += addTocCard(R_COL2_X, ry, COL_W, groups[i], i) + 48;
    }

    // Center geometric orbital diagram cleanly in the lower half of Page 3
    const tocBottom = Math.max(ly, ry);
    const remBot = COL_BOT_Y - tocBottom;
    if (remBot >= 600) {
        const dSize = Math.min(1120, remBot - 60);
        const dx = R_X + (CONTENT_W - dSize) / 2;
        const dy = tocBottom + (remBot - dSize) / 2;
        addImage(sp, dx, dy, dSize, dSize, bmDiagOrbits);
    }
}

// ============================================================================
// SPREADS 2, 3, 4 (PAGES 4–8): CONTINUOUS 2-COLUMN FLOW FOR SECTIONS 02, 03, 04
// ============================================================================

decorateFacingSpread(spreads[2], 4, 5, 'Welcome to Corsair');
decorateFacingSpread(spreads[3], 6, 7, 'Welcome to the Sphere');
decorateSingleVersoSpread(spreads[4], 8, 'The Corsairs of the Sphere');

// Define the 10 ordered columns across Pages 4–8 (ending cleanly on Page 8 Verso so Ch.1 opens on Page 9 Recto)
const COLUMNS = [
    // Spread 2 — Page 4 (Starts below H1 Hull Opener Banner at y = 418)
    { sp: spreads[2], page: 4, col: 1, x: L_COL1_X, topY: 418, botY: COL_BOT_Y },
    { sp: spreads[2], page: 4, col: 2, x: L_COL2_X, topY: 418, botY: COL_BOT_Y },
    // Spread 2 — Page 5
    { sp: spreads[2], page: 5, col: 1, x: R_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[2], page: 5, col: 2, x: R_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 3 — Page 6
    { sp: spreads[3], page: 6, col: 1, x: L_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[3], page: 6, col: 2, x: L_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 3 — Page 7
    { sp: spreads[3], page: 7, col: 1, x: R_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[3], page: 7, col: 2, x: R_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 4 — Page 8 (Verso)
    { sp: spreads[4], page: 8, col: 1, x: L_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[4], page: 8, col: 2, x: L_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
];

// --- PAGE 4 HERO H1 CHAPTER OPENER BANNER (SPECIMEN L) ---
{
    const sp = spreads[2];
    doc.currentSpread = sp;
    const banY = 156, banH = 228;
    const bNode = addImage(sp, L_X, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(sp, L_X + 74, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapter00.width / bmChapter00.height));
    const numX = L_X + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter00);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 64, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('WELCOME TO CORSAIR');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('FRONT MATTER & SETTING PRIMER');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - L_X) - 100, 130, sb, 'P4_H1_Title');

    // Full-width italic deck for "The Elevator Pitch" immediately below H1 banner
    const pitchBlk = BUNDLE.sections[1].blocks.find(b => b.type === 'callout' && b.title === 'The Elevator Pitch');
    if (pitchBlk) {
        const deckY = banY + banH + 26;
        const deckH = addFullWidthItalicDeck(sp, L_X, deckY, CONTENT_W, pitchBlk, 'P4_ElevatorPitch');
        const colsStartY = deckY + deckH + 30;
        COLUMNS[0].topY = colsStartY;
        COLUMNS[1].topY = colsStartY;
    }
}

// --- PAGE 6 FULL-WIDTH SECTION OPENER + ITALIC DECK FOR "WELCOME TO THE SPHERE" ---
{
    const sp = spreads[3];
    doc.currentSpread = sp;
    let p6y = COL_TOP_Y;
    p6y += addH2Banner(sp, L_X, p6y, CONTENT_W, 'WELCOME TO THE SPHERE', 'P6_SphereH1', 84, 38) + 24;
    const glanceBlk = BUNDLE.sections[2].blocks.find(b => b.type === 'callout' && b.title === 'The Setting at a Glance');
    if (glanceBlk) {
        p6y += addFullWidthItalicDeck(sp, L_X, p6y, CONTENT_W, glanceBlk, 'P6_SettingGlance') + 30;
    }
    COLUMNS[4].topY = p6y;
    COLUMNS[5].topY = p6y;
}

// Column Flow State Machine with Exact Line-Height Estimation & Auto-Advance
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;

function curCol() {
    return COLUMNS[colIdx];
}

function nextCol() {
    if (colIdx < COLUMNS.length - 1) {
        colIdx++;
        curY = COLUMNS[colIdx].topY;
        doc.currentSpread = COLUMNS[colIdx].sp;
    } else {
        console.log('WARN: Reached end of allocated columns!');
    }
}

function ensureSpace(neededH) {
    if (curY + neededH > curCol().botY && curY > curCol().topY + 10) {
        nextCol();
    }
}

// Estimate paragraph / list height conservatively for 33.5 px Bahnschrift on 1030 px column (~57 chars/line, ~46.5 px/line)
function estimateLines(text, charsPerLine = 56) {
    if (!text) return 1;
    // Word-wrap aware estimate
    const words = text.split(/\s+/);
    let lines = 1, lineLen = 0;
    for (const w of words) {
        if (lineLen > 0 && lineLen + 1 + w.length > charsPerLine) {
            lines++;
            lineLen = w.length;
        } else {
            lineLen += (lineLen > 0 ? 1 : 0) + w.length;
        }
    }
    return lines;
}

// Measure & place a StoryBuilder frame cleanly, checking Affinity's live overflow state!
function placeMeasuredFrame(sb, estH, label, maxAvailH) {
    const c = curCol();
    doc.currentSpread = c.sp;
    let h = Math.min(maxAvailH, Math.max(54, estH));
    let node = addFrame(c.sp, c.x, curY, COL_W, h, sb, label);
    let ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();

    // If overflowing, grow height in steps until safe (or until hitting column bottom)
    let tries = 0;
    while (ov !== 'None' && ov !== 'Safe' && tries < 18) {
        // Remove previous tracked entry and delete node via Selection + Delete command
        trackedFrames.pop();
        doc.executeCommand(DocumentCommand.createDelete(Selection.create(doc, [node])));
        h += 48;
        if (curY + h > c.botY && curY > c.topY + 10) {
            // Move whole block to next column
            nextCol();
            const nc = curCol();
            doc.currentSpread = nc.sp;
            h = Math.min(nc.botY - curY, h);
            node = addFrame(nc.sp, nc.x, curY, COL_W, h, sb, label);
            ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();
            tries++;
            continue;
        }
        node = addFrame(c.sp, c.x, curY, COL_W, h, sb, label);
        ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();
        tries++;
    }
    curY += h;
    return node;
}

function renderParagraphBlock(blk) {
    const lines = estimateLines(blk.text, 55);
    const estH = Math.ceil(lines * 46.5 + 12);
    ensureSpace(estH + 10);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, BODY_STYLES);
    placeMeasuredFrame(sb, estH, `Para_${++frameSeq}`, curCol().botY - curY);
    curY += 16;
}

function renderListBlock(blk) {
    blk.items.forEach((item, idx) => {
        const prefix = blk.ordered ? `0${idx + 1}. ` : '◈  ';
        const lines = estimateLines(prefix + item.text, 53);
        const estH = Math.ceil(lines * 45.5 + 8);
        ensureSpace(estH + 8);
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);
        placeMeasuredFrame(sb, estH, `List_${++frameSeq}`, curCol().botY - curY);
        curY += (idx === blk.items.length - 1 ? 18 : 10);
    });
}

function calcCalloutMetrics(blk) {
    const safeW = COL_W - 148;
    let totalLines = 0;
    const paras = blk.paragraphs || [];
    for (const pRuns of paras) {
        const txt = pRuns.map(r => r.text).join('');
        totalLines += estimateLines(txt, 50);
    }
    const textH = (blk.title ? 46 : 0) + totalLines * 41.5 + Math.max(0, paras.length - 1) * 14;
    // panel_hull_breach_callout.png top/bottom bezels scale with boxH (~13.5% top, ~12.5% bottom -> ~74% usable interior)
    const boxH = Math.max(330, Math.ceil(textH / 0.72));
    const padTop = Math.round(boxH * 0.145);
    const padBot = Math.round(boxH * 0.125);
    return { safeW, boxH, padTop, padBot };
}

function renderCalloutBlock(blk) {
    // Specimen L Hull Bulkhead Callout (`panel_hull_breach_callout.png`) with proportional bezel-safe insets
    const { safeW, boxH, padTop, padBot } = calcCalloutMetrics(blk);
    const paras = blk.paragraphs || [];

    ensureSpace(boxH + 24);
    const c = curCol();
    doc.currentSpread = c.sp;

    const callNode = addImage(c.sp, c.x, curY, COL_W, boxH, bmCallout);
    applyDropShadow(callNode, colHull, 0.24, 24.0, 12.0, -0.85);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 26, colOrange, 0.03));
        sb.setParagraphAtts(mkP(0, 12, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 12, 1.33));
        appendRuns(sb, pRuns, CALLOUT_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });

    addFrame(c.sp, c.x + 74, curY + padTop, safeW, boxH - padTop - padBot, sb, `Callout_${++frameSeq}`);
    curY += boxH + 26;
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 220;
    if (blk.type === 'callout') return calcCalloutMetrics(blk).boxH + 24;
    if (blk.type === 'paragraph') {
        const lines = estimateLines(blk.text, 55);
        let h = Math.ceil(lines * 46.5 + 24);
        // If this is a short 1-2 line lead-in (or ends with ':') before a list or another paragraph,
        // keep the heading + lead-in together with the next block's start so a section never starts with 1-2 lines at column bottom!
        const nextBlk = blocks[startIdx + 1];
        if (lines <= 2 && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const take = Math.min(2, nextBlk.items.length);
                for (let k = 0; k < take; k++) {
                    h += Math.ceil(estimateLines('◈  ' + nextBlk.items[k].text, 53) * 45.5 + 16);
                }
            } else if (nextBlk.type === 'paragraph') {
                h += Math.ceil(Math.min(3, estimateLines(nextBlk.text, 55)) * 46.5 + 16);
            }
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        const take = Math.min(2, blk.items.length);
        let h = 0;
        for (let k = 0; k < take; k++) {
            h += Math.ceil(estimateLines('◈  ' + blk.items[k].text, 53) * 45.5 + 16);
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'heading') return 320;
    return 220;
}

function renderSectionBlocks(sec, opts = {}) {
    const blocks = sec.blocks;
    for (let i = 0; i < blocks.length; i++) {
        const blk = blocks[i];
        const nextBlk = blocks[i + 1] || null;
        if (blk.type === 'thematic_break') {
            if (opts.skipLeadDeck && i <= 3) continue;
            if (curY > curCol().topY + 40 && curY < curCol().botY - 120) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 24;
            }
            continue;
        }
        if (blk.type === 'heading') {
            if (blk.level === 1 && opts.skipH1) {
                continue;
            }
            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level === 1) {
                if (curY > curCol().topY + 20) curY += 18;
                ensureSpace(84 + 22 + Math.min(nextMinH, 980));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `SecH1_${++frameSeq}`, 84, 36) + 22;
                continue;
            }
            if (blk.level === 2) {
                if (curY > curCol().topY + 20) curY += 14;
                ensureSpace(74 + 20 + Math.min(nextMinH, 480));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 74, 34) + 20;
                continue;
            }
            if (blk.level >= 3) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(56 + 16 + Math.min(nextMinH, 420));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 56, 26) + 16;
                continue;
            }
        }
        if (blk.type === 'callout') {
            if (opts.skipLeadDeck && blk.title === opts.skipLeadDeck) {
                continue;
            }
            renderCalloutBlock(blk);
            continue;
        }
        if (blk.type === 'paragraph') {
            // Keep short colon-terminated lead-in paragraphs together with the start of their list
            if (nextBlk && nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const pLines = estimateLines(blk.text, 55);
                if (pLines <= 2 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.5 + 28);
                    const firstLiH = Math.ceil(estimateLines('◈  ' + nextBlk.items[0].text, 53) * 45.5 + 20);
                    ensureSpace(pH + firstLiH);
                }
            }
            renderParagraphBlock(blk);
            continue;
        }
        if (blk.type === 'list') {
            renderListBlock(blk);
            continue;
        }
    }
}

// Flow Sections 02, 03, 04 across Pages 4–8!
renderSectionBlocks(BUNDLE.sections[1], { skipH1: true, skipLeadDeck: 'The Elevator Pitch' });  // 02_welcome_to_corsair.md
console.log('AFTER_SEC02: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

// Advance cleanly to Page 6 Col 1 (colIdx = 4) for Welcome to the Sphere (whose H1 + Setting at a Glance span Page 6 top)
if (colIdx < 4) {
    colIdx = 4;
    curY = COLUMNS[4].topY;
    doc.currentSpread = COLUMNS[4].sp;
}
renderSectionBlocks(BUNDLE.sections[2], { skipH1: true, skipLeadDeck: 'The Setting at a Glance' }); // 03_welcome_to_the_sphere.md
console.log('AFTER_SEC03: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

renderSectionBlocks(BUNDLE.sections[3], {}); // 04_the_corsairs_of_the_sphere.md
console.log('AFTER_SEC04: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

// Clean closing Corsair Star ornament below the final paragraph on Page 8 Col 2 (if room permits)
{
    const c = curCol();
    const remH = c.botY - curY;
    if (remH >= 320) {
        doc.currentSpread = c.sp;
        const oy = curY + Math.round((remH - 220) / 2);
        addRect(c.sp, c.x + 120, oy + 108, 280, 2.5, colBorder);
        addRect(c.sp, c.x + COL_W - 400, oy + 108, 280, 2.5, colBorder);
        const starH = 190;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const stNode = addImage(c.sp, c.x + Math.round((COL_W - starW) / 2), oy + 14, starW, starH, bmStar);
        applyDropShadow(stNode, colHull, 0.22, 16.0, 6.0, -0.85);
    }
}

// ----------------------------------------------------------------------------
// 6. OVERFLOW AUDIT & SAVE
// ----------------------------------------------------------------------------
let overflowCount = 0;
for (const tf of trackedFrames) {
    try {
        const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
        const st = ov.state.toString();
        if (st !== 'None' && st !== 'Safe') {
            console.log('OVERFLOW_DETECTED:', tf.label, st);
            overflowCount++;
        }
    } catch (e) {
        // Ignore deleted/re-created frames if any
    }
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

const savePath = Application.userDesktopPath + '/00_Front_Matter.afpub';
doc.saveAs(savePath);
console.log('SESSION_UUID=' + doc.sessionUuid);
console.log('SAVED=' + savePath);
