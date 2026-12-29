// ============================================================================
// CORSAIR CORE RULEBOOK — CHAPTER 01: CORE MECHANICS (SPECIMEN L)
// Auto-generated from compiled AST (`01_core_mechanics.json`) — 100% Verbatim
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

const AST = {"id": "01_core_mechanics", "type": "chapter", "part": "Part I: Core Rules & Engine", "chapter_number": 1, "title": "Core Mechanics", "afpub": "affinity/chapters/01_Core_Mechanics.afpub", "layout": "two_column", "total_words": 6820, "estimated_2col_pages": 12.4, "sections": [{"source_file": "01_core_mechanics/01_tests_and_dice.md", "word_count": 3559, "blocks": [{"type": "heading", "level": 1, "text": "Chapter 1: Core Mechanics", "runs": [{"style": "regular", "text": "Chapter 1: Core Mechanics"}]}, {"type": "paragraph", "text": "In Corsair, the story unfolds through a conversation between the players and the Game Master (GM). The players narrate the actions of their characters, describing what they want to do, where they want to go, and what they say. The GM, in turn, narrates the world around the characters. The GM describes the environment, controls the non-player characters, and explains how the world reacts to the players' actions.", "runs": [{"style": "regular", "text": "In Corsair, the story unfolds through a conversation between the players and the Game Master (GM). The players narrate the actions of their characters, describing what they want to do, where they want to go, and what they say. The GM, in turn, narrates the world around the characters. The GM describes the environment, controls the non-player characters, and explains how the world reacts to the players' actions."}]}, {"type": "paragraph", "text": "Most of the time, this back-and-forth is all that's needed. If a player says, \"I walk across the room and open the door,\" and there's no reason they couldn't, the GM simply says, \"Okay, you open the door and see...\"", "runs": [{"style": "regular", "text": "Most of the time, this back-and-forth is all that's needed. If a player says, \"I walk across the room and open the door,\" and there's no reason they couldn't, the GM simply says, \"Okay, you open the door and see...\""}]}, {"type": "paragraph", "text": "However, sometimes a character attempts an action where the outcome is uncertain. Can the character leap across a chasm? Can they persuade a fugitive with a gun to stand down? Can they land a hit with their sidearm if they don't? In these moments, when the drama and tension of the story hang in the balance, we turn to the dice to see what happens. This is the heart of the game's mechanics, and it's where the rules of Corsair come into play.", "runs": [{"style": "regular", "text": "However, sometimes a character attempts an action where the outcome is uncertain. Can the character leap across a chasm? Can they persuade a fugitive with a gun to stand down? Can they land a hit with their sidearm if they don't? In these moments, when the drama and tension of the story hang in the balance, we turn to the dice to see what happens. This is the heart of the game's mechanics, and it's where the rules of Corsair come into play."}]}, {"type": "heading", "level": 2, "text": "Attributes", "runs": [{"style": "regular", "text": "Attributes"}]}, {"type": "paragraph", "text": "In Corsair, any significant feature of a person, creature, or object can be represented by an Attribute. Attributes are a way to assign a numerical value to a characteristic, making it a concrete element of the game world. Anything and everything can have Attributes.", "runs": [{"style": "regular", "text": "In Corsair, any significant feature of a person, creature, or object can be represented by an "}, {"style": "bold", "text": "Attribute"}, {"style": "regular", "text": ". Attributes are a way to assign a numerical value to a characteristic, making it a concrete element of the game world. Anything and everything can have Attributes."}]}, {"type": "paragraph", "text": "There are six core Attributes define the fundamental physical and mental faculties of any living character, Player Characters included:", "runs": [{"style": "regular", "text": "There are six core Attributes define the fundamental physical and mental faculties of any living character, Player Characters included:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Strength: Raw physical power, muscular force, and bodily mass.", "runs": [{"style": "bold", "text": "Strength:"}, {"style": "regular", "text": " Raw physical power, muscular force, and bodily mass."}]}, {"indent": 0, "text": "Agility: Whole-body speed, balance, and athletic coordination.", "runs": [{"style": "bold", "text": "Agility:"}, {"style": "regular", "text": " Whole-body speed, balance, and athletic coordination."}]}, {"indent": 0, "text": "Finesse: Manual dexterity, surgical precision, and fine motor control.", "runs": [{"style": "bold", "text": "Finesse:"}, {"style": "regular", "text": " Manual dexterity, surgical precision, and fine motor control."}]}, {"indent": 0, "text": "Knowledge: Formal education, technical literacy, and deductive reasoning.", "runs": [{"style": "bold", "text": "Knowledge:"}, {"style": "regular", "text": " Formal education, technical literacy, and deductive reasoning."}]}, {"indent": 0, "text": "Presence: Force of personality, charisma, and commanding social authority.", "runs": [{"style": "bold", "text": "Presence:"}, {"style": "regular", "text": " Force of personality, charisma, and commanding social authority."}]}, {"indent": 0, "text": "Instinct: Intuition, acute situational alertness, and gut-level reflexes.", "runs": [{"style": "bold", "text": "Instinct:"}, {"style": "regular", "text": " Intuition, acute situational alertness, and gut-level reflexes."}]}]}, {"type": "paragraph", "text": "Beyond living characters, the concept of Attributes extends to all corners of the game. Firearms have Rate of Fire and Accuracy among its many Attributes. A starship is defined by a whole range of Attributes, such as its Acceleration, Maneuverability, and Systems. These ratings are the primary factor in determining the outcome of an action. A higher Attribute value signifies greater capability, directly impacting the dice rolls you'll make during the game.", "runs": [{"style": "regular", "text": "Beyond living characters, the concept of Attributes extends to all corners of the game. Firearms have "}, {"style": "bold", "text": "Rate of Fire"}, {"style": "regular", "text": " and "}, {"style": "bold", "text": "Accuracy"}, {"style": "regular", "text": " among its many Attributes. A starship is defined by a whole range of Attributes, such as its "}, {"style": "bold", "text": "Acceleration"}, {"style": "regular", "text": ", "}, {"style": "bold", "text": "Maneuverability"}, {"style": "regular", "text": ", and "}, {"style": "bold", "text": "Systems"}, {"style": "regular", "text": ". These ratings are the primary factor in determining the outcome of an action. A higher Attribute value signifies greater capability, directly impacting the dice rolls you'll make during the game."}]}, {"type": "heading", "level": 2, "text": "Attribute Pairs", "runs": [{"style": "regular", "text": "Attribute Pairs"}]}, {"type": "paragraph", "text": "When a situation calls for a die roll, the GM will determine the two most relevant Attributes to form an Attribute Pair. This pair becomes the foundation of the test. The choice of Attributes is always dependent on the context of the action being performed. It's important to note that the same Attribute can be selected twice if the action calls for a focused application of that single quality. For example, lifting a heavy crate might call for a Strength + Strength test, representing a pure application of raw power. Additionally, when a test specifies only a single Attribute, it should be understood as a test where both Attributes in the Attribute Pair are that specified Attribute.", "runs": [{"style": "regular", "text": "When a situation calls for a die roll, the GM will determine the two most relevant Attributes to form an "}, {"style": "bold", "text": "Attribute Pair"}, {"style": "regular", "text": ". This pair becomes the foundation of the test. The choice of Attributes is always dependent on the context of the action being performed. It's important to note that the same Attribute can be selected twice if the action calls for a focused application of that single quality. For example, lifting a heavy crate might call for a "}, {"style": "bold", "text": "Strength + Strength"}, {"style": "regular", "text": " test, representing a pure application of raw power. Additionally, when a test specifies only a single Attribute, it should be understood as a test where both Attributes in the Attribute Pair are that specified Attribute."}]}, {"type": "paragraph", "text": "Here are a few examples of how these might be combined into Attribute Pairs:", "runs": [{"style": "regular", "text": "Here are a few examples of how these might be combined into Attribute Pairs:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Strength + Presence: To intimidate a guard with a show of force.", "runs": [{"style": "bold", "text": "Strength + Presence:"}, {"style": "regular", "text": " To intimidate a guard with a show of force."}]}, {"indent": 0, "text": "Knowledge + Instinct: To investigate a crime scene, look for clues and deduce what happened.", "runs": [{"style": "bold", "text": "Knowledge + Instinct:"}, {"style": "regular", "text": " To investigate a crime scene, look for clues and deduce what happened."}]}, {"indent": 0, "text": "Accuracy (of your gun) + Finesse: To fire a ranged weapon.", "runs": [{"style": "bold", "text": "Accuracy (of your gun) + Finesse:"}, {"style": "regular", "text": " To fire a ranged weapon."}]}, {"indent": 0, "text": "Maneuverability (of your spaceship) + Instinct: To carefully pilot your ship through a dense asteroid field.", "runs": [{"style": "bold", "text": "Maneuverability (of your spaceship) + Instinct:"}, {"style": "regular", "text": " To carefully pilot your ship through a dense asteroid field."}]}]}, {"type": "heading", "level": 2, "text": "Tests", "runs": [{"style": "regular", "text": "Tests"}]}, {"type": "paragraph", "text": "When the outcome of an action is uncertain, the GM will call for a test. There are three types of tests in Corsair: Simple, Success, and Complex.", "runs": [{"style": "regular", "text": "When the outcome of an action is uncertain, the GM will call for a test. There are three types of tests in Corsair: Simple, Success, and Complex."}]}, {"type": "heading", "level": 3, "text": "Simple Tests", "runs": [{"style": "regular", "text": "Simple Tests"}]}, {"type": "paragraph", "text": "A Simple Test is used when the outcome of an action is binary: you either succeed or you fail. There is no middle ground. To make a Simple Test, you form a dice pool by taking a number of ten-sided dice (d10s) equal to the higher of the two Attributes in the pair. In order to succeed, you need at least one of the dice to roll an 8 or higher (also called a Hit). If it does, you succeed, if it doesn't you fail.", "runs": [{"style": "regular", "text": "A Simple Test is used when the outcome of an action is binary: you either succeed or you fail. There is no middle ground. To make a Simple Test, you form a dice pool by taking a number of ten-sided dice (d10s) equal to the higher of the two Attributes in the pair. In order to succeed, you need at least one of the dice to roll an 8 or higher (also called a "}, {"style": "italic", "text": "Hit"}, {"style": "regular", "text": "). If it does, you succeed, if it doesn't you fail."}]}, {"type": "paragraph", "text": "Examples of Simple Tests include:", "runs": [{"style": "regular", "text": "Examples of Simple Tests include:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Leaping across a chasm.", "runs": [{"style": "regular", "text": "Leaping across a chasm."}]}, {"indent": 0, "text": "Sneaking through a patrolled corridor.", "runs": [{"style": "regular", "text": "Sneaking through a patrolled corridor."}]}, {"indent": 0, "text": "Disarming a trap.", "runs": [{"style": "regular", "text": "Disarming a trap."}]}]}, {"type": "heading", "level": 3, "text": "Success Tests", "runs": [{"style": "regular", "text": "Success Tests"}]}, {"type": "paragraph", "text": "A Success Test is used for actions that are certain to succeed, but the degree of success is variable. The question isn't if you can do it, but how well you do it in the time available. For a Success Test, you form a dice pool using a number of d10s equal to the higher of the two Attributes in the pair. The highest single die roll from the pool becomes your \"success points\", which measures how effectively you performed the action.", "runs": [{"style": "regular", "text": "A Success Test is used for actions that are certain to succeed, but the degree of success is variable. The question isn't "}, {"style": "italic", "text": "if"}, {"style": "regular", "text": " you can do it, but "}, {"style": "italic", "text": "how well"}, {"style": "regular", "text": " you do it in the time available. For a Success Test, you form a dice pool using a number of d10s equal to the "}, {"style": "italic", "text": "higher"}, {"style": "regular", "text": " of the two Attributes in the pair. The highest single die roll from the pool becomes your \"success points\", which measures how effectively you performed the action."}]}, {"type": "paragraph", "text": "Examples of Success Tests include:", "runs": [{"style": "regular", "text": "Examples of Success Tests include:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Moving around the battlefield and seeing how much distance you cover.", "runs": [{"style": "regular", "text": "Moving around the battlefield and seeing how much distance you cover."}]}, {"indent": 0, "text": "Applying first aid to a wounded crewmate to see how many wounds you can patch up.", "runs": [{"style": "regular", "text": "Applying first aid to a wounded crewmate to see how many wounds you can patch up."}]}, {"indent": 0, "text": "Spending a day in the workshop repairing your ship to see how much progress you make.", "runs": [{"style": "regular", "text": "Spending a day in the workshop repairing your ship to see how much progress you make."}]}]}, {"type": "heading", "level": 3, "text": "Complex Tests", "runs": [{"style": "regular", "text": "Complex Tests"}]}, {"type": "paragraph", "text": "Complex Tests are for situations where you need to know both if an action is successful and how successful it is. This is most common in combat, where you need to know if an attack hits and, if it does, how much damage it deals.", "runs": [{"style": "regular", "text": "Complex Tests are for situations where you need to know both "}, {"style": "italic", "text": "if"}, {"style": "regular", "text": " an action is successful and "}, {"style": "italic", "text": "how"}, {"style": "regular", "text": " successful it is. This is most common in combat, where you need to know if an attack hits and, if it does, how much damage it deals."}]}, {"type": "paragraph", "text": "A Complex Test is a two-step process:", "runs": [{"style": "regular", "text": "A Complex Test is a two-step process:"}]}, {"type": "list", "ordered": true, "items": [{"indent": 0, "text": "The Action Roll: First, you make a roll to see if you succeed at all. This is identical to a Simple Test: you roll a number of d10s equal to the higher of the two Attributes in the pair. If your highest die is a 7 or lower, your action fails.", "runs": [{"style": "bold", "text": "The Action Roll:"}, {"style": "regular", "text": " First, you make a roll to see if you succeed at all. This is identical to a Simple Test: you roll a number of d10s equal to the "}, {"style": "bold", "text": "higher"}, {"style": "regular", "text": " of the two Attributes in the pair. If your highest die is a 7 or lower, your action fails."}]}, {"indent": 0, "text": "The Success Roll: If your Action Roll is a success (at least one die shows 8 or higher), you then determine the quality of your success. Select a number of dice from your Action Roll pool equal to the lower of the two Attributes (allowing you to carry over upgraded d12s and leave behind downgraded d8s whenever possible) and roll them. The highest value rolled on these dice becomes your \"success points.\"", "runs": [{"style": "bold", "text": "The Success Roll:"}, {"style": "regular", "text": " If your Action Roll is a success (at least one die shows 8 or higher), you then determine the "}, {"style": "italic", "text": "quality"}, {"style": "regular", "text": " of your success. Select a number of dice from your Action Roll pool equal to the "}, {"style": "bold", "text": "lower"}, {"style": "regular", "text": " of the two Attributes (allowing you to carry over upgraded "}, {"style": "mono", "text": "d12"}, {"style": "regular", "text": "s and leave behind downgraded "}, {"style": "mono", "text": "d8"}, {"style": "regular", "text": "s whenever possible) and "}, {"style": "bold", "text": "roll them"}, {"style": "regular", "text": ". The highest value rolled on these dice becomes your \"success points.\""}]}]}, {"type": "paragraph", "text": "Essentially, a Complex Test combines a Simple Test to see if you succeed, and a Success Test to determine the degree of success.", "runs": [{"style": "regular", "text": "Essentially, a Complex Test combines a Simple Test to see if you succeed, and a Success Test to determine the degree of success."}]}, {"type": "heading", "level": 2, "text": "The Importance of Narration", "runs": [{"style": "regular", "text": "The Importance of Narration"}]}, {"type": "paragraph", "text": "It is crucial to understand that the GM determines the type of test and the Attribute Pair based on how you describe your character's actions. Your narration matters. The choices you make in describing an action can change the Attributes used, and therefore the dice you roll.", "runs": [{"style": "regular", "text": "It is crucial to understand that the GM determines the type of test and the Attribute Pair based on "}, {"style": "italic", "text": "how you describe your character's actions"}, {"style": "regular", "text": ". Your narration matters. The choices you make in describing an action can change the Attributes used, and therefore the dice you roll."}]}, {"type": "paragraph", "text": "For example, let's say your character is trying to persuade an NPC:", "runs": [{"style": "regular", "text": "For example, let's say your character is trying to persuade an NPC:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "If you say, \"I try to reason with him, surely he will see my point in all this.\" the GM will call for an Presence + Knowledge test, splashing in Knowledge for the reasoning part.", "runs": [{"style": "regular", "text": "If you say, "}, {"style": "bold", "text": "\"I try to reason with him, surely he will see my point in all this.\""}, {"style": "regular", "text": " the GM will call for an "}, {"style": "bold", "text": "Presence + Knowledge"}, {"style": "regular", "text": " test, splashing in Knowledge for the reasoning part."}]}, {"indent": 0, "text": "If you instead say, \"I lay it on thick and try to charm the guy.\" the GM will call for a Presence + Presence test.", "runs": [{"style": "regular", "text": "If you instead say, "}, {"style": "bold", "text": "\"I lay it on thick and try to charm the guy.\""}, {"style": "regular", "text": " the GM will call for a "}, {"style": "bold", "text": "Presence + Presence"}, {"style": "regular", "text": " test."}]}, {"indent": 0, "text": "If you narrate, \"I get all up in his face and make it very clear to him in no uncertain terms that he will do as I say\" the GM will call for an Strength + Presence test.", "runs": [{"style": "regular", "text": "If you narrate, "}, {"style": "bold", "text": "\"I get all up in his face and make it very clear to him in no uncertain terms that he will do as I say\""}, {"style": "regular", "text": " the GM will call for an "}, {"style": "bold", "text": "Strength + Presence"}, {"style": "regular", "text": " test."}]}, {"indent": 0, "text": "And if you instead say, \"I hold my gun to his head and start counting\" the GM could still ask for the Damage or the Load (size) of the gun and say roll that plus your Presence.", "runs": [{"style": "regular", "text": "And if you instead say, "}, {"style": "bold", "text": "\"I hold my gun to his head and start counting\""}, {"style": "regular", "text": " the GM could still ask for the "}, {"style": "bold", "text": "Damage"}, {"style": "regular", "text": " or the "}, {"style": "bold", "text": "Load"}, {"style": "regular", "text": " (size) of the gun and say roll that plus your "}, {"style": "bold", "text": "Presence"}, {"style": "regular", "text": "."}]}]}, {"type": "heading", "level": 2, "text": "Upgrades and Downgrades", "runs": [{"style": "regular", "text": "Upgrades and Downgrades"}]}, {"type": "paragraph", "text": "Situational factors can influence the outcome of a test. A character might have a significant advantage, like using a high-quality tool, or a disadvantage, like working in a hazardous environment. These are represented by Upgrades and Downgrades.", "runs": [{"style": "regular", "text": "Situational factors can influence the outcome of a test. A character might have a significant advantage, like using a high-quality tool, or a disadvantage, like working in a hazardous environment. These are represented by "}, {"style": "bold", "text": "Upgrades"}, {"style": "regular", "text": " and "}, {"style": "bold", "text": "Downgrades"}, {"style": "regular", "text": "."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Upgrade: For each net Upgrade, you change one of the d10s in your dice pool to a twelve-sided die (d12). If all the dice in your pool are already d12s, each further Upgrade adds a new d10 to the pool.", "runs": [{"style": "bold", "text": "Upgrade:"}, {"style": "regular", "text": " For each net "}, {"style": "bold", "text": "Upgrade"}, {"style": "regular", "text": ", you change one of the d10s in your dice pool to a twelve-sided die (d12). If all the dice in your pool are already d12s, each further "}, {"style": "bold", "text": "Upgrade"}, {"style": "regular", "text": " adds a new d10 to the pool."}]}, {"indent": 0, "text": "Downgrade: For each net Downgrade, you change one of the d10s in your dice pool to an eight-sided die (d8). If all the dice in your pool are already d8s, each further Downgrade forces you to remove a d8 from the pool.", "runs": [{"style": "bold", "text": "Downgrade:"}, {"style": "regular", "text": " For each net "}, {"style": "bold", "text": "Downgrade"}, {"style": "regular", "text": ", you change one of the d10s in your dice pool to an eight-sided die (d8). If all the dice in your pool are already d8s, each further "}, {"style": "bold", "text": "Downgrade"}, {"style": "regular", "text": " forces you to remove a d8 from the pool."}]}]}, {"type": "paragraph", "text": "Before any roll, the GM assesses the situation and assigns Upgrades for advantages and Downgrades for disadvantages. These cancel each other out on a 1-to-1 basis (e.g., 3 Upgrades and 2 Downgrades yields a net of 1 Upgrade).", "runs": [{"style": "regular", "text": "Before any roll, the GM assesses the situation and assigns Upgrades for advantages and Downgrades for disadvantages. These cancel each other out on a 1-to-1 basis (e.g., 3 Upgrades and 2 Downgrades yields a net of 1 Upgrade)."}]}, {"type": "paragraph", "text": "The net number of Upgrades or Downgrades has a maximum limit of 6. For instance, if you have 8 Upgrades and 1 Downgrade, you have a net of 7 Upgrades, but you will only apply 6 to the roll.", "runs": [{"style": "regular", "text": "The net number of Upgrades or Downgrades has a maximum limit of 6. For instance, if you have 8 Upgrades and 1 Downgrade, you have a net of 7 Upgrades, but you will only apply 6 to the roll."}]}, {"type": "paragraph", "text": "In the rare case that you run out of all dice to downgrade, the test is considered extremely difficult. You roll two d8s and must take the lower of the two results as your final outcome.", "runs": [{"style": "regular", "text": "In the rare case that you run out of all dice to downgrade, the test is considered extremely difficult. You roll two d8s and must take the lower of the two results as your final outcome."}]}, {"type": "table", "num_cols": 4, "num_rows": 5, "headers": ["Tier", "Die", "Hit", "Role"], "rows": [["**Downgraded**", "`d8`", "`8+`", "Adverse strain or hazard"], ["**Standard**", "`d10`", "`8+`", "Baseline test pool"], ["**Upgraded**", "`d12`", "`8+`", "Advantage or quality gear"], ["**Gambit**", "Saved", "`8+`", "Banked max-value die (cap 4)"]], "cell_runs": [[[{"style": "bold", "text": "Downgraded"}], [{"style": "mono", "text": "d8"}], [{"style": "mono", "text": "8+"}], [{"style": "regular", "text": "Adverse strain or hazard"}]], [[{"style": "bold", "text": "Standard"}], [{"style": "mono", "text": "d10"}], [{"style": "mono", "text": "8+"}], [{"style": "regular", "text": "Baseline test pool"}]], [[{"style": "bold", "text": "Upgraded"}], [{"style": "mono", "text": "d12"}], [{"style": "mono", "text": "8+"}], [{"style": "regular", "text": "Advantage or quality gear"}]], [[{"style": "bold", "text": "Gambit"}], [{"style": "regular", "text": "Saved"}], [{"style": "mono", "text": "8+"}], [{"style": "regular", "text": "Banked max-value die (cap 4)"}]]]}, {"type": "heading", "level": 2, "text": "Gambit", "runs": [{"style": "regular", "text": "Gambit"}]}, {"type": "paragraph", "text": "Gambit is a special resource that bends the odds in the player's favor. It's a pool of dice you've previously saved up to use later when you need it the most. You start each session with 0 Gambit Dice.", "runs": [{"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " is a special resource that bends the odds in the player's favor. It's a pool of dice you've previously saved up to use later when you need it the most. You start each session with "}, {"style": "bold", "text": "0 Gambit Dice"}, {"style": "regular", "text": "."}]}, {"type": "heading", "level": 3, "text": "Earning Gambit", "runs": [{"style": "regular", "text": "Earning Gambit"}]}, {"type": "paragraph", "text": "You can earn Gambit during any test where you roll at least one die. After you roll your dice pool for a test, if any die shows its maximum possible value (e.g., a 10 on a d10, or a 12 on a d12), you have a choice. You can either use that die as part of your test as normal, or you can \"bank\" it for later. If you choose to bank it, you remove the die from your current roll and add it to your personal Gambit pool. You can have a maximum of 4 Gambit Dice at any time.", "runs": [{"style": "regular", "text": "You can earn "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " during any test where you roll at least one die. After you roll your dice pool for a test, if any die shows its maximum possible value (e.g., a 10 on a d10, or a 12 on a d12), you have a choice. You can either use that die as part of your test as normal, or you can \"bank\" it for later. If you choose to bank it, you remove the die from your current roll and add it to your personal "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " pool. You can have a maximum of 4 Gambit Dice at any time."}]}, {"type": "heading", "level": 3, "text": "Spending Gambit", "runs": [{"style": "regular", "text": "Spending Gambit"}]}, {"type": "paragraph", "text": "You can spend a Gambit die from your pool on any test your character makes. You can declare you are spending Gambit at any point during the test—before you roll, after you see the results, anytime. When you spend a Gambit die, you simply add it to your current dice pool and roll it. Its result is added to the other dice, potentially changing the outcome of the test.", "runs": [{"style": "regular", "text": "You can spend a "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " die from your pool on any test your character makes. You can declare you are spending "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " at any point during the test—before you roll, after you see the results, anytime. When you spend a "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " die, you simply add it to your current dice pool and roll it. Its result is added to the other dice, potentially changing the outcome of the test."}]}, {"type": "paragraph", "text": "A Gambit die is unaffected by any Upgrades or Downgrades, any added Gambit dice retain their original type.", "runs": [{"style": "regular", "text": "A "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " die is unaffected by any "}, {"style": "bold", "text": "Upgrades"}, {"style": "regular", "text": " or "}, {"style": "bold", "text": "Downgrades"}, {"style": "regular", "text": ", any added "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " dice retain their original type."}]}, {"type": "paragraph", "text": "When taking a Complex Test, you can carry the Gambit dice you added to the Action Roll over to the Success Roll, but you still can only use as many dice for the Success Roll as your lower Attribute states. If your lower Attribute is a 3 for example and you rolled your Action Roll with 3d10 + 1d12 from Gambit, you can select the d12 Gambit die to carry forward to the Success Roll, but you still only use 3 dice for the Success Roll, making it a 2d10 + 1d12 pool.", "runs": [{"style": "regular", "text": "When taking a Complex Test, you can carry the Gambit dice you added to the Action Roll over to the Success Roll, but you still can only use as many dice for the Success Roll as your lower Attribute states. If your lower Attribute is a 3 for example and you rolled your Action Roll with 3d10 + 1d12 from Gambit, you can select the d12 Gambit die to carry forward to the Success Roll, but you still only use 3 dice for the Success Roll, making it a 2d10 + 1d12 pool."}]}, {"type": "heading", "level": 3, "text": "The Golden Rule of Gambit", "runs": [{"style": "regular", "text": "The Golden Rule of Gambit"}]}, {"type": "paragraph", "text": "There is one crucial restriction on using Gambit: a player can either spend or gain Gambit during a test, but not both. This means that if you spend any Gambit from your pool on a test, you cannot choose to bank any dice from that test to earn new Gambit. Conversely, if you bank a die from a roll to earn a Gambit, you cannot spend any Gambit on that same test.", "runs": [{"style": "regular", "text": "There is one crucial restriction on using "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": ": "}, {"style": "bold", "text": "a player can either spend or gain Gambit during a test, but not both."}, {"style": "regular", "text": " This means that if you spend any "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " from your pool on a test, you cannot choose to bank any dice from that test to earn new "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": ". Conversely, if you bank a die from a roll to earn a "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": ", you cannot spend any "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": " on that same test."}]}, {"type": "heading", "level": 3, "text": "Putting It All Together: An Example Test", "runs": [{"style": "regular", "text": "Putting It All Together: An Example Test"}]}, {"type": "paragraph", "text": "Let's see how all these elements come together in play:", "runs": [{"style": "regular", "text": "Let's see how all these elements come together in play:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "The Scenario: While serving an arrest warrant in a dockside warehouse, Jax is pinned in a firefight by a gang of armed smugglers who chose the wrong day to resist a Corsair. His attempts at a peaceful resolution have fallen on deaf ears, and now it's time to end this the hard way. Jax draws his gun, aims, and pulls the trigger. This is a Complex Test, as they need to know if the shot hits and how much damage it deals. Shots with a firearm are taken with Finesse + Accuracy. Jax has Finesse 4, his weapon has Accuracy 3, and he holds two d10s in his Gambit pool.", "runs": [{"style": "bold", "text": "The Scenario:"}, {"style": "regular", "text": " While serving an arrest warrant in a dockside warehouse, Jax is pinned in a firefight by a gang of armed smugglers who chose the wrong day to resist a Corsair. His attempts at a peaceful resolution have fallen on deaf ears, and now it's time to end this the hard way. Jax draws his gun, aims, and pulls the trigger. This is a "}, {"style": "bold", "text": "Complex Test"}, {"style": "regular", "text": ", as they need to know if the shot hits and how much damage it deals. Shots with a firearm are taken with "}, {"style": "bold", "text": "Finesse + Accuracy"}, {"style": "regular", "text": ". Jax has "}, {"style": "bold", "text": "Finesse 4"}, {"style": "regular", "text": ", his weapon has "}, {"style": "bold", "text": "Accuracy 3"}, {"style": "regular", "text": ", and he holds two d10s in his Gambit pool."}]}, {"indent": 0, "text": "1. The Action Roll (Did the shot hit?): For the first part of a Complex Test, Jax uses the higher of the two Attributes (Finesse 4), assembling a dice pool of 4d10. He rolls [2, 4, 5, 7]. The highest result is 7 (a miss). Jax spends a Gambit die: \"I'm spending a Gambit.\" He rolls the banked d10 and gets an [8]. His pool is now [2, 4, 5, 7, 8]. With an 8, the shot now hits.", "runs": [{"style": "bold", "text": "1. The Action Roll (Did the shot hit?):"}, {"style": "regular", "text": " For the first part of a Complex Test, Jax uses the higher of the two Attributes ("}, {"style": "bold", "text": "Finesse 4"}, {"style": "regular", "text": "), assembling a dice pool of "}, {"style": "bold", "text": "4d10"}, {"style": "regular", "text": ". He rolls "}, {"style": "mono", "text": "[2, 4, 5, 7]"}, {"style": "regular", "text": ". The highest result is 7 (a miss). Jax spends a Gambit die: "}, {"style": "italic", "text": "\"I'm spending a Gambit.\""}, {"style": "regular", "text": " He rolls the banked d10 and gets an "}, {"style": "mono", "text": "[8]"}, {"style": "regular", "text": ". His pool is now "}, {"style": "mono", "text": "[2, 4, 5, 7, 8]"}, {"style": "regular", "text": ". With an 8, the shot now hits."}]}, {"indent": 0, "text": "2. The Success Roll (How much damage was dealt?): For the second part of a Complex Test, Jax uses the lower Attribute (Accuracy 3), selecting 3 dice from his Action Roll pool and rolling them: [2, 4, 5]. The highest die is a 5 (5 points of damage). Jax decides to maximize the damage: \"I'm spending my second Gambit die.\" He rolls his second banked d10 and rolls a [9]. His Success pool is now [2, 4, 5, 9]. The highest result is a 9. Jax's gun has a damage bonus of +3 so the total damage is 12.", "runs": [{"style": "bold", "text": "2. The Success Roll (How much damage was dealt?):"}, {"style": "regular", "text": " For the second part of a Complex Test, Jax uses the lower Attribute ("}, {"style": "bold", "text": "Accuracy 3"}, {"style": "regular", "text": "), selecting 3 dice from his Action Roll pool and rolling them: "}, {"style": "mono", "text": "[2, 4, 5]"}, {"style": "regular", "text": ". The highest die is a 5 (5 points of damage). Jax decides to maximize the damage: "}, {"style": "italic", "text": "\"I'm spending my second Gambit die.\""}, {"style": "regular", "text": " He rolls his second banked d10 and rolls a "}, {"style": "mono", "text": "[9]"}, {"style": "regular", "text": ". His Success pool is now "}, {"style": "mono", "text": "[2, 4, 5, 9]"}, {"style": "regular", "text": ". The highest result is a 9. Jax's gun has a damage bonus of +3 so the total damage is 12."}]}, {"indent": 0, "text": "Resolution: Jax deals 12 points of damage to one of the gangsters, taking them out of the fight for good. And with the last roll being a particularly unlucky one that still did the job, Jax likes his odds of survival in this firefight.", "runs": [{"style": "bold", "text": "Resolution:"}, {"style": "regular", "text": " Jax deals 12 points of damage to one of the gangsters, taking them out of the fight for good. And with the last roll being a particularly unlucky one that still did the job, Jax likes his odds of survival in this firefight."}]}]}, {"type": "heading", "level": 2, "text": "Contesting a Test", "runs": [{"style": "regular", "text": "Contesting a Test"}]}, {"type": "paragraph", "text": "Often, a test isn't just against a static obstacle; it's against an active opponent who is trying to interfere. When a character is the target of another character's test (like being shot at, deceived, or tackled), they have the opportunity to contest.", "runs": [{"style": "regular", "text": "Often, a test isn't just against a static obstacle; it's against an active opponent who is trying to interfere. When a character is the target of another character's test (like being shot at, deceived, or tackled), they have the opportunity to contest."}]}, {"type": "paragraph", "text": "In order to contest an action taken by another creature, you must be in close physical proximity to its target—typically sharing the immediate space with them. For example, you can contest an attack coming at you or an ally right beside you, and you can contest an enemy's movement crossing your space. On the other hand, you cannot contest a hostile creature reviving an ally 40 meters away by shooting at them.", "runs": [{"style": "regular", "text": "In order to contest an action taken by another creature, you must be in close physical proximity to its target—typically sharing the immediate space with them. For example, you can contest an attack coming at you or an ally right beside you, and you can contest an enemy's movement crossing your space. On the other hand, you cannot contest a hostile creature reviving an ally 40 meters away by shooting at them."}]}, {"type": "paragraph", "text": "To perform a Contest, the defending creature rolls a Simple Test determined by the GM (called a Contest Roll). Each die landing 8 or higher (a Hit) eliminates the highest die from the roll you contested.", "runs": [{"style": "regular", "text": "To perform a "}, {"style": "bold", "text": "Contest"}, {"style": "regular", "text": ", the defending creature rolls a "}, {"style": "bold", "text": "Simple Test"}, {"style": "regular", "text": " determined by the GM (called a "}, {"style": "bold", "text": "Contest Roll"}, {"style": "regular", "text": "). Each die landing "}, {"style": "bold", "text": "8 or higher (a Hit)"}, {"style": "regular", "text": " eliminates the highest die from the roll you contested."}]}, {"type": "paragraph", "text": "You resist a test if your Contest Roll eliminates every 8+ die from the contested roll.", "runs": [{"style": "regular", "text": "You "}, {"style": "bold", "text": "resist"}, {"style": "regular", "text": " a test if your Contest Roll eliminates every 8+ die from the contested roll."}]}, {"type": "paragraph", "text": "You can contest Success Tests as well. If, after contesting, no 8+ dice remain in the contested character's pool, the Success Test generates 0 Success Points, even if there are dice that are yet to be eliminated.", "runs": [{"style": "regular", "text": "You can contest "}, {"style": "bold", "text": "Success Tests"}, {"style": "regular", "text": " as well. If, after contesting, no 8+ dice remain in the contested character's pool, the Success Test generates "}, {"style": "bold", "text": "0 Success Points"}, {"style": "regular", "text": ", even if there are dice that are yet to be eliminated."}]}, {"type": "paragraph", "text": "You can also contest actions that would normally not require a test (such as shushing someone before they can speak, or preventing an enemy you knocked prone from standing up). When this happens, you declare your intent to contest, and the contested creature must decide if they are willing to perform a Simple Test to complete their action—which you can then contest—or forego it altogether.", "runs": [{"style": "regular", "text": "You can also contest actions that would normally not require a test (such as shushing someone before they can speak, or preventing an enemy you knocked prone from standing up). When this happens, you declare your intent to contest, and the contested creature must decide if they are willing to perform a "}, {"style": "bold", "text": "Simple Test"}, {"style": "regular", "text": " to complete their action—which you can then contest—or forego it altogether."}]}, {"type": "heading", "level": 3, "text": "Contesting Area of Effect Tests", "runs": [{"style": "regular", "text": "Contesting Area of Effect Tests"}]}, {"type": "paragraph", "text": "Area of Effect (AoE) attacks—such as explosives, MANTLE area abilities, or a Boss's concussive shockwave—resolve with a single shared Success Test rolled against everyone caught in the affected area. Each target in the area may individually spend 1 AP to Contest the roll (for example, rolling Agility to dive behind cover or Strength to brace against a shockwave).", "runs": [{"style": "regular", "text": "Area of Effect (AoE) attacks—such as explosives, MANTLE area abilities, or a Boss's concussive shockwave—resolve with a "}, {"style": "bold", "text": "single shared Success Test"}, {"style": "regular", "text": " rolled against everyone caught in the affected area. Each target in the area may individually spend "}, {"style": "bold", "text": "1 AP"}, {"style": "regular", "text": " to "}, {"style": "bold", "text": "Contest"}, {"style": "regular", "text": " the roll (for example, rolling "}, {"style": "bold", "text": "Agility"}, {"style": "regular", "text": " to dive behind cover or "}, {"style": "bold", "text": "Strength"}, {"style": "regular", "text": " to brace against a shockwave)."}]}, {"type": "paragraph", "text": "When contesting an AoE, your Contest Roll Hits eliminate the highest dice from your own personal copy of the attacker's roll rather than removing dice for everyone else in the area. If your Contest eliminates every 8+ die from your copy, the attack yields 0 Success Points against you—negating both the damage and any secondary rider such as a Push Effect. If any 8+ dice remain on your copy, you suffer damage equal to the highest remaining die, and only un-eliminated Hits on your copy can fuel Crit or Blast bonuses against you.", "runs": [{"style": "regular", "text": "When contesting an AoE, your "}, {"style": "bold", "text": "Contest Roll"}, {"style": "regular", "text": " Hits eliminate the highest dice from "}, {"style": "bold", "text": "your own personal copy of the attacker's roll"}, {"style": "regular", "text": " rather than removing dice for everyone else in the area. If your Contest eliminates every "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " die from your copy, the attack yields "}, {"style": "bold", "text": "0 Success Points"}, {"style": "regular", "text": " against you—negating both the damage and any secondary rider such as a Push Effect. If any "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " dice remain on your copy, you suffer damage equal to the highest remaining die, and only un-eliminated Hits on your copy can fuel "}, {"style": "bold", "text": "Crit"}, {"style": "regular", "text": " or "}, {"style": "bold", "text": "Blast"}, {"style": "regular", "text": " bonuses against you."}]}, {"type": "paragraph", "text": "Dedicated area-defense counter-measures that physically intercept an attack at its source—such as an APS Beacon shooting down a grenade mid-flight—are the sole exception: their Contest Hits eliminate dice from the shared pool for everyone.", "runs": [{"style": "regular", "text": "Dedicated area-defense counter-measures that physically intercept an attack at its source—such as an "}, {"style": "bold", "text": "APS Beacon"}, {"style": "regular", "text": " shooting down a grenade mid-flight—are the sole exception: their Contest Hits eliminate dice from the "}, {"style": "bold", "text": "shared pool for everyone"}, {"style": "regular", "text": "."}]}, {"type": "heading", "level": 3, "text": "Contest Example", "runs": [{"style": "regular", "text": "Contest Example"}]}, {"type": "paragraph", "text": "Returning to our gunslinger Jax: On their turn, one of the smugglers returns fire, scoring a [7, 8, 9] on the Action Roll. Normally, Jax would take a hit, but he decides to Contest this roll by diving for cover. The GM says this requires a good helping of Agility + Instinct. Jax has Agility 3 and Instinct 2, so he gets to roll with 3d10 for his Contest Roll, scoring [3, 8, 10]. Jax's two Hits eliminate the two Hits from the smuggler's Action Roll, meaning the contest was successful and Jax dodged the bullet.", "runs": [{"style": "regular", "text": "Returning to our gunslinger Jax: On their turn, one of the smugglers returns fire, scoring a "}, {"style": "mono", "text": "[7, 8, 9]"}, {"style": "regular", "text": " on the Action Roll. Normally, Jax would take a hit, but he decides to Contest this roll by diving for cover. The GM says this requires a good helping of "}, {"style": "bold", "text": "Agility + Instinct"}, {"style": "regular", "text": ". Jax has Agility 3 and Instinct 2, so he gets to roll with 3d10 for his "}, {"style": "bold", "text": "Contest Roll"}, {"style": "regular", "text": ", scoring "}, {"style": "mono", "text": "[3, 8, 10]"}, {"style": "regular", "text": ". Jax's two Hits eliminate the two Hits from the smuggler's Action Roll, meaning the contest was successful and Jax dodged the bullet."}]}, {"type": "heading", "level": 2, "text": "Teamwork", "runs": [{"style": "regular", "text": "Teamwork"}]}, {"type": "paragraph", "text": "Sometimes, a single character isn't enough for the job. When multiple characters cooperate on the same task at the same time—forcing open a hydraulic blast door, infiltrating past a vigilant patrol, or executing a coordinated breach—they can use Teamwork.", "runs": [{"style": "regular", "text": "Sometimes, a single character isn't enough for the job. When multiple characters cooperate on the same task at the same time—forcing open a hydraulic blast door, infiltrating past a vigilant patrol, or executing a coordinated breach—they can use "}, {"style": "bold", "text": "Teamwork"}, {"style": "regular", "text": "."}]}, {"type": "heading", "level": 3, "text": "Joining a Teamwork Action", "runs": [{"style": "regular", "text": "Joining a Teamwork Action"}]}, {"type": "paragraph", "text": "Any character's action can be turned into a Teamwork Test by additional eligible characters declaring their intent to join. A character can join a Teamwork action if:", "runs": [{"style": "regular", "text": "Any character's action can be turned into a "}, {"style": "bold", "text": "Teamwork Test"}, {"style": "regular", "text": " by additional eligible characters declaring their intent to join. A character can join a Teamwork action if:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Proximity: The participants are in close physical proximity to each other and their shared objective.", "runs": [{"style": "bold", "text": "Proximity:"}, {"style": "regular", "text": " The participants are in close physical proximity to each other and their shared objective."}]}, {"indent": 0, "text": "Appropriate Contribution: Each participant rolls the Attribute Pair appropriate to their weapon, gear, or method of action. Participants do not need to roll the same Attribute Pair! For example, two characters forcing a heavy blast door might both roll Strength + Strength, but in a coordinated combat assault, one character might swing a hammer (Strength + Finesse, Striking) while an ally thrusts with a combat knife (Agility + Finesse, Piercing). Because all tests evaluate Hits on an 8 or higher, dice can be swapped freely between pools regardless of which attributes generated them.", "runs": [{"style": "bold", "text": "Appropriate Contribution:"}, {"style": "regular", "text": " Each participant rolls the Attribute Pair appropriate to their weapon, gear, or method of action. Participants do not need to roll the same Attribute Pair! For example, two characters forcing a heavy blast door might both roll "}, {"style": "bold", "text": "Strength + Strength"}, {"style": "regular", "text": ", but in a coordinated combat assault, one character might swing a hammer ("}, {"style": "bold", "text": "Strength + Finesse"}, {"style": "regular", "text": ", Striking) while an ally thrusts with a combat knife ("}, {"style": "bold", "text": "Agility + Finesse"}, {"style": "regular", "text": ", Piercing). Because all tests evaluate Hits on an 8 or higher, dice can be swapped freely between pools regardless of which attributes generated them."}]}, {"indent": 0, "text": "Shared Target or Objective: If the action has a target or destination, it must be identical for all participants (firing on the same enemy, treating the same wounded ally, forcing the same bulkhead).", "runs": [{"style": "bold", "text": "Shared Target or Objective:"}, {"style": "regular", "text": " If the action has a target or destination, it must be identical for all participants (firing on the same enemy, treating the same wounded ally, forcing the same bulkhead)."}]}, {"indent": 0, "text": "Logical Feasibility: The task must be something that multiple people can realistically cooperate on simultaneously.", "runs": [{"style": "bold", "text": "Logical Feasibility:"}, {"style": "regular", "text": " The task must be something that multiple people can realistically cooperate on simultaneously."}]}]}, {"type": "heading", "level": 3, "text": "The Dice Swap", "runs": [{"style": "regular", "text": "The Dice Swap"}]}, {"type": "paragraph", "text": "After all participants declare their intent to cooperate, everyone rolls their respective test pools simultaneously.", "runs": [{"style": "regular", "text": "After all participants declare their intent to cooperate, everyone rolls their respective test pools simultaneously."}]}, {"type": "paragraph", "text": "Once the dice hit the table, any two participants can swap any amount of dice between their pools. The strategic purpose of this exchange is mutual support: characters with surplus high-value dice (8+) pass extra results to allies who rolled low, ensuring the entire team achieves its goal or shaves away vulnerabilities.", "runs": [{"style": "regular", "text": "Once the dice hit the table, "}, {"style": "bold", "text": "any two participants can swap any amount of dice between their pools"}, {"style": "regular", "text": ". The strategic purpose of this exchange is mutual support: characters with surplus high-value dice (8+) pass extra results to allies who rolled low, ensuring the entire team achieves its goal or shaves away vulnerabilities."}]}, {"type": "heading", "level": 3, "text": "Contesting Teamwork: Defender's Advantage", "runs": [{"style": "regular", "text": "Contesting Teamwork: Defender's Advantage"}]}, {"type": "paragraph", "text": "When an adversary is targeted by a Teamwork action, the defender gains the Defender's Advantage:", "runs": [{"style": "regular", "text": "When an adversary is targeted by a Teamwork action, the defender gains the "}, {"style": "bold", "text": "Defender's Advantage"}, {"style": "regular", "text": ":"}]}, {"type": "list", "ordered": true, "items": [{"indent": 0, "text": "Team Rolls: All attacking participants roll their dice pools simultaneously.", "runs": [{"style": "bold", "text": "Team Rolls:"}, {"style": "regular", "text": " All attacking participants roll their dice pools simultaneously."}]}, {"indent": 0, "text": "Team Swaps: Attackers coordinate and commit their dice distribution.", "runs": [{"style": "bold", "text": "Team Swaps:"}, {"style": "regular", "text": " Attackers coordinate and commit their dice distribution."}]}, {"indent": 0, "text": "Defender Rolls: The defender rolls their Contest pool after the attackers commit their dice swap.", "runs": [{"style": "bold", "text": "Defender Rolls:"}, {"style": "regular", "text": " The defender rolls their Contest pool "}, {"style": "italic", "text": "after"}, {"style": "regular", "text": " the attackers commit their dice swap."}]}, {"indent": 0, "text": "Targeted Elimination: Each Hit (8+) on the Contest Roll allows the defender to eliminate the highest die from whichever participating attacker's pool the defender chooses. The defender can focus all Hits onto a single attacker to knock them out of the test, or split Hits across multiple foes.", "runs": [{"style": "bold", "text": "Targeted Elimination:"}, {"style": "regular", "text": " Each Hit (8+) on the Contest Roll allows the defender to eliminate the highest die from "}, {"style": "bold", "text": "whichever participating attacker's pool the defender chooses"}, {"style": "regular", "text": ". The defender can focus all Hits onto a single attacker to knock them out of the test, or split Hits across multiple foes."}]}, {"indent": 0, "text": "Knocking Attackers Out: In a Complex Test, if the defender eliminates all 8+ dice from an attacker's pool, that attacker fails their Action Roll completely and cannot advance to the Success Roll. Only attackers who retain an 8+ move forward to roll damage!", "runs": [{"style": "bold", "text": "Knocking Attackers Out:"}, {"style": "regular", "text": " In a Complex Test, if the defender eliminates all 8+ dice from an attacker's pool, that attacker fails their Action Roll completely and "}, {"style": "bold", "text": "cannot advance to the Success Roll"}, {"style": "regular", "text": ". Only attackers who retain an 8+ move forward to roll damage!"}]}]}, {"type": "heading", "level": 3, "text": "Complex Tests & Contests in Teamwork", "runs": [{"style": "regular", "text": "Complex Tests & Contests in Teamwork"}]}, {"type": "paragraph", "text": "Teamwork can be employed across both stages of a Complex Test. Surviving attackers roll their Success pools and may swap dice between their Success pools as well, funneling high dice onto an operative with high-damage weapons or critical effects.", "runs": [{"style": "regular", "text": "Teamwork can be employed across both stages of a Complex Test. Surviving attackers roll their Success pools and may "}, {"style": "bold", "text": "swap dice between their Success pools as well"}, {"style": "regular", "text": ", funneling high dice onto an operative with high-damage weapons or critical effects."}]}, {"type": "paragraph", "text": "Defenders can also use Teamwork to resist incoming actions: when multiple defenders coordinate to resist an action, they roll their contest pools simultaneously, swap dice to maximize total Hits (8+), and allocate their combined eliminations against the attackers.", "runs": [{"style": "regular", "text": "Defenders can also use Teamwork to resist incoming actions: when multiple defenders coordinate to resist an action, they roll their contest pools simultaneously, swap dice to maximize total Hits (8+), and allocate their combined eliminations against the attackers."}]}, {"type": "heading", "level": 3, "text": "Example", "runs": [{"style": "regular", "text": "Example"}]}, {"type": "paragraph", "text": "Jax, Tessa and Silas are trying to sneak into a gang hideout undetected. They have guards patrolling the area but the team feels like it's up for the challenge.", "runs": [{"style": "regular", "text": "Jax, Tessa and Silas are trying to sneak into a gang hideout undetected. They have guards patrolling the area but the team feels like it's up for the challenge."}]}, {"type": "list", "ordered": true, "items": [{"indent": 0, "text": "Initial Rolls:", "runs": [{"style": "bold", "text": "Initial Rolls:"}]}, {"indent": 1, "text": "Jax (4 dice): rolls [10, 9, 4, 2] — Two Hits (a 10 and a 9).", "runs": [{"style": "bold", "text": "Jax (4 dice):"}, {"style": "regular", "text": " rolls "}, {"style": "mono", "text": "[10, 9, 4, 2]"}, {"style": "regular", "text": " — Two Hits (a "}, {"style": "mono", "text": "10"}, {"style": "regular", "text": " and a "}, {"style": "mono", "text": "9"}, {"style": "regular", "text": ")."}]}, {"indent": 1, "text": "Tessa (2 dice): rolls [5, 3] — Zero Hits (a failure; Tessa is about to stumble on loose grating).", "runs": [{"style": "bold", "text": "Tessa (2 dice):"}, {"style": "regular", "text": " rolls "}, {"style": "mono", "text": "[5, 3]"}, {"style": "regular", "text": " — Zero Hits (a failure; Tessa is about to stumble on loose grating)."}]}, {"indent": 1, "text": "Silas (3 dice): rolls [8, 6, 2] — One Hit (an 8).", "runs": [{"style": "bold", "text": "Silas (3 dice):"}, {"style": "regular", "text": " rolls "}, {"style": "mono", "text": "[8, 6, 2]"}, {"style": "regular", "text": " — One Hit (an "}, {"style": "mono", "text": "8"}, {"style": "regular", "text": ")."}]}, {"indent": 0, "text": "Teamwork & The Swap: Jax rolled two hits, so he can pass his spare 9 to Tessa's pool in exchange for Tessa's 3.", "runs": [{"style": "bold", "text": "Teamwork & The Swap:"}, {"style": "regular", "text": " Jax rolled two hits, so he can pass his spare "}, {"style": "mono", "text": "9"}, {"style": "regular", "text": " to Tessa's pool in exchange for Tessa's "}, {"style": "mono", "text": "3"}, {"style": "regular", "text": "."}]}, {"indent": 0, "text": "Final Pools & Outcome:", "runs": [{"style": "bold", "text": "Final Pools & Outcome:"}]}, {"indent": 1, "text": "Jax's pool: [10, 4, 3, 2] (Highest die: 10 — Success)", "runs": [{"style": "bold", "text": "Jax's pool:"}, {"style": "regular", "text": " "}, {"style": "mono", "text": "[10, 4, 3, 2]"}, {"style": "regular", "text": " (Highest die: "}, {"style": "mono", "text": "10"}, {"style": "regular", "text": " — "}, {"style": "bold", "text": "Success"}, {"style": "regular", "text": ")"}]}, {"indent": 1, "text": "Tessa's pool: [9, 5] (Highest die: 9 — Success)", "runs": [{"style": "bold", "text": "Tessa's pool:"}, {"style": "regular", "text": " "}, {"style": "mono", "text": "[9, 5]"}, {"style": "regular", "text": " (Highest die: "}, {"style": "mono", "text": "9"}, {"style": "regular", "text": " — "}, {"style": "bold", "text": "Success"}, {"style": "regular", "text": ")"}]}, {"indent": 1, "text": "Silas's pool: [8, 6, 2] (Highest die: 8 — Success)", "runs": [{"style": "bold", "text": "Silas's pool:"}, {"style": "regular", "text": " "}, {"style": "mono", "text": "[8, 6, 2]"}, {"style": "regular", "text": " (Highest die: "}, {"style": "mono", "text": "8"}, {"style": "regular", "text": " — "}, {"style": "bold", "text": "Success"}, {"style": "regular", "text": ")"}]}]}, {"type": "paragraph", "text": "Because every character now holds at least one die showing 8 or higher, Jax's surplus success covers Tessa's mistake, and the entire team slips past the guards completely undetected.", "runs": [{"style": "regular", "text": "Because every character now holds at least one die showing 8 or higher, Jax's surplus success covers Tessa's mistake, and the entire team slips past the guards completely undetected."}]}], "link_warnings": []}, {"source_file": "01_core_mechanics/02_scenes_pacing_and_action.md", "word_count": 1590, "blocks": [{"type": "heading", "level": 2, "text": "Scenes, Pacing, and Action", "runs": [{"style": "regular", "text": "Scenes, Pacing, and Action"}]}, {"type": "paragraph", "text": "Corsair's gameplay is structured to keep the action moving and give every character a chance to shine. The story unfolds in Scenes, which are the fundamental building blocks of your adventure. However, not all scenes are paced the same. The GM can control the narrative flow by \"zooming in\" or \"zooming out\" on the action, changing the scope of a scene from a single, heart-pounding moment to the events of an entire day.", "runs": [{"style": "regular", "text": "Corsair's gameplay is structured to keep the action moving and give every character a chance to shine. The story unfolds in "}, {"style": "bold", "text": "Scenes"}, {"style": "regular", "text": ", which are the fundamental building blocks of your adventure. However, not all scenes are paced the same. The GM can control the narrative flow by \"zooming in\" or \"zooming out\" on the action, changing the scope of a scene from a single, heart-pounding moment to the events of an entire day."}]}, {"type": "paragraph", "text": "The game distinguishes between three types of scenes based on their scope: Moment to Moment, Place to Place, and Day to Day.", "runs": [{"style": "regular", "text": "The game distinguishes between three types of scenes based on their scope: "}, {"style": "bold", "text": "Moment to Moment"}, {"style": "regular", "text": ", "}, {"style": "bold", "text": "Place to Place"}, {"style": "regular", "text": ", and "}, {"style": "bold", "text": "Day to Day"}, {"style": "regular", "text": "."}]}, {"type": "heading", "level": 3, "text": "Scene Types and Pacing", "runs": [{"style": "regular", "text": "Scene Types and Pacing"}]}, {"type": "paragraph", "text": "Think of the scene type as a camera lens. The GM can zoom in for a close-up on a dramatic confrontation or zoom out to quickly cover a long journey.", "runs": [{"style": "regular", "text": "Think of the scene type as a camera lens. The GM can zoom in for a close-up on a dramatic confrontation or zoom out to quickly cover a long journey."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Day to Day: This is the most \"zoomed-out\" level of play. It's used to cover long periods of time in which the characters are engaged in ongoing activities, but nothing requires immediate, second-by-second attention. This could be a day spent repairing the ship, several days of interplanetary travel, or a month of downtime in a bustling city.", "runs": [{"style": "bold", "text": "Day to Day:"}, {"style": "regular", "text": " This is the most \"zoomed-out\" level of play. It's used to cover long periods of time in which the characters are engaged in ongoing activities, but nothing requires immediate, second-by-second attention. This could be a day spent repairing the ship, several days of interplanetary travel, or a month of downtime in a bustling city."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Place to Place: This is the mid-level scope, focusing on a specific location and the events that unfold there. It's used for exploring a space station, navigating a dangerous asteroid field, or investigating a crime scene. Time is more fluid here than in Moment to Moment play, but the focus is on a single, contiguous area.", "runs": [{"style": "bold", "text": "Place to Place:"}, {"style": "regular", "text": " This is the mid-level scope, focusing on a specific location and the events that unfold there. It's used for exploring a space station, navigating a dangerous asteroid field, or investigating a crime scene. Time is more fluid here than in Moment to Moment play, but the focus is on a single, contiguous area."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Moment to Moment: This is the most \"zoomed-in\" level of play, where every second counts. This is for high-stakes situations like combat, a frantic chase, or a tense negotiation.", "runs": [{"style": "bold", "text": "Moment to Moment:"}, {"style": "regular", "text": " This is the most \"zoomed-in\" level of play, where every second counts. This is for high-stakes situations like combat, a frantic chase, or a tense negotiation."}]}]}, {"type": "table", "num_cols": 4, "num_rows": 4, "headers": ["Pacing", "Round", "Budget", "Typical Scope"], "rows": [["**Day to Day**", "Full day", "`3 AP`", "Travel, repairs, downtime"], ["**Place to Place**", "Min–hrs", "`3 AP`", "Exploring sites, investigation"], ["**Moment to Moment**", "~12 sec", "`3 AP`", "Combat, chases, standoffs"]], "cell_runs": [[[{"style": "bold", "text": "Day to Day"}], [{"style": "regular", "text": "Full day"}], [{"style": "mono", "text": "3 AP"}], [{"style": "regular", "text": "Travel, repairs, downtime"}]], [[{"style": "bold", "text": "Place to Place"}], [{"style": "regular", "text": "Min–hrs"}], [{"style": "mono", "text": "3 AP"}], [{"style": "regular", "text": "Exploring sites, investigation"}]], [[{"style": "bold", "text": "Moment to Moment"}], [{"style": "regular", "text": "~12 sec"}], [{"style": "mono", "text": "3 AP"}], [{"style": "regular", "text": "Combat, chases, standoffs"}]]]}, {"type": "heading", "level": 3, "text": "Action Points", "runs": [{"style": "regular", "text": "Action Points"}]}, {"type": "paragraph", "text": "Action Points are the currency you spend to perform any sort of action requiring a test. Every Test you take, regardless of its kind, requires 1 Action Point. Every Contest you take also costs an Action Point. When working as a Team, each participant has to pay an Action Point to participate in the test.", "runs": [{"style": "regular", "text": "Action Points are the currency you spend to perform any sort of action requiring a test. Every Test you take, regardless of its kind, requires 1 Action Point. Every Contest you take also costs an Action Point. When working as a Team, each participant has to pay an Action Point to participate in the test."}]}, {"type": "paragraph", "text": "In some cases the GM might also call on you to spend an Action Point without taking a test, for example, to transit from one location to the next.", "runs": [{"style": "regular", "text": "In some cases the GM might also call on you to spend an Action Point without taking a test, for example, to transit from one location to the next."}]}, {"type": "paragraph", "text": "Players get 3 Action Points for each pacing, and they use the type of Action Point based on the pacing they are in. NPCs also get action points and use them to take actions that impact the scene. Characters in the scene who have Action Points are referred to as actors.", "runs": [{"style": "regular", "text": "Players get 3 Action Points for each pacing, and they use the type of Action Point based on the pacing they are in. NPCs also get action points and use them to take actions that impact the scene. Characters in the scene who have Action Points are referred to as actors."}]}, {"type": "heading", "level": 3, "text": "Rounds", "runs": [{"style": "regular", "text": "Rounds"}]}, {"type": "paragraph", "text": "Within any scene, the action is broken down into Rounds. A round is a period of in-game time appropriate to the scene's pacing that lasts until all actors have spent all their action points or passed.", "runs": [{"style": "regular", "text": "Within any scene, the action is broken down into "}, {"style": "bold", "text": "Rounds"}, {"style": "regular", "text": ". A round is a period of in-game time appropriate to the scene's pacing that lasts until all actors have spent all their action points or passed."}]}, {"type": "paragraph", "text": "A round in moment-to-moment pacing is only a dozen or so seconds long. In place-to-place pacing, a round might last from minutes to a few hours, while in day-to-day pacing, it's a full day.", "runs": [{"style": "regular", "text": "A round in moment-to-moment pacing is only a dozen or so seconds long. In place-to-place pacing, a round might last from minutes to a few hours, while in day-to-day pacing, it's a full day."}]}, {"type": "paragraph", "text": "Every round begins by all creatures refilling their Action Points of the current pacing to the maximum.", "runs": [{"style": "regular", "text": "Every round begins by all creatures refilling their Action Points of the current pacing to the maximum."}]}, {"type": "paragraph", "text": "When the round ends, the GM gets an opportunity to introduce new characters into the scene, based on the broader scope of the scene that's playing out and the amount of time that passed during the round. This can be new reinforcements arriving in a moment-to-moment gunfight, or an inspection from the local authorities while you are going place-to-place. This also lets the GM advance the plot via NPCs that are acting outside the ongoing scene.", "runs": [{"style": "regular", "text": "When the round ends, the GM gets an opportunity to introduce new characters into the scene, based on the broader scope of the scene that's playing out and the amount of time that passed during the round. This can be new reinforcements arriving in a moment-to-moment gunfight, or an inspection from the local authorities while you are going place-to-place. This also lets the GM advance the plot via NPCs that are acting outside the ongoing scene."}]}, {"type": "heading", "level": 3, "text": "Turns", "runs": [{"style": "regular", "text": "Turns"}]}, {"type": "paragraph", "text": "Each round is divided into multiple turns of two different types: The Player Turn and the GM Turn.", "runs": [{"style": "regular", "text": "Each round is divided into multiple turns of two different types: The "}, {"style": "bold", "text": "Player Turn"}, {"style": "regular", "text": " and the "}, {"style": "bold", "text": "GM Turn"}, {"style": "regular", "text": "."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Player Turn: During the Player Turn, the players decide and declare what their characters are doing. Players can act in any order they wish. You can coordinate your actions, set up combos, and react to each other's decisions dynamically.", "runs": [{"style": "bold", "text": "Player Turn:"}, {"style": "regular", "text": " During the Player Turn, the players decide and declare what their characters are doing. "}, {"style": "bold", "text": "Players can act in any order they wish."}, {"style": "regular", "text": " You can coordinate your actions, set up combos, and react to each other's decisions dynamically."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "GM Turn: During the GM Turn, the Game Master narrates the actions of the non-player characters (NPCs) in the scene. This is when every NPC makes their moves. If there are no NPCs in the scene other than the players, the GM simply skips their turn.", "runs": [{"style": "bold", "text": "GM Turn:"}, {"style": "regular", "text": " During the GM Turn, the Game Master narrates the actions of the non-player characters (NPCs) in the scene. This is when every NPC makes their moves. If there are no NPCs in the scene other than the players, the GM simply skips their turn."}]}]}, {"type": "paragraph", "text": "The turn swaps from the players to the GM (or vice versa) after the active side has spent a total of 2 or more Action Points and resolved their last action.", "runs": [{"style": "regular", "text": "The turn swaps from the players to the GM (or vice versa) after the active side has spent a total of 2 or more Action Points and resolved their last action."}]}, {"type": "heading", "level": 3, "text": "Going First", "runs": [{"style": "regular", "text": "Going First"}]}, {"type": "paragraph", "text": "Every round begins with the Player Turn. The players always act first, coordinating their moves and executing their strategies before the GM responds with the actions of non-player characters.", "runs": [{"style": "regular", "text": "Every round begins with the Player Turn. The players always act first, coordinating their moves and executing their strategies before the GM responds with the actions of non-player characters."}]}, {"type": "heading", "level": 3, "text": "Teamwork Actions", "runs": [{"style": "regular", "text": "Teamwork Actions"}]}, {"type": "paragraph", "text": "Teamwork allows multiple characters to contribute to a single goal. When characters use Teamwork, they can spend their Action Points to contribute to the collective effort. While players spending Action Points to participate in a Teamwork Test counts towards the 2AP per Turn limit, reaching the limit doesn't stop additional characters from participating. The turn will only end once the Teamwork Test has resolved.", "runs": [{"style": "regular", "text": "Teamwork allows multiple characters to contribute to a single goal. When characters use Teamwork, they can spend their Action Points to contribute to the collective effort. While players spending Action Points to participate in a Teamwork Test counts towards the 2AP per Turn limit, reaching the limit doesn't stop additional characters from participating. The turn will only end once the Teamwork Test has resolved."}]}, {"type": "heading", "level": 3, "text": "Delayed Actions", "runs": [{"style": "regular", "text": "Delayed Actions"}]}, {"type": "paragraph", "text": "During high-stakes encounters, characters do not always act immediately; often, a disciplined Corsair holds their fire until an enemy leaves cover, waits for an incoming threat to breach a threshold, or readies a shot to interrupt a hostile move. You can prepare for such moments by declaring a Delayed Action.", "runs": [{"style": "regular", "text": "During high-stakes encounters, characters do not always act immediately; often, a disciplined Corsair holds their fire until an enemy leaves cover, waits for an incoming threat to breach a threshold, or readies a shot to interrupt a hostile move. You can prepare for such moments by declaring a "}, {"style": "bold", "text": "Delayed Action"}, {"style": "regular", "text": "."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Setting Up (1 AP): On your turn, you spend 1 Action Point to prepare a delayed action. When declaring a delayed action, you must specify two things:", "runs": [{"style": "bold", "text": "Setting Up (1 AP):"}, {"style": "regular", "text": " On your turn, you spend "}, {"style": "bold", "text": "1 Action Point"}, {"style": "regular", "text": " to prepare a delayed action. When declaring a delayed action, you must specify two things:"}]}, {"indent": 1, "text": "The Trigger: The observable event or condition you are reacting to (e.g., \"when an enemy steps out of cover,\" \"if Brant draws a sidearm,\" or \"when the blast door starts to open\").", "runs": [{"style": "bold", "text": "The Trigger:"}, {"style": "regular", "text": " The observable event or condition you are reacting to (e.g., "}, {"style": "italic", "text": "\"when an enemy steps out of cover,\""}, {"style": "regular", "text": " "}, {"style": "italic", "text": "\"if Brant draws a sidearm,\""}, {"style": "regular", "text": " or "}, {"style": "italic", "text": "\"when the blast door starts to open\""}, {"style": "regular", "text": ")."}]}, {"indent": 1, "text": "The Planned Action: The specific action you intend to take when the trigger occurs. The planned action must be manageable within 1 AP (such as taking a shot with a firearm, swinging a melee weapon, making a Simple Test, or moving up to your base movement distance).", "runs": [{"style": "bold", "text": "The Planned Action:"}, {"style": "regular", "text": " The specific action you intend to take when the trigger occurs. The planned action must be manageable within "}, {"style": "bold", "text": "1 AP"}, {"style": "regular", "text": " (such as taking a shot with a firearm, swinging a melee weapon, making a Simple Test, or moving up to your base movement distance)."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Declaring Timing (Before vs. After): You have tactical freedom over when your action resolves relative to the trigger, but you must declare your timing beforehand when setting it up:", "runs": [{"style": "bold", "text": "Declaring Timing (Before vs. After):"}, {"style": "regular", "text": " You have tactical freedom over when your action resolves relative to the trigger, but you must declare your timing beforehand when setting it up:"}]}, {"indent": 1, "text": "Reacting Before (Interrupt): You act before the triggering event resolves. For instance, declaring that you will shoot at a target the moment they attempt to fire at you allows you to shoot first, potentially eliminating or disrupting them before their attack can land.", "runs": [{"style": "bold", "text": "Reacting Before (Interrupt):"}, {"style": "regular", "text": " You act "}, {"style": "italic", "text": "before"}, {"style": "regular", "text": " the triggering event resolves. For instance, declaring that you will shoot at a target the moment they attempt to fire at you allows you to shoot first, potentially eliminating or disrupting them before their attack can land."}]}, {"indent": 1, "text": "Reacting After (Response): You act after the triggering event has completed. For instance, waiting until an enemy has moved completely out from behind heavy cover into open ground before firing ensures they cannot claim cover bonuses against your attack.", "runs": [{"style": "bold", "text": "Reacting After (Response):"}, {"style": "regular", "text": " You act "}, {"style": "italic", "text": "after"}, {"style": "regular", "text": " the triggering event has completed. For instance, waiting until an enemy has moved completely out from behind heavy cover into open ground before firing ensures they cannot claim cover bonuses against your attack."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Action Point & Turn Accounting: The 1 AP cost is paid on the turn you set up the delayed action, counting against the 2 AP limit of that turn. When the trigger condition occurs and you take your action, it requires 0 additional AP in that moment, and it does not count against the AP limit of the turn in which it triggers.", "runs": [{"style": "bold", "text": "Action Point & Turn Accounting:"}, {"style": "regular", "text": " The 1 AP cost is paid "}, {"style": "bold", "text": "on the turn you set up the delayed action"}, {"style": "regular", "text": ", counting against the 2 AP limit of that turn. When the trigger condition occurs and you take your action, it requires "}, {"style": "bold", "text": "0 additional AP"}, {"style": "regular", "text": " in that moment, and it does not count against the AP limit of the turn in which it triggers."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Resolution and Expiration: When the trigger condition is met, you immediately execute the declared test or action. If you take a test before the trigger occurs, if something prevents you from taking the specified action, or if the round ends without the trigger occurring, your delayed action is lost.", "runs": [{"style": "bold", "text": "Resolution and Expiration:"}, {"style": "regular", "text": " When the trigger condition is met, you immediately execute the declared test or action. If you take a test before the trigger occurs, if something prevents you from taking the specified action, or if the round ends without the trigger occurring, your delayed action is lost."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Delayed Teamwork Actions: Multiple characters can coordinate to set up a shared delayed action (such as establishing a crossfire overwatch or setting a synchronized ambush).", "runs": [{"style": "bold", "text": "Delayed Teamwork Actions:"}, {"style": "regular", "text": " Multiple characters can coordinate to set up a shared delayed action (such as establishing a crossfire overwatch or setting a synchronized ambush)."}]}, {"indent": 1, "text": "Setup: All participants must share the same space, spend 1 AP each, and agree upon the exact same Trigger, Target, and Timing (Before or After). Each participant prepares the action and Attribute Pair appropriate to their weapon or tool. An ally can spend 1 AP on a subsequent turn to join an existing ally's delayed action if they enter their space.", "runs": [{"style": "bold", "text": "Setup:"}, {"style": "regular", "text": " All participants must share the same space, spend "}, {"style": "bold", "text": "1 AP"}, {"style": "regular", "text": " each, and agree upon the exact same "}, {"style": "bold", "text": "Trigger"}, {"style": "regular", "text": ", "}, {"style": "bold", "text": "Target"}, {"style": "regular", "text": ", and "}, {"style": "bold", "text": "Timing"}, {"style": "regular", "text": " (Before or After). Each participant prepares the action and Attribute Pair appropriate to their weapon or tool. An ally can spend 1 AP on a subsequent turn to join an existing ally's delayed action if they enter their space."}]}, {"indent": 1, "text": "Triggering & Swapping: When the trigger condition occurs, all linked participants roll simultaneously for 0 additional AP and can swap dice between their pools under standard Teamwork rules. If the target contests, Defender's Advantage applies normally.", "runs": [{"style": "bold", "text": "Triggering & Swapping:"}, {"style": "regular", "text": " When the trigger condition occurs, all linked participants roll simultaneously for "}, {"style": "bold", "text": "0 additional AP"}, {"style": "regular", "text": " and can swap dice between their pools under standard Teamwork rules. If the target contests, Defender's Advantage applies normally."}]}, {"indent": 1, "text": "Disruption: If an individual participant takes an action or is disrupted before the trigger occurs, their readied action is lost, but remaining allies can still execute their delayed action when the condition is met.", "runs": [{"style": "bold", "text": "Disruption:"}, {"style": "regular", "text": " If an individual participant takes an action or is disrupted before the trigger occurs, their readied action is lost, but remaining allies can still execute their delayed action when the condition is met."}]}]}, {"type": "heading", "level": 3, "text": "Zooming In and Out", "runs": [{"style": "regular", "text": "Zooming In and Out"}]}, {"type": "paragraph", "text": "The GM can transition between pacings as the story demands.", "runs": [{"style": "regular", "text": "The GM can transition between pacings as the story demands."}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Zooming In: When a broader scene suddenly becomes more dangerous or dramatic, the GM can \"zoom in.\" For example, while the crew is exploring an abandoned freighter (Place to Place), they might be ambushed by barricaded pirate scavengers, instantly shifting the scene to Moment to Moment. When zooming in, all characters present in the scene refill their Action Points in the new, narrower pacing to their maximum (3 AP) and begin a fresh round. Any ongoing effects created in the broader pacing are retained.", "runs": [{"style": "bold", "text": "Zooming In:"}, {"style": "regular", "text": " When a broader scene suddenly becomes more dangerous or dramatic, the GM can \"zoom in.\" For example, while the crew is exploring an abandoned freighter (Place to Place), they might be ambushed by barricaded pirate scavengers, instantly shifting the scene to Moment to Moment. When zooming in, all characters present in the scene refill their Action Points in the new, narrower pacing to their maximum (3 AP) and begin a fresh round. Any ongoing effects created in the broader pacing are retained."}]}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Zooming Out: When a high-stakes scene concludes, the GM \"zooms out\" back to the broader pacing. Players set aside their tactical Action Points and resume the broader pacing with their remaining broader Action Points. If characters still have Action Points remaining in that broader round, they continue their shift or day; if all broader AP have been spent, the broader round concludes at the End of the Round. All ongoing effects created in the narrower pacing are lost.", "runs": [{"style": "bold", "text": "Zooming Out:"}, {"style": "regular", "text": " When a high-stakes scene concludes, the GM \"zooms out\" back to the broader pacing. Players set aside their tactical Action Points and resume the broader pacing with their remaining broader Action Points. If characters still have Action Points remaining in that broader round, they continue their shift or day; if all broader AP have been spent, the broader round concludes at the End of the Round. All ongoing effects created in the narrower pacing are lost."}]}]}], "link_warnings": []}, {"source_file": "01_core_mechanics/03_effects.md", "word_count": 1671, "blocks": [{"type": "heading", "level": 2, "text": "Effects", "runs": [{"style": "regular", "text": "Effects"}]}, {"type": "paragraph", "text": "While succeeding at a test achieves your immediate objective, game mechanics in Corsair invite you to shape the battleground, create tactical openings, and alter the narrative flow of a scene. This is accomplished through Effects. Rather than relying solely on standard outcomes, Effects allow you to convert exceptional rolls into dynamic opportunities—turning a single strike into a sweeping attack, driving an opponent backward, or setting up a defensive barrier for an ally.", "runs": [{"style": "regular", "text": "While succeeding at a test achieves your immediate objective, game mechanics in Corsair invite you to shape the battleground, create tactical openings, and alter the narrative flow of a scene. This is accomplished through "}, {"style": "bold", "text": "Effects"}, {"style": "regular", "text": ". Rather than relying solely on standard outcomes, Effects allow you to convert exceptional rolls into dynamic opportunities—turning a single strike into a sweeping attack, driving an opponent backward, or setting up a defensive barrier for an ally."}]}, {"type": "heading", "level": 3, "text": "Activating Effects", "runs": [{"style": "regular", "text": "Activating Effects"}]}, {"type": "paragraph", "text": "To activate an Effect, you sacrifice Hits—dice displaying a result of 8 or higher—rolled during an Action Roll or a Success Roll, depending on the specific Effect's requirements.", "runs": [{"style": "regular", "text": "To activate an Effect, you sacrifice "}, {"style": "bold", "text": "Hits"}, {"style": "regular", "text": "—dice displaying a result of 8 or higher—rolled during an Action Roll or a Success Roll, depending on the specific Effect's requirements."}]}, {"type": "paragraph", "text": "Activating an Effect is an exercise in collaborative storytelling between you and the Game Master. The Effect you declare must align logically with your character's action, declared narration, and chosen Attribute Pair. For instance, you cannot use an attack roll with a rifle to push a heavy blast door shut across the room, but you could easily describe forcing an enemy backward into cover or shooting out a control panel. The GM retains final discretion on whether an Effect fits naturally into the unfolding fiction.", "runs": [{"style": "regular", "text": "Activating an Effect is an exercise in collaborative storytelling between you and the Game Master. The Effect you declare must align logically with your character's action, declared narration, and chosen Attribute Pair. For instance, you cannot use an attack roll with a rifle to push a heavy blast door shut across the room, but you could easily describe forcing an enemy backward into cover or shooting out a control panel. The GM retains final discretion on whether an Effect fits naturally into the unfolding fiction."}]}, {"type": "heading", "level": 3, "text": "Action Effects", "runs": [{"style": "regular", "text": "Action Effects"}]}, {"type": "paragraph", "text": "Action Effects are activated during your Action Roll. By setting aside Hits before moving on to resolve your Success Roll, you can manipulate the immediate environment or extend the reach of your action:", "runs": [{"style": "regular", "text": "Action Effects are activated during your "}, {"style": "bold", "text": "Action Roll"}, {"style": "regular", "text": ". By setting aside Hits before moving on to resolve your Success Roll, you can manipulate the immediate environment or extend the reach of your action:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Chain Effect: When performing an action directed at a single target out of several eligible choices—most commonly during combat—you may spend Hits on a Chain Effect. For each Hit you sacrifice from your Action Roll, you select one additional eligible target to include in the action. When chaining a Complex Test, perform a single Success Roll using the lower Attribute; the highest die applies individually to every target caught in the chain. You cannot chain actions that naturally affect multiple targets by default. Furthermore, if the base action requires expending a specific resource (such as ammunition, power cells, or consumable gear), you must pay that resource cost separately for each chained target. When making a ranged attack, you can only chain targets in the same range band, and the combined use of Chain and Crit effects cannot exceed your weapon's Rate of Fire (RoF).", "runs": [{"style": "bold", "text": "Chain Effect:"}, {"style": "regular", "text": " When performing an action directed at a single target out of several eligible choices—most commonly during combat—you may spend Hits on a "}, {"style": "bold", "text": "Chain Effect"}, {"style": "regular", "text": ". For each Hit you sacrifice from your Action Roll, you select one additional eligible target to include in the action. When chaining a Complex Test, perform a single Success Roll using the lower Attribute; the highest die applies individually to every target caught in the chain. You cannot chain actions that naturally affect multiple targets by default. Furthermore, if the base action requires expending a specific resource (such as ammunition, power cells, or consumable gear), you must pay that resource cost separately for each chained target. When making a ranged attack, you can only chain targets in the same range band, and the combined use of Chain and Crit effects cannot exceed your weapon's Rate of Fire (RoF)."}]}, {"indent": 0, "text": "Upgrade and Downgrade Effect: When your action creates a clear situational advantage for yourself or an impending disadvantage for an enemy, you can activate an Upgrade or Downgrade Effect. Each Hit spent from your Action Roll allows you to step up or step down a die on subsequent tests related to that altered circumstance. If you are resolving a Complex Test, you may apply this effect immediately to step up dice on your own upcoming Success Roll without needing to specify the situational advantage.", "runs": [{"style": "bold", "text": "Upgrade and Downgrade Effect:"}, {"style": "regular", "text": " When your action creates a clear situational advantage for yourself or an impending disadvantage for an enemy, you can activate an "}, {"style": "bold", "text": "Upgrade or Downgrade Effect"}, {"style": "regular", "text": ". Each Hit spent from your Action Roll allows you to step up or step down a die on subsequent tests related to that altered circumstance. If you are resolving a Complex Test, you may apply this effect immediately to step up dice on your own upcoming Success Roll without needing to specify the situational advantage."}]}, {"indent": 0, "text": "Blocker Effect: If your narration aims to hinder, interrupt, or prevent an enemy from carrying out a specific future action, you can establish a Blocker Effect. For every 2 Hits you sacrifice from your Action Roll, you set aside 1 Hit to create a pool of defensive dice. When an opponent attempts the blocked action, each set-aside Hit negates the single highest die from their test pool before resolving. Once a set-aside Hit negates an opponent's die, that set-aside Hit is expended. The Blocker Effect persists until all set-aside Hits are exhausted. If an opponent attempts to perform an action that normally does not require a test (such as opening a latch or standing up), the Blocker forces them to execute a Simple Test first; failing to eliminate all set-aside Hits prevents them from completing the action.", "runs": [{"style": "bold", "text": "Blocker Effect:"}, {"style": "regular", "text": " If your narration aims to hinder, interrupt, or prevent an enemy from carrying out a specific future action, you can establish a "}, {"style": "bold", "text": "Blocker Effect"}, {"style": "regular", "text": ". For every "}, {"style": "bold", "text": "2 Hits"}, {"style": "regular", "text": " you sacrifice from your Action Roll, you set aside 1 Hit to create a pool of defensive dice. When an opponent attempts the blocked action, each set-aside Hit negates the single highest die from their test pool before resolving. Once a set-aside Hit negates an opponent's die, that set-aside Hit is expended. The Blocker Effect persists until all set-aside Hits are exhausted. If an opponent attempts to perform an action that normally does not require a test (such as opening a latch or standing up), the Blocker forces them to execute a "}, {"style": "bold", "text": "Simple Test"}, {"style": "regular", "text": " first; failing to eliminate all set-aside Hits prevents them from completing the action."}]}]}, {"type": "heading", "level": 3, "text": "Success Effects", "runs": [{"style": "regular", "text": "Success Effects"}]}, {"type": "paragraph", "text": "Success Effects are activated during your Success Roll, allowing you to amplify the effectiveness or intensity of an action that has already proven successful:", "runs": [{"style": "regular", "text": "Success Effects are activated during your "}, {"style": "bold", "text": "Success Roll"}, {"style": "regular", "text": ", allowing you to amplify the effectiveness or intensity of an action that has already proven successful:"}]}, {"type": "list", "ordered": false, "items": [{"indent": 0, "text": "Crit Effect: The primary Success Effect across all Success Rolls. For every Hit (8+) sacrificed from your Success Roll pool, you add +2 Success Points directly to your highest remaining die value.", "runs": [{"style": "bold", "text": "Crit Effect:"}, {"style": "regular", "text": " The primary Success Effect across all Success Rolls. For every Hit (8+) sacrificed from your Success Roll pool, you add "}, {"style": "bold", "text": "+2 Success Points"}, {"style": "regular", "text": " directly to your highest remaining die value."}]}, {"indent": 0, "text": "Push Effect: Leverage raw momentum or physical force to reposition a target. For each Hit sacrificed from your Success Roll, you knock or force the target backward by up to 4 meters. If solid terrain blocks the target's path, it slams into the obstacle, adding a flat +3 damage per blocked 4-meter push to an attack's damage total. If you wish to maintain pressure or stay in close proximity, you may move along with the target as they are displaced without spending additional movement. Push Effects can only be activated if Strength (or a similar physical power attribute) is included in the test's Attribute Pair; they cannot be activated with tests relying solely on finesse, mental, or social attributes.", "runs": [{"style": "bold", "text": "Push Effect:"}, {"style": "regular", "text": " Leverage raw momentum or physical force to reposition a target. For each Hit sacrificed from your Success Roll, you knock or force the target backward by up to 4 meters. If solid terrain blocks the target's path, it slams into the obstacle, adding a flat "}, {"style": "bold", "text": "+3 damage"}, {"style": "regular", "text": " per blocked 4-meter push to an attack's damage total. If you wish to maintain pressure or stay in close proximity, you may move along with the target as they are displaced without spending additional movement. Push Effects can only be activated if "}, {"style": "bold", "text": "Strength"}, {"style": "regular", "text": " (or a similar physical power attribute) is included in the test's Attribute Pair; they cannot be activated with tests relying solely on finesse, mental, or social attributes."}]}]}, {"type": "heading", "level": 3, "text": "Removing Effects", "runs": [{"style": "regular", "text": "Removing Effects"}]}, {"type": "paragraph", "text": "A character may attempt to cleanse an active effect, such as Blocker or Downgrade effects, given that their attempt makes logical sense within the narrative. To do so, they perform a Simple Test with whatever Attribute Pair the GM deems suitable, and for each hit, they remove one level of an active effect.", "runs": [{"style": "regular", "text": "A character may attempt to cleanse an active effect, such as Blocker or Downgrade effects, given that their attempt makes logical sense within the narrative. To do so, they perform a Simple Test with whatever Attribute Pair the GM deems suitable, and for each hit, they remove one level of an active effect."}]}, {"type": "heading", "level": 3, "text": "Sustained Effects", "runs": [{"style": "regular", "text": "Sustained Effects"}]}, {"type": "paragraph", "text": "Certain Effects can be sustained over time rather than depleting after a single use. An Effect can become a Sustained Effect whenever there is an active physical object (such as magnetic restraints, deployed gear, a smoke screen, or specialized equipment) or an ongoing continuous action sustaining it. When an Effect is sustained, any set-aside Hits or mechanical benefits do not deplete when triggered. Instead, the full pool of set-aside Hits or advantages resets after each affected action or attempt. Sustained Effects can be applied to any Effect type where continuous operation makes logical narrative sense—most commonly Blocker Effects or ongoing Upgrade/Downgrade Effects. A Sustained Effect can be removed just like a regular Effect. In addition, simple narrations can also cause the source of the effect to cease its proper function (like an ally simply cutting the restraints you were bound by that were the source of the Blocker effect). A Sustained Blocker is removed as soon as an action it was meant to block is successfully resolved, despite the Blocker. For example, a guard seeing through a disguise or a prisoner breaking free of their restraints.", "runs": [{"style": "regular", "text": "Certain Effects can be sustained over time rather than depleting after a single use. An Effect can become a "}, {"style": "bold", "text": "Sustained Effect"}, {"style": "regular", "text": " whenever there is an active physical object (such as magnetic restraints, deployed gear, a smoke screen, or specialized equipment) or an ongoing continuous action sustaining it. When an Effect is sustained, any set-aside Hits or mechanical benefits do not deplete when triggered. Instead, the full pool of set-aside Hits or advantages resets after each affected action or attempt. Sustained Effects can be applied to any Effect type where continuous operation makes logical narrative sense—most commonly Blocker Effects or ongoing Upgrade/Downgrade Effects. A Sustained Effect can be removed just like a regular Effect. In addition, simple narrations can also cause the source of the effect to cease its proper function (like an ally simply cutting the restraints you were bound by that were the source of the Blocker effect). A Sustained Blocker is removed as soon as an action it was meant to block is successfully resolved, despite the Blocker. For example, a guard seeing through a disguise or a prisoner breaking free of their restraints."}]}, {"type": "heading", "level": 3, "text": "Example", "runs": [{"style": "regular", "text": "Example"}]}, {"type": "callout", "variant": "quote", "title": null, "text": "Jax finds himself cornered in the wilderness by a pack of three local predators closing in on him with nasty claws and even nastier teeth.\n\nThe Corsair draws a Piercing **Stiletto** (+0 Damage Bonus, favored pair **Agility + Finesse**) and strikes first with **Agility (3) + Finesse (5)**, rolling `[3, 5, 8, 8, 9]` on his Action Roll. One Hit succeeds on the attack, and he spends his two extra Hits on a **Chain Effect** to include two additional targets—meaning all three beasts get a taste of his blade.\n\nSelecting 3 dice from his Action Roll pool for his **Success Roll** (matching his lower Attribute, **Agility 3**), Jax rolls `[6, 9, 10]`. His highest result is a `10`, which he could bank for a **Gambit**, but decides to keep on the attack instead. He sacrifices the `9` Hit to activate a **Crit Effect**, adding +2 Success Points. Adding his `+3` Favored Pair Damage Bonus (equal to his lower Attribute, **Agility 3**), Jax deals `10 + 2 + 3 = 15` damage to each predator, for 45 damage across the pack.", "paragraphs": [[{"style": "regular", "text": "Jax finds himself cornered in the wilderness by a pack of three local predators closing in on him with nasty claws and even nastier teeth."}], [{"style": "regular", "text": "The Corsair draws a Piercing "}, {"style": "bold", "text": "Stiletto"}, {"style": "regular", "text": " (+0 Damage Bonus, favored pair "}, {"style": "bold", "text": "Agility + Finesse"}, {"style": "regular", "text": ") and strikes first with "}, {"style": "bold", "text": "Agility (3) + Finesse (5)"}, {"style": "regular", "text": ", rolling "}, {"style": "mono", "text": "[3, 5, 8, 8, 9]"}, {"style": "regular", "text": " on his Action Roll. One Hit succeeds on the attack, and he spends his two extra Hits on a "}, {"style": "bold", "text": "Chain Effect"}, {"style": "regular", "text": " to include two additional targets—meaning all three beasts get a taste of his blade."}], [{"style": "regular", "text": "Selecting 3 dice from his Action Roll pool for his "}, {"style": "bold", "text": "Success Roll"}, {"style": "regular", "text": " (matching his lower Attribute, "}, {"style": "bold", "text": "Agility 3"}, {"style": "regular", "text": "), Jax rolls "}, {"style": "mono", "text": "[6, 9, 10]"}, {"style": "regular", "text": ". His highest result is a "}, {"style": "mono", "text": "10"}, {"style": "regular", "text": ", which he could bank for a "}, {"style": "bold", "text": "Gambit"}, {"style": "regular", "text": ", but decides to keep on the attack instead. He sacrifices the "}, {"style": "mono", "text": "9"}, {"style": "regular", "text": " Hit to activate a "}, {"style": "bold", "text": "Crit Effect"}, {"style": "regular", "text": ", adding +2 Success Points. Adding his "}, {"style": "mono", "text": "+3"}, {"style": "regular", "text": " Favored Pair Damage Bonus (equal to his lower Attribute, "}, {"style": "bold", "text": "Agility 3"}, {"style": "regular", "text": "), Jax deals "}, {"style": "mono", "text": "10 + 2 + 3 = 15"}, {"style": "regular", "text": " damage to each predator, for 45 damage across the pack."}]]}, {"type": "heading", "level": 3, "text": "Summary: Tests & Dice Modifiers", "runs": [{"style": "regular", "text": "Summary: Tests & Dice Modifiers"}]}, {"type": "table", "num_cols": 3, "num_rows": 9, "headers": ["Mechanic", "Dice Pool / Limit", "Resolution & Key Rule"], "rows": [["**Simple Test**", "Higher Attribute in `d10`s", "Binary outcome: at least one `8+` (a **Hit**) succeeds; otherwise fails."], ["**Success Test**", "Higher Attribute in `d10`s", "Automatic success; highest single die rolled equals your **Success Points**."], ["**Complex Test**", "Action: Higher Att; Success: Lower Att", "Two-step roll: `8+` on Action Roll succeeds, then highest die of Success Roll sets quality."], ["**Upgrade**", "Step `d10` → `d12` (cap 6 net)", "Improves Hit odds; once all dice are `d12`, each further Upgrade adds `+1d10`."], ["**Downgrade**", "Step `d10` → `d8` (cap 6 net)", "Cancels Upgrades 1-to-1; once all are `d8`, removes `1d8` (floor: roll `2d8`, keep lower)."], ["**Gambit**", "Bank max die (cap 4; start at 0)", "Spend anytime to add die to pool; **either spend or gain Gambit on a test, never both**."], ["**Contest**", "Defender rolls Simple Test (`1 AP`)", "Each `8+` Hit eliminates the highest die from the contested roll; eliminating all `8+` resists."], ["**Teamwork**", "Shared goal & proximity (`1 AP` each)", "Roll simultaneously and freely swap dice between pools; defenders get **Defender's Advantage**."]], "cell_runs": [[[{"style": "bold", "text": "Simple Test"}], [{"style": "regular", "text": "Higher Attribute in "}, {"style": "mono", "text": "d10"}, {"style": "regular", "text": "s"}], [{"style": "regular", "text": "Binary outcome: at least one "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " (a "}, {"style": "bold", "text": "Hit"}, {"style": "regular", "text": ") succeeds; otherwise fails."}]], [[{"style": "bold", "text": "Success Test"}], [{"style": "regular", "text": "Higher Attribute in "}, {"style": "mono", "text": "d10"}, {"style": "regular", "text": "s"}], [{"style": "regular", "text": "Automatic success; highest single die rolled equals your "}, {"style": "bold", "text": "Success Points"}, {"style": "regular", "text": "."}]], [[{"style": "bold", "text": "Complex Test"}], [{"style": "regular", "text": "Action: Higher Att; Success: Lower Att"}], [{"style": "regular", "text": "Two-step roll: "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " on Action Roll succeeds, then highest die of Success Roll sets quality."}]], [[{"style": "bold", "text": "Upgrade"}], [{"style": "regular", "text": "Step "}, {"style": "mono", "text": "d10"}, {"style": "regular", "text": " → "}, {"style": "mono", "text": "d12"}, {"style": "regular", "text": " (cap 6 net)"}], [{"style": "regular", "text": "Improves Hit odds; once all dice are "}, {"style": "mono", "text": "d12"}, {"style": "regular", "text": ", each further Upgrade adds "}, {"style": "mono", "text": "+1d10"}, {"style": "regular", "text": "."}]], [[{"style": "bold", "text": "Downgrade"}], [{"style": "regular", "text": "Step "}, {"style": "mono", "text": "d10"}, {"style": "regular", "text": " → "}, {"style": "mono", "text": "d8"}, {"style": "regular", "text": " (cap 6 net)"}], [{"style": "regular", "text": "Cancels Upgrades 1-to-1; once all are "}, {"style": "mono", "text": "d8"}, {"style": "regular", "text": ", removes "}, {"style": "mono", "text": "1d8"}, {"style": "regular", "text": " (floor: roll "}, {"style": "mono", "text": "2d8"}, {"style": "regular", "text": ", keep lower)."}]], [[{"style": "bold", "text": "Gambit"}], [{"style": "regular", "text": "Bank max die (cap 4; start at 0)"}], [{"style": "regular", "text": "Spend anytime to add die to pool; "}, {"style": "bold", "text": "either spend or gain Gambit on a test, never both"}, {"style": "regular", "text": "."}]], [[{"style": "bold", "text": "Contest"}], [{"style": "regular", "text": "Defender rolls Simple Test ("}, {"style": "mono", "text": "1 AP"}, {"style": "regular", "text": ")"}], [{"style": "regular", "text": "Each "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " Hit eliminates the highest die from the contested roll; eliminating all "}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": " resists."}]], [[{"style": "bold", "text": "Teamwork"}], [{"style": "regular", "text": "Shared goal & proximity ("}, {"style": "mono", "text": "1 AP"}, {"style": "regular", "text": " each)"}], [{"style": "regular", "text": "Roll simultaneously and freely swap dice between pools; defenders get "}, {"style": "bold", "text": "Defender's Advantage"}, {"style": "regular", "text": "."}]]]}, {"type": "heading", "level": 3, "text": "Summary: Scene Pacing & Action Economy", "runs": [{"style": "regular", "text": "Summary: Scene Pacing & Action Economy"}]}, {"type": "table", "num_cols": 3, "num_rows": 7, "headers": ["Scope / Rule", "Timeframe & Cost", "Operational Flow"], "rows": [["**Day to Day**", "Days to weeks (`3 AP` / round)", "Broadest zoom for interplanetary transit, ship repairs, and extended downtime."], ["**Place to Place**", "Minutes to hours (`3 AP` / round)", "Mid-level zoom for exploring stations, asteroid fields, or crime scenes."], ["**Moment to Moment**", "~10–20 seconds (`3 AP` / round)", "Tactical zoom for firefights, frantic chases, and tense negotiations."], ["**Action Points (AP)**", "`3 AP` / round; swap after `2+ AP`", "Every Test, Contest, or Teamwork contribution costs `1 AP`; players always act first."], ["**Delayed Action**", "`1 AP` on setup (`0 AP` on trigger)", "Declare Trigger, Planned Action (`1 AP`), and Timing (Before or After); expires at round end."], ["**Zooming In / Out**", "Narrative transition by GM", "Zooming in refills narrow AP to `3` (keeps broad Effects); zooming out drops narrow Effects."]], "cell_runs": [[[{"style": "bold", "text": "Day to Day"}], [{"style": "regular", "text": "Days to weeks ("}, {"style": "mono", "text": "3 AP"}, {"style": "regular", "text": " / round)"}], [{"style": "regular", "text": "Broadest zoom for interplanetary transit, ship repairs, and extended downtime."}]], [[{"style": "bold", "text": "Place to Place"}], [{"style": "regular", "text": "Minutes to hours ("}, {"style": "mono", "text": "3 AP"}, {"style": "regular", "text": " / round)"}], [{"style": "regular", "text": "Mid-level zoom for exploring stations, asteroid fields, or crime scenes."}]], [[{"style": "bold", "text": "Moment to Moment"}], [{"style": "regular", "text": "~10–20 seconds ("}, {"style": "mono", "text": "3 AP"}, {"style": "regular", "text": " / round)"}], [{"style": "regular", "text": "Tactical zoom for firefights, frantic chases, and tense negotiations."}]], [[{"style": "bold", "text": "Action Points (AP)"}], [{"style": "mono", "text": "3 AP"}, {"style": "regular", "text": " / round; swap after "}, {"style": "mono", "text": "2+ AP"}], [{"style": "regular", "text": "Every Test, Contest, or Teamwork contribution costs "}, {"style": "mono", "text": "1 AP"}, {"style": "regular", "text": "; players always act first."}]], [[{"style": "bold", "text": "Delayed Action"}], [{"style": "mono", "text": "1 AP"}, {"style": "regular", "text": " on setup ("}, {"style": "mono", "text": "0 AP"}, {"style": "regular", "text": " on trigger)"}], [{"style": "regular", "text": "Declare Trigger, Planned Action ("}, {"style": "mono", "text": "1 AP"}, {"style": "regular", "text": "), and Timing (Before or After); expires at round end."}]], [[{"style": "bold", "text": "Zooming In / Out"}], [{"style": "regular", "text": "Narrative transition by GM"}], [{"style": "regular", "text": "Zooming in refills narrow AP to "}, {"style": "mono", "text": "3"}, {"style": "regular", "text": " (keeps broad Effects); zooming out drops narrow Effects."}]]]}, {"type": "heading", "level": 3, "text": "Summary: Tactical Effects", "runs": [{"style": "regular", "text": "Summary: Tactical Effects"}]}, {"type": "table", "num_cols": 4, "num_rows": 7, "headers": ["Effect", "Roll Stage", "Hit Cost", "Mechanical Result"], "rows": [["**Chain**", "Action Roll", "`1 Hit` per extra target", "Adds 1 eligible target in range band (combined Chain + Crit cannot exceed weapon RoF)."], ["**Upgrade / Downgrade**", "Action Roll", "`1 Hit` per step", "Steps a die up/down on a related test (or immediately steps up your own Success Roll)."], ["**Blocker**", "Action Roll", "`2 Hits` per Blocker die", "Sets aside `1 Hit` to cancel an opponent's Hit; forces Simple Test on normally free actions."], ["**Crit**", "Success Roll", "`1 Hit` (`8+`) per trigger", "Adds `+2 Success Points` directly to your highest remaining die value."], ["**Push**", "Success Roll", "`1 Hit` per 4 meters", "Knocks target back up to `4 m` (requires Strength or physical power Attribute in pair)."], ["**Sustained**", "Any Effect", "Standard Effect cost", "Set-aside Hits or modifiers reset after each trigger until source is broken or cleansed."]], "cell_runs": [[[{"style": "bold", "text": "Chain"}], [{"style": "regular", "text": "Action Roll"}], [{"style": "mono", "text": "1 Hit"}, {"style": "regular", "text": " per extra target"}], [{"style": "regular", "text": "Adds 1 eligible target in range band (combined Chain + Crit cannot exceed weapon RoF)."}]], [[{"style": "bold", "text": "Upgrade / Downgrade"}], [{"style": "regular", "text": "Action Roll"}], [{"style": "mono", "text": "1 Hit"}, {"style": "regular", "text": " per step"}], [{"style": "regular", "text": "Steps a die up/down on a related test (or immediately steps up your own Success Roll)."}]], [[{"style": "bold", "text": "Blocker"}], [{"style": "regular", "text": "Action Roll"}], [{"style": "mono", "text": "2 Hits"}, {"style": "regular", "text": " per Blocker die"}], [{"style": "regular", "text": "Sets aside "}, {"style": "mono", "text": "1 Hit"}, {"style": "regular", "text": " to cancel an opponent's Hit; forces Simple Test on normally free actions."}]], [[{"style": "bold", "text": "Crit"}], [{"style": "regular", "text": "Success Roll"}], [{"style": "mono", "text": "1 Hit"}, {"style": "regular", "text": " ("}, {"style": "mono", "text": "8+"}, {"style": "regular", "text": ") per trigger"}], [{"style": "regular", "text": "Adds "}, {"style": "mono", "text": "+2 Success Points"}, {"style": "regular", "text": " directly to your highest remaining die value."}]], [[{"style": "bold", "text": "Push"}], [{"style": "regular", "text": "Success Roll"}], [{"style": "mono", "text": "1 Hit"}, {"style": "regular", "text": " per 4 meters"}], [{"style": "regular", "text": "Knocks target back up to "}, {"style": "mono", "text": "4 m"}, {"style": "regular", "text": " (requires Strength or physical power Attribute in pair)."}]], [[{"style": "bold", "text": "Sustained"}], [{"style": "regular", "text": "Any Effect"}], [{"style": "regular", "text": "Standard Effect cost"}], [{"style": "regular", "text": "Set-aside Hits or modifiers reset after each trigger until source is broken or cleansed."}]]]}], "link_warnings": []}]};
const START_FOLIO = 9;
const PAGE_COUNT = 9;

for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

// 1. Load Specimen L Assets
const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter01  = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_01.png');
const bmBannerHull = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmCallout    = Bitmap.loadFromFile(assetsDir + '/panel_hull_breach_callout.png');
const bmDatapad    = Bitmap.loadFromFile(assetsDir + '/panel_rugged_datapad.png');
const bmDpTop      = Bitmap.loadFromFile(assetsDir + '/datapad_top.png');
const bmDpMid      = Bitmap.loadFromFile(assetsDir + '/datapad_mid.png');
const bmDpBot      = Bitmap.loadFromFile(assetsDir + '/datapad_bot.png');

// Load Mechanical Icons (rasterized 300 DPI PNGs from assets/images/icons/mechanical/*.svg)
const ICONS = {};
for (const k of ['hit', 'upgrade', 'downgrade', 'gambit', 'ap', 'chain', 'blocker', 'crit', 'push']) {
    ICONS[k] = Bitmap.loadFromFile(assetsDir + '/icons/' + k + '.png');
}

const colIceTint = RGBA8(228, 238, 249, 234);

// 2. Resolve Specimen L Fonts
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

// 3. Specimen L Palette Tokens
const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colCardGlass  = RGBA8(255, 255, 255, 224);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colBorder     = RGBA8(178, 198, 222);

// 4. Create Facing-Pages A4 Document (Starts on Recto Folio 09)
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
const COL_W     = 1030.0;
const COL_GAP   = 70.0;
const CONTENT_W = COL_W * 2 + COL_GAP; // 2130.0
const COL_TOP_Y = 176.0;
const COL_BOT_Y = 3290.0;

const trackedFrames = [];

// 5. Drawing Primitives
function toFillDesc(f) {
    if (!f) return null;
    return f instanceof FillDescriptor ? f : FillDescriptor.createSolid(f);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.20, radius = 20.0, offset = 10.0, angle = -0.85) {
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

function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}

function getHeadingIcons(title) {
    const t = title.trim().toUpperCase();
    if (t === 'TESTS') return ['hit'];
    if (t === 'UPGRADES AND DOWNGRADES') return ['upgrade', 'downgrade'];
    if (t === 'GAMBIT') return ['gambit'];
    if (t === 'ACTION POINTS') return ['ap'];
    if (t === 'ACTION EFFECTS') return ['chain', 'blocker'];
    if (t === 'SUCCESS EFFECTS') return ['crit', 'push'];
    if (t.startsWith('SUMMARY: TESTS')) return ['hit', 'upgrade', 'gambit'];
    if (t.startsWith('SUMMARY: SCENE')) return ['ap'];
    if (t.startsWith('SUMMARY: TACTICAL EFFECTS')) return ['chain', 'blocker', 'crit', 'push'];
    return [];
}

function getMechanicIconsForText(text) {
    const t = text.replace(/\*/g, '').trim();
    if (/^Upgrade and Downgrade/i.test(t) || /^Upgrade\s*\/\s*Downgrade/i.test(t)) return ['upgrade', 'downgrade'];
    if (/^Upgrade\b/i.test(t)) return ['upgrade'];
    if (/^Downgrade\b/i.test(t)) return ['downgrade'];
    if (/^Gambit\b/i.test(t)) return ['gambit'];
    if (/^Simple Test\b/i.test(t) || /^Contest\b/i.test(t)) return ['hit'];
    if (/^Action Points\b/i.test(t)) return ['ap'];
    if (/^Chain\b/i.test(t)) return ['chain'];
    if (/^Blocker\b/i.test(t)) return ['blocker'];
    if (/^Crit\b/i.test(t)) return ['crit'];
    if (/^Push\b/i.test(t)) return ['push'];
    return [];
}

function drawBannerIcons(sp, rightEdgeX, y, visH, iconKeys, darkPill = false) {
    if (!iconKeys || !iconKeys.length) return 0;
    const sz = Math.min(44, Math.round(visH * 0.64));
    const gap = 12;
    const totalW = iconKeys.length * sz + (iconKeys.length - 1) * gap;
    let ix = rightEdgeX - 20 - totalW;
    if (darkPill) {
        addRect(sp, ix - 10, y + Math.round((visH - sz - 10) / 2), totalW + 20, sz + 10, RGBA8(11, 25, 46, 175));
    }
    for (const k of iconKeys) {
        if (ICONS[k]) {
            addImage(sp, ix, y + Math.round((visH - sz) / 2), sz, sz, ICONS[k]);
        }
        ix += sz + gap;
    }
    return totalW + 34;
}

function addH2Banner(sp, x, y, w, rawTitle, label, h = 74, baseFontSize = 34) {
    const title = rawTitle.toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 4.0;
    const bar = addRect(sp, x, y, w, h, makeLinearGrad(x, y, w, h, colHull, colCobalt));
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);
    const iconReserve = drawBannerIcons(sp, x + w, y, h - ruleH, icons, false);
    let fontSize = baseFontSize;
    const availW = w - 44 - iconReserve;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) fontSize = Math.max(20, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 22, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 56, baseFontSize = 26) {
    const title = rawTitle.toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 3.5;
    const bar = addRect(sp, x, y, w, h, makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep));
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colHull);
    const iconReserve = drawBannerIcons(sp, x + w, y, h - ruleH, icons, true);
    let fontSize = baseFontSize;
    const availW = w - 36 - iconReserve;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) fontSize = Math.max(18, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function parseCellRuns(raw) {
    const runs = [];
    const re = /(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
    let pos = 0, m;
    while ((m = re.exec(raw)) !== null) {
        if (m.index > pos) runs.push({ style: 'regular', text: raw.slice(pos, m.index) });
        const tok = m[0];
        if (tok.startsWith('***')) runs.push({ style: 'bold_italic', text: tok.slice(3, -3) });
        else if (tok.startsWith('**')) runs.push({ style: 'bold', text: tok.slice(2, -2) });
        else if (tok.startsWith('*')) runs.push({ style: 'italic', text: tok.slice(1, -1) });
        else if (tok.startsWith('`')) runs.push({ style: 'mono', text: tok.slice(1, -1) });
        pos = m.index + tok.length;
    }
    if (pos < raw.length) runs.push({ style: 'regular', text: raw.slice(pos) });
    return runs;
}

const TABLE_STYLES = {
    regular:    mkG(fontBody, 29.0, colBodyInk),
    bold:       mkG(fontBodyBold, 29.0, colHull),
    italic:     mkG(fontBodyItal, 30.0, colBodyInk),
    boldItalic: mkG(fontBodyBold, 29.0, colCobalt),
    mono:       mkG(fontMonoBold, 26.0, colOrangeDeep),
};

const ONE_COL_TABLE_STYLES = {
    regular:    mkG(fontBody, 26.5, colBodyInk),
    bold:       mkG(fontBodyBold, 26.5, colHull),
    italic:     mkG(fontBodyItal, 27.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 26.5, colCobalt),
    mono:       mkG(fontMonoBold, 24.5, colOrangeDeep),
};

const DATAPAD_EX_STYLES = {
    regular:    mkG(fontBody, 29.5, colBodyInk),
    bold:       mkG(fontBodyBold, 29.5, colOrangeDeep),
    italic:     mkG(fontBodyItal, 30.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 29.5, colCobalt),
    mono:       mkG(fontMonoBold, 26.5, colCobalt),
};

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

const CALLOUT_LIGHT_STYLES = {
    regular:    mkG(fontBody, 31.5, colBodyInk),
    bold:       mkG(fontBodyBold, 31.5, colHull),
    italic:     mkG(fontBodyItal, 32.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 31.5, colCobalt),
    mono:       mkG(fontMonoBold, 28.0, colOrangeDeep),
};

function decoratePageChrome(sp, pageOriginX, isVerso, folioNum, rightTitle) {
    addCoverImage(sp, pageOriginX, 0, PW, PH, bmBgSphere);
    addRect(sp, pageOriginX, 0, PW, PH, colSphereVeil);
    addRect(sp, pageOriginX, 0, PW, 10, colCobalt);
    addRect(sp, pageOriginX, 10, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 15, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 10, PW, 10, colCobalt);

    const contentX = pageOriginX + (isVerso ? M_OUTER : M_GUTTER);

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

// 6. Build Ordered Columns Across All Pages
const COLUMNS = [];
let pNum = 0;
for (let sIdx = 0; sIdx < spreads.length; sIdx++) {
    const sp = spreads[sIdx];
    doc.currentSpread = sp;
    if (sIdx === 0) {
        // Page 1 (Recto Chapter Opener)
        pNum++;
        const folio = START_FOLIO + pNum - 1;
        decoratePageChrome(sp, 0, false, folio, 'Chapter 1: Core Mechanics');
        const cx = M_GUTTER;
        COLUMNS.push({ sp, page: folio, col: 1, x: cx, topY: 418, botY: COL_BOT_Y });
        COLUMNS.push({ sp, page: folio, col: 2, x: cx + COL_W + COL_GAP, topY: 418, botY: COL_BOT_Y });
    } else {
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, 'Chapter 1: Core Mechanics');
            COLUMNS.push({ sp, page: folio, col: 1, x: M_OUTER, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, col: 2, x: M_OUTER + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, 'Chapter 1: Core Mechanics');
            const rx = PW + M_GUTTER;
            COLUMNS.push({ sp, page: folio, col: 1, x: rx, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, col: 2, x: rx + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
    }
}

// --- PAGE 1 HERO H1 CHAPTER 01 OPENER BANNER ---
{
    const sp = spreads[0];
    doc.currentSpread = sp;
    const bx = M_GUTTER, banY = 156, banH = 228;
    const bNode = addImage(sp, bx, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(sp, bx + 74, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapter01.width / bmChapter01.height));
    const numX = bx + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter01);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 66, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('CORE MECHANICS');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('TESTS, DICE POOLS & ACTION ECONOMY');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - bx) - 100, 130, sb, 'Ch01_H1_Title');
}

// 7. Column Flow State Machine with Widow/Orphan & Lead-In Keep Rules
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;

function curCol() { return COLUMNS[colIdx]; }

function nextCol() {
    recordColEnd();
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

function estimateLines(text, charsPerLine = 52) {
    if (!text) return 1;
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

function renderParagraphBlock(blk) {
    const lineH = 46.8;
    const totalLines = estimateLines(blk.text, 52);
    const estH = Math.ceil(totalLines * lineH + 14);
    const remH = curCol().botY - curY;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, BODY_STYLES);

    if (estH <= remH) {
        const c = curCol();
        doc.currentSpread = c.sp;
        addFrame(c.sp, c.x, curY, COL_W, estH, sb, `Para_${++frameSeq}`);
        curY += estH + 14;
        return;
    }

    // Check if we can thread cleanly across the column break (>= 3 lines here, >= 2 lines next col)
    const linesHere = Math.floor((remH - 6) / lineH);
    if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
        const c1 = curCol();
        doc.currentSpread = c1.sp;
        const h1 = Math.ceil(linesHere * lineH + 4);
        doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x, y: curY, width: COL_W, height: h1 }, sb), c1.sp);
        const node1 = c1.sp.lastChild;
        curY += h1;

        nextCol();
        const c2 = curCol();
        doc.currentSpread = c2.sp;
        const remLines = totalLines - linesHere;
        const h2 = Math.ceil((remLines + 1) * lineH + 14);
        const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const node2 = addFrame(c2.sp, c2.x, curY, COL_W, Math.min(c2.botY - curY, h2), sb2, `ParaCont_${++frameSeq}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
        curY += h2 + 14;
        return;
    }

    nextCol();
    const c = curCol();
    doc.currentSpread = c.sp;
    addFrame(c.sp, c.x, curY, COL_W, Math.min(c.botY - curY, estH), sb, `Para_${++frameSeq}`);
    curY += estH + 14;
}

function renderListBlock(blk) {
    const lineH = 45.8;
    let topNum = 0;
    blk.items.forEach((item, idx) => {
        const isSub = (item.indent || 0) > 0;
        const mechIcons = (!blk.ordered && !isSub) ? getMechanicIconsForText(item.text) : [];
        const hasMechIcon = mechIcons.length > 0 && ICONS[mechIcons[0]];
        const indentPx = isSub ? 38 : (hasMechIcon ? 48 : 0);
        if (blk.ordered && !isSub) topNum++;
        const prefix = (blk.ordered && !isSub) ? `${String(topNum).padStart(2, '0')}. ` : (hasMechIcon ? '' : '◈  ');
        const cpl = Math.max(40, Math.floor(50 * ((COL_W - indentPx) / COL_W)));
        const totalLines = estimateLines(prefix + item.text, cpl);
        const estH = Math.ceil(totalLines * lineH + 10);
        const afterGap = (idx === blk.items.length - 1 ? 16 : 8);

        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered && !isSub) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else if (!hasMechIcon) {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);

        const remH = curCol().botY - curY;
        if (estH <= remH) {
            const c = curCol();
            doc.currentSpread = c.sp;
            if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
            addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, estH, sb, `List_${++frameSeq}`);
            curY += estH + afterGap;
            return;
        }

        // Thread long list items cleanly across column breaks (>= 3 lines here, >= 2 lines next col)
        const linesHere = Math.floor((remH - 6) / lineH);
        if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
            const c1 = curCol();
            doc.currentSpread = c1.sp;
            if (hasMechIcon) addImage(c1.sp, c1.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
            const h1 = Math.ceil(linesHere * lineH + 4);
            doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x + indentPx, y: curY, width: COL_W - indentPx, height: h1 }, sb), c1.sp);
            const node1 = c1.sp.lastChild;
            curY += h1;

            nextCol();
            const c2 = curCol();
            doc.currentSpread = c2.sp;
            const remLines = totalLines - linesHere;
            const h2 = Math.ceil((remLines + 1) * lineH + 12);
            const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            const node2 = addFrame(c2.sp, c2.x + indentPx, curY, COL_W - indentPx, Math.min(c2.botY - curY, h2), sb2, `ListCont_${++frameSeq}`);
            doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
            curY += h2 + afterGap;
            return;
        }

        nextCol();
        const c = curCol();
        doc.currentSpread = c.sp;
        if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
        addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, Math.min(c.botY - curY, estH), sb, `List_${++frameSeq}`);
        curY += estH + afterGap;
    });
}

// Track Col 1's ending Y on each page so full-width tables placed at bottom of Col 2 clear both columns
const pageCol1EndY = {};
function recordColEnd() {
    const c = curCol();
    if (c.col === 1) pageCol1EndY[c.page] = curY;
}

// Flatten child blocks of an Example into discrete renderable atoms so long 1-col examples can split cleanly at column bottom if needed
function flattenExampleAtoms(childBlocks) {
    const atoms = [];
    for (const blk of childBlocks) {
        if (blk.type === 'paragraph') {
            const lines = estimateLines(blk.text, 47);
            atoms.push({ kind: 'para', runs: blk.runs, h: Math.ceil(lines * 40.2 + 14) });
        } else if (blk.type === 'callout') {
            for (const pRuns of (blk.paragraphs || [])) {
                const txt = pRuns.map(r => r.text).join('');
                const lines = estimateLines(txt, 47);
                atoms.push({ kind: 'para', runs: pRuns, h: Math.ceil(lines * 40.2 + 14) });
            }
        } else if (blk.type === 'list') {
            let topNum = 0;
            for (const item of blk.items) {
                const isSub = (item.indent || 0) > 0;
                if (blk.ordered && !isSub) topNum++;
                const prefix = (blk.ordered && !isSub)
                    ? `${String(topNum).padStart(2, '0')}. `
                    : (isSub ? '   ◈  ' : '◈  ');
                const lines = estimateLines(prefix + item.text, 45);
                atoms.push({
                    kind: 'list_item',
                    ordered: blk.ordered && !isSub,
                    prefix,
                    runs: item.runs,
                    h: Math.ceil(lines * 39.6 + 10),
                });
            }
        }
    }
    return atoms;
}

// Draw a 1-Column 3-Sliced Ruggedized Crew Field Datapad Example Box (zero bezel distortion at any height)
function drawSingleDatapadSliceBox(c, boxY, titleText, atomsSlice) {
    doc.currentSpread = c.sp;
    const scaleX = COL_W / bmDpTop.width; // 1030 / 1045
    const topCapH = Math.round(bmDpTop.height * scaleX); // ~104 px
    const botCapH = Math.round(bmDpBot.height * scaleX); // ~84 px
    const safeX = c.x + 72;
    const safeW = COL_W - 144; // 886 px

    const headBlockH = 54;
    const atomsH = atomsSlice.reduce((s, a) => s + a.h, 0) + 12;
    const padInTop = 52;
    const padInBot = 48;
    const totalBoxH = Math.max(topCapH + botCapH + 40, padInTop + headBlockH + atomsH + padInBot);
    const midH = Math.max(10, totalBoxH - topCapH - botCapH);

    // Soft drop shadow carrier behind opaque datapad interior
    const shCarrier = addRect(c.sp, c.x + 14, boxY + 14, COL_W - 28, totalBoxH - 28, colWhite);
    applyDropShadow(shCarrier, colHull, 0.20, 22.0, 10.0, -0.85);

    // Assemble 3-sliced Ruggedized Datapad (1px overlap prevents subpixel seam lines)
    addImage(c.sp, c.x, boxY, COL_W, topCapH, bmDpTop);
    addImage(c.sp, c.x, boxY + topCapH - 1, COL_W, midH + 2, bmDpMid);
    addImage(c.sp, c.x, boxY + topCapH + midH, COL_W, botCapH, bmDpBot);

    // Header Title + Divider inside Datapad Screen
    const upTitle = titleText.toUpperCase();
    let hFs = 24;
    const estHW = upTitle.length * hFs * 0.80;
    if (estHW > safeW) hFs = Math.max(17.5, Math.floor(hFs * (safeW / estHW)));

    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontHeroBold, hFs, colCobalt, 0.02));
    sbH.setParagraphAtts(mkP(0, 0, 1.05));
    sbH.addText(upTitle);
    addFrame(c.sp, safeX, boxY + padInTop, safeW, 38, sbH, `ExH_${++frameSeq}`);
    addRect(c.sp, safeX, boxY + padInTop + 40, safeW, 1.8, colBorder);

    // Populate body atoms
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    atomsSlice.forEach((a, idx) => {
        if (idx > 0) sb.addParagraphBreak();
        const isLast = (idx === atomsSlice.length - 1);
        sb.setParagraphAtts(mkP(0, isLast ? 0 : (a.kind === 'para' ? 12 : 8), 1.34));
        if (a.kind === 'list_item') {
            if (a.ordered) {
                sb.setGlyphAtts(mkG(fontMonoBold, 26, colCobalt));
            } else {
                sb.setGlyphAtts(mkG(fontBodyBold, 28, colOrange));
            }
            sb.addText(a.prefix);
        }
        appendRuns(sb, a.runs, DATAPAD_EX_STYLES);
    });
    addFrame(c.sp, safeX, boxY + padInTop + headBlockH, safeW, atomsH + 14, sb, `ExBody_${++frameSeq}`);
    return totalBoxH;
}

function renderOneColDatapadExample(rawTitle, childBlocks) {
    const baseTitle = /^example\b/i.test(rawTitle.trim()) ? rawTitle.trim() : `Example: ${rawTitle.trim()}`;
    const atoms = flattenExampleAtoms(childBlocks);
    if (!atoms.length) return;

    const fixedChromeH = 52 + 54 + 12 + 48; // padInTop + headBlockH + buffer + padInBot = 166
    const fullH = fixedChromeH + atoms.reduce((s, a) => s + a.h, 0);

    if (curY > curCol().topY + 16) curY += 8;
    const remH = curCol().botY - curY;

    // Case 1: Entire 1-column datapad fits cleanly in the current column
    if (fullH <= remH) {
        const usedH = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms);
        curY += usedH + 22;
        return;
    }

    // Case 2: Long multi-item example (> 1100 px) with substantial space (>= 680 px) remaining in current column -> split cleanly into Part 1 & (Cont.)
    if (fullH > 1100 && atoms.length >= 3 && remH >= 680) {
        let accH = fixedChromeH;
        let splitIdx = 0;
        for (let k = 0; k < atoms.length - 1; k++) {
            if (accH + atoms[k].h <= remH - 12) {
                accH += atoms[k].h;
                splitIdx = k + 1;
            } else {
                break;
            }
        }
        if (splitIdx >= 2 && (atoms.length - splitIdx) >= 1) {
            const used1 = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms.slice(0, splitIdx));
            curY += used1;
            nextCol();
            const used2 = drawSingleDatapadSliceBox(curCol(), curY, `${baseTitle} (Cont.)`, atoms.slice(splitIdx));
            curY += used2 + 22;
            return;
        }
    }

    // Case 3: Move the whole 1-column datapad cleanly to the top of the next column
    nextCol();
    const usedH = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms);
    curY += usedH + 22;
}

// Render a Compact 1-Column Inline Reference Table (`COL_W = 1030 px`) right next to the rules it references!
function renderOneColTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    // Compute smart proportional column widths across COL_W = 1030 px
    let colWidths;
    if (numCols === 4) {
        // e.g. Tier | Die | Hit | Role  OR  Pacing | Round | Budget | Typical Scope
        const c1Max = Math.max(tblBlk.headers[1].length, ...tblBlk.rows.map(r => (r[1] || '').replace(/[*`]/g, '').length));
        const c2Max = Math.max(tblBlk.headers[2].length, ...tblBlk.rows.map(r => (r[2] || '').replace(/[*`]/g, '').length));
        const w0 = 285;
        const w1 = c1Max <= 5 ? 130 : 165;
        const w2 = c2Max <= 5 ? 120 : 145;
        colWidths = [w0, w1, w2, COL_W - w0 - w1 - w2];
    } else if (numCols === 3) {
        colWidths = [290, 260, COL_W - 550];
    } else {
        const eq = Math.floor(COL_W / numCols);
        colWidths = Array(numCols).fill(eq);
        colWidths[numCols - 1] = COL_W - eq * (numCols - 1);
    }

    const headH = 62;
    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const icons = (cIdx === 0) ? getMechanicIconsForText(clean) : [];
            const iconReserve = icons.length ? (icons.length * 32 + 12) : 0;
            const cpl = Math.max(8, Math.floor((colWidths[cIdx] - 28 - iconReserve) / 13.5));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(66, Math.ceil(maxLines * 35.0 + 28));
    });
    const tableH = headH + rowHeights.reduce((a, b) => a + b, 0);

    if (curY > curCol().topY + 12) curY += 8;
    ensureSpace(tableH + 18);
    const c = curCol();
    doc.currentSpread = c.sp;

    const shadowBase = addRect(c.sp, c.x, curY, COL_W, tableH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.16, 18.0, 8.0, -0.85);

    addRect(c.sp, c.x, curY, COL_W, headH, makeLinearGrad(c.x, curY, COL_W, headH, colHull, colCobalt));
    let cx = c.x;
    for (let ci = 0; ci < numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, 22.5, colWhite, 0.04));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        sbH.addText(tblBlk.headers[ci].toUpperCase());
        addFrame(c.sp, cx + 14, curY + 17, colWidths[ci] - 28, 34, sbH, null);
        cx += colWidths[ci];
    }

    let ry = curY + headH;
    tblBlk.rows.forEach((row, rIdx) => {
        const rh = rowHeights[rIdx];
        const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
        addRect(c.sp, c.x, ry, COL_W, rh, bg, colBorder, 1.0);
        cx = c.x;
        for (let ci = 0; ci < numCols; ci++) {
            const rawCell = row[ci] || '';
            const cleanCell = rawCell.replace(/[*`]/g, '');
            const icons = (ci === 0) ? getMechanicIconsForText(cleanCell) : [];
            let padR = 12;
            if (icons.length > 0) {
                const icSz = 28;
                const icGap = 6;
                const totalIcW = icons.length * icSz + (icons.length - 1) * icGap;
                let ix = cx + colWidths[ci] - 12 - totalIcW;
                for (const k of icons) {
                    if (ICONS[k]) addImage(c.sp, ix, ry + 16, icSz, icSz, ICONS[k]);
                    ix += icSz + icGap;
                }
                padR = totalIcW + 18;
            }
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.28));
            appendRuns(sbC, parseCellRuns(rawCell), ONE_COL_TABLE_STYLES);
            addFrame(c.sp, cx + 14, ry + 15, colWidths[ci] - 14 - padR, rh - 20, sbC, `Tbl1C_${++frameSeq}`);
            cx += colWidths[ci];
        }
        ry += rh;
    });

    addRect(c.sp, c.x, curY + headH - 2, COL_W, 3.5, colOrange);
    addRect(c.sp, c.x, curY, COL_W, tableH, null, colCobalt, 2.0);
    curY = ry + 22;
}

// Render End-of-Chapter Full-Width Summary Tables (ONLY used at the end of the chapter, never mid-chapter!)
let inEndSummaryZone = false;
let summaryY = COL_TOP_Y;

function renderEndOfChapterSummaryTable(headingTitle, tblBlk) {
    const numCols = tblBlk.headers.length;
    const colWidths = numCols === 4
        ? [420, 260, 380, CONTENT_W - 420 - 260 - 380]
        : [420, 560, CONTENT_W - 420 - 560];
    const headH = 68;
    const bannerH = headingTitle ? 72 : 0;
    const bannerGap = headingTitle ? 16 : 0;

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const icons = (cIdx === 0) ? getMechanicIconsForText(clean) : [];
            const iconReserve = icons.length ? (icons.length * 38 + 18) : 0;
            const cpl = Math.max(14, Math.floor((colWidths[cIdx] - 40 - iconReserve) / 14.5));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(72, Math.ceil(maxLines * 38.0 + 30));
    });
    const tableH = headH + rowHeights.reduce((a, b) => a + b, 0);
    const totalBlockH = bannerH + bannerGap + tableH;

    let c = curCol();
    if (!inEndSummaryZone) {
        inEndSummaryZone = true;
        // Close out the 2-column prose zone cleanly!
        if (c.col === 2) {
            summaryY = Math.max(pageCol1EndY[c.page] || c.topY, curY) + 34;
        } else {
            summaryY = (curY <= c.topY + 20) ? c.topY : (curY + 34);
        }
    }

    if (summaryY + totalBlockH > c.botY) {
        // Advance to the first column of the NEXT page
        if (c.col === 1) nextCol(); // skip Col 2 of current page
        nextCol(); // Col 1 of next page
        c = curCol();
        summaryY = COL_TOP_Y;
    }

    const pageX = (c.col === 1) ? c.x : (c.x - COL_W - COL_GAP);
    doc.currentSpread = c.sp;

    let y = summaryY;
    if (headingTitle) {
        y += addH2Banner(c.sp, pageX, y, CONTENT_W, headingTitle, `TblH_${++frameSeq}`, bannerH, 32) + bannerGap;
    }

    const shadowBase = addRect(c.sp, pageX, y, CONTENT_W, tableH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.16, 20.0, 10.0, -0.85);

    addRect(c.sp, pageX, y, CONTENT_W, headH, makeLinearGrad(pageX, y, CONTENT_W, headH, colHull, colCobalt));
    let cx = pageX;
    for (let ci = 0; ci < numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, 25, colWhite, 0.05));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        sbH.addText(tblBlk.headers[ci].toUpperCase());
        addFrame(c.sp, cx + 20, y + 19, colWidths[ci] - 40, 38, sbH, null);
        cx += colWidths[ci];
    }

    let ry = y + headH;
    tblBlk.rows.forEach((row, rIdx) => {
        const rh = rowHeights[rIdx];
        const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
        addRect(c.sp, pageX, ry, CONTENT_W, rh, bg, colBorder, 1.0);
        cx = pageX;
        for (let ci = 0; ci < numCols; ci++) {
            const rawCell = row[ci] || '';
            const cleanCell = rawCell.replace(/[*`]/g, '');
            const icons = (ci === 0) ? getMechanicIconsForText(cleanCell) : [];
            let padR = 18;
            if (icons.length > 0) {
                const icSz = 34;
                const icGap = 8;
                const totalIcW = icons.length * icSz + (icons.length - 1) * icGap;
                let ix = cx + colWidths[ci] - 18 - totalIcW;
                for (const k of icons) {
                    if (ICONS[k]) addImage(c.sp, ix, ry + 15, icSz, icSz, ICONS[k]);
                    ix += icSz + icGap;
                }
                padR = totalIcW + 28;
            }
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.30));
            appendRuns(sbC, parseCellRuns(rawCell), TABLE_STYLES);
            addFrame(c.sp, cx + 20, ry + 16, colWidths[ci] - 20 - padR, rh - 22, sbC, `TblC_${++frameSeq}`);
            cx += colWidths[ci];
        }
        ry += rh;
    });

    addRect(c.sp, pageX, y + headH - 2, CONTENT_W, 4.0, colOrange);
    addRect(c.sp, pageX, y, CONTENT_W, tableH, null, colCobalt, 2.0);

    summaryY = ry + 34;
    curY = summaryY;
}

function calcCalloutHeight(blk) {
    const paras = blk.paragraphs || [];
    let totalLines = 0;
    for (const pRuns of paras) {
        totalLines += estimateLines(pRuns.map(r => r.text).join(''), 49);
    }
    const textH = Math.ceil((blk.title ? 44 : 0) + totalLines * 44.0 + Math.max(0, paras.length - 1) * 14 + 16);
    return { textH, boxH: textH + 52 };
}

function renderCalloutBlock(blk) {
    // Specimen L clean light glass callout card with Cobalt left bar (handles multi-paragraph quotes cleanly without bezel stretching)
    const paras = blk.paragraphs || [];
    const { textH, boxH } = calcCalloutHeight(blk);
    const padTop = 26;

    ensureSpace(boxH + 22);
    const c = curCol();
    doc.currentSpread = c.sp;

    const bg = addRect(c.sp, c.x, curY, COL_W, boxH, colCardGlass);
    applyDropShadow(bg, colHull, 0.12, 16.0, 6.0, -0.85);
    addRect(c.sp, c.x, curY, 10, boxH, colCobalt);
    addRect(c.sp, c.x + 10, curY, COL_W - 10, 2.0, colBorder);
    addRect(c.sp, c.x + 10, curY + boxH - 2.0, COL_W - 10, 2.0, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 24, colCobalt, 0.03));
        sb.setParagraphAtts(mkP(0, 10, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 14, 1.35));
        appendRuns(sb, pRuns, CALLOUT_LIGHT_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });
    addFrame(c.sp, c.x + 36, curY + padTop, COL_W - 64, textH, sb, `Callout_${++frameSeq}`);
    curY += boxH + 22;
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 200;
    if (blk.type === 'callout') return calcCalloutHeight(blk).boxH + 24;
    if (blk.type === 'paragraph') {
        // Because long paragraphs and long list items thread across columns (>= 3 lines),
        // we only need space for this short lead-in paragraph + at least 3 lines (160 px) of the next block!
        const lines = estimateLines(blk.text, 52);
        let h = Math.ceil(Math.min(lines, 4) * 46.8 + 24);
        const nextBlk = blocks[startIdx + 1];
        if ((lines <= 3 || blk.text.trim().endsWith(':')) && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const firstLiLines = Math.min(3, estimateLines('◈  ' + nextBlk.items[0].text, 50));
                h = Math.ceil(lines * 46.8 + 24 + firstLiLines * 45.8 + 16);
            } else if (nextBlk.type === 'paragraph') {
                h = Math.ceil(lines * 46.8 + 24 + Math.min(3, estimateLines(nextBlk.text, 52)) * 46.8 + 16);
            }
        }
        return Math.max(h, 180);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        const firstLiLines = Math.min(4, estimateLines('◈  ' + blk.items[0].text, 50));
        return Math.max(Math.ceil(firstLiLines * 45.8 + 24), 180);
    }
    if (blk.type === 'heading') return 260;
    return 200;
}

// 8. Flow All 3 Sections Continuously Across Chapter 1
for (let sIdx = 0; sIdx < AST.sections.length; sIdx++) {
    const sec = AST.sections[sIdx];
    const blocks = sec.blocks;
    for (let i = 0; i < blocks.length; i++) {
        const blk = blocks[i];
        const nextBlk = blocks[i + 1] || null;
        if (blk.type === 'thematic_break') {
            if (curY > curCol().topY + 40 && curY < curCol().botY - 120) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 24;
            }
            continue;
        }
        if (blk.type === 'heading') {
            if (blk.level === 1 && sIdx === 0) continue; // Already in Page 1 Hero Hull Banner
            // End-of-Chapter Summary Tables (ONLY headings starting with "Summary:" followed by a table span both columns at the end!)
            if (/^summary:/i.test(blk.text.trim()) && nextBlk && nextBlk.type === 'table') {
                renderEndOfChapterSummaryTable(blk.text, nextBlk);
                i++;
                continue;
            }
            // Play Examples (H3) render inside a 1-Column 3-Sliced Ruggedized Datapad Box!
            if (blk.level >= 3 && /\bexample\b/i.test(blk.text)) {
                const exBlocks = [];
                let j = i + 1;
                while (j < blocks.length && blocks[j].type !== 'heading' && blocks[j].type !== 'table' && blocks[j].type !== 'thematic_break') {
                    exBlocks.push(blocks[j]);
                    j++;
                }
                if (exBlocks.length > 0) {
                    renderOneColDatapadExample(blk.text, exBlocks);
                    i = j - 1;
                    continue;
                }
            }
            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level <= 2) {
                if (curY > curCol().topY + 20) curY += 16;
                ensureSpace(74 + 18 + Math.max(nextMinH, 240) + 24);
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 74, 34) + 18;
                continue;
            }
            if (blk.level >= 3) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(56 + 14 + nextMinH + 16);
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 56, 26) + 14;
                continue;
            }
        }
        if (blk.type === 'callout') {
            renderCalloutBlock(blk);
            continue;
        }
        if (blk.type === 'paragraph') {
            if (nextBlk && nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const pLines = estimateLines(blk.text, 52);
                if (pLines <= 3 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.8 + 24);
                    const firstLiMinH = Math.ceil(Math.min(3, estimateLines('◈  ' + nextBlk.items[0].text, 50)) * 45.8 + 16);
                    ensureSpace(pH + firstLiMinH);
                }
            }
            renderParagraphBlock(blk);
            continue;
        }
        if (blk.type === 'list') {
            renderListBlock(blk);
            continue;
        }
        if (blk.type === 'table') {
            // Inline body tables render strictly inside 1 column next to the rules they reference!
            renderOneColTable(blk);
            continue;
        }
    }
    console.log(`AFTER_SEC_${sIdx}: colIdx=${colIdx} folio=${curCol().page} y=${Math.round(curY)}`);
}

// Closing Winged Split Corsair Star ornament centered cleanly in remaining space on final page
{
    const c = curCol();
    const remH = c.botY - curY;
    if (remH >= 260) {
        doc.currentSpread = c.sp;
        const pageX = (c.col === 1) ? c.x : (c.x - COL_W - COL_GAP);
        const fullSpan = inEndSummaryZone || (c.col === 1 && curY <= c.topY + 40);
        const ox = fullSpan ? pageX : c.x;
        const ow = fullSpan ? CONTENT_W : COL_W;
        const oy = curY + Math.round((remH - 200) / 2);
        const lineW = Math.min(340, Math.round((ow - 260) / 2));
        const starH = 175;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const cxMid = ox + ow / 2;
        addRect(c.sp, cxMid - starW / 2 - 28 - lineW, oy + 98, lineW, 2.5, colBorder);
        addRect(c.sp, cxMid + starW / 2 + 28, oy + 98, lineW, 2.5, colBorder);
        const stNode = addImage(c.sp, Math.round(cxMid - starW / 2), oy + 10, starW, starH, bmStar);
        applyDropShadow(stNode, colHull, 0.22, 16.0, 6.0, -0.85);
    }
}

// 9. Overflow Audit & Save
let overflowCount = 0;
for (const tf of trackedFrames) {
    try {
        const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
        const st = ov.state.toString();
        if (st !== 'None' && st !== 'Safe') {
            console.log('OVERFLOW_DETECTED:', tf.label, st);
            overflowCount++;
        }
    } catch (e) {}
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

console.log('SESSION_UUID=' + doc.sessionUuid);
const savePath = Application.userDesktopPath + '/01_Core_Mechanics_1798442270.afpub';
doc.saveAs(savePath);
console.log('SAVED=' + savePath);
