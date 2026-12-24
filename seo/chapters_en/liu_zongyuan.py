# -*- coding: utf-8 -*-
"""Liu Zongyuan — deep reading chapters (English).

Both chapters draw on his short allegorical biographies, checked against the
Wikisource texts of Complete Tang Prose (Quan Tang Wen), vol. 592:
"Biography of the Fuban" (Fuban zhuan) and "Biography of Camel Guo, the Tree
Planter" (Zhongshu Guo Tuotuo zhuan).
"""

PARENT = {
    "name": "Liu Zongyuan",
    "slug": "liu-zongyuan",
    "blurb": "Deep reading",
    "items": [
        {"k": "the-little-bug", "n": "Heavier by the step, still picking up",
         "w": "Half the weight crushing you is what you kept picking up",
         "line": "A tiny insect piles every object it meets onto its own back until it collapses; freed by a passer-by, it starts picking up again",
         "ready": True},
        {"k": "planting-trees", "n": "Plant it, then stop shaking the trunk",
         "w": "Anxious checking ruins what it means to protect",
         "line": "A hunchbacked tree planter in Chang'an says plant with care, then walk away; others kill their trees by scratching the bark to check",
         "ready": True},
    ],
}

CHAPTERS = [
    {
        "k": "the-little-bug", "n": "Heavier by the step, still picking up",
        "w": "Half the weight crushing you is what you kept picking up",
        "src": "Liu Zongyuan, Biography of the Fuban",
        "dek": "Why exhaustion never makes you put things down. How a tiny insect keeps piling more onto its back even after collapsing.",
        "story": "Liu Zongyuan wrote of a tiny insect called the fuban. Whenever it crawls past an object, it grabs it and heaves it onto its back. ==The load grows heavier, yet even in exhaustion it will not stop==. Because its back is rough, nothing slides off, until at last it collapses and cannot rise. A passer-by sometimes takes pity and clears its back; the moment it can crawl again, it starts picking things up just as before. It also loves climbing high, straining until it falls to its death. Liu then turns to people greedy for goods, rank, and salary, and says that in mind they are this little insect.",
        "f": [
            {"n": "Most of the load was picked up along the way",
             "d": "Nothing was forced onto the insect; it grabbed whatever it met on the road. Liu's target is people who cannot pass up goods, rank, or salary. Each gain looks like one more thing owned, but on the rough back nothing slides off, and the pile grows until it brings the insect down.",
             "eg": "List the ten obligations draining you this month and separate what is truly yours from what you picked up simply because you walked past it."},
            {"n": "Clearing the back does not cure the habit",
             "d": "The chilling turn comes after the collapse. Even when someone kindly removes the entire burden, the insect resumes collecting the moment it can move. Liu writes that such people, dismissed or banished after a fall, do not repent once they can rise again. An outside blow clears the back only for a while.",
             "eg": "Think back to the last time you burned out and cut back. Find the exact moment you started saying yes again instead of blaming the workload."},
            {"n": "Overloaded, yet still climbing higher",
             "d": "The insect also loves climbing high and strains until it falls to its death. Its human counterpart, Liu says, thinks daily of raising his rank and salary, grows greedier, draws near a fatal fall, and sees earlier deaths without taking warning.",
             "eg": "During an overloaded stretch, make a hard rule: nothing new goes onto your back unless two existing commitments come off it first."},
        ],
        "apply": "Where you are: You feel close to breaking under everything you carry, and on a closer look, much of it is what you could not bring yourself to refuse or let go.\nAsk first: Of what is on my back now, what could I not avoid, and what did I take on because I wanted a little more? If someone cleared it all today, would I pick it up again tomorrow?\nWhere it goes wrong: Treating this as an excuse to drop your core responsibilities. The bug's folly is grabbing indiscriminately, not carrying anything at all.",
        "q": [
            "The heavier its back grows, the less it stops.",
            "Freed by pity, it crawls on and grabs as before.",
            "Tall in body and human in name, with an insect's mind.",
        ],
    },
    {
        "k": "planting-trees", "n": "Plant it, then stop shaking the trunk",
        "w": "Anxious checking ruins what it means to protect",
        "src": "Liu Zongyuan, Biography of Camel Guo, the Tree Planter",
        "dek": "Why watching closer makes the work worse. How Camel Guo kept every tree alive while anxious planters killed theirs.",
        "story": "West of Chang'an lived a hunchbacked planter called Camel Guo, sought after by rich estates and orchard owners alike. Every tree he planted lived, grew tall, and bore fruit early. Asked for his secret, he said he only followed the tree's own nature: spread the roots, level the mound, keep the old soil, pack it firm. ==Once planted, do not touch it or fret over it; walk away and do not look back==. Others did the opposite: out of anxious care they inspected morning and night, scratched the bark to test for life, and shook the trunk to check the roots, killing what they tried to guard.",
        "f": [
            {"n": "Put the care into the planting, not the hovering",
             "d": "Camel Guo was not negligent; he put all his precision into the four opening steps—roots, soil, mound, and firmness. Only after getting the setup right did he step back. Many managers invert this: they hand off vague work, then hover every hour once it starts.",
             "eg": "Before delegating a task, settle the goal, boundaries, and resources in one clear pass; then agree on check-in points and stay out of the way in between."},
            {"n": "Scratching the bark is anxiety, not care",
             "d": "The failing planters loved their trees too eagerly and worried too constantly. Checking at dawn, stroking at dusk, scratching bark, and shaking trunks tore the young roots loose. Every unscheduled status check feels like diligence to the manager, but pulls the builder out of deep work.",
             "eg": "Before sending an urgent message to ask how a task is going, ask whether you are helping the tree grow or shaking the trunk to calm your own nerves."},
            {"n": "Answering inspections leaves no time to work",
             "d": "Asked whether this applied to governing, Guo pointed to local officials who beat drums morning and night to urge farmers to plough, weave, and raise children. Common people had to drop their meals just to greet the inspectors, leaving no time to actually live or produce.",
             "eg": "Count the hours your team spends each week on status reports, sync meetings, and ad-hoc pings; cut the non-decision check-ins in half and watch output."},
        ],
        "apply": "Where you are: Your team is capable and you watch closely, yet work slows down and comes back lifeless.\nAsk first: Did I set the roots and soil properly at the start, or am I shaking the trunk every day to quiet my own worry?\nWhere it goes wrong: Reading 'leave it as if abandoned' as an excuse for lazy delegation. Guo could walk away only because he planted with full care first.",
        "q": [
            "Follow a tree's heaven, and let its nature unfold.",
            "Plant it like a child; leave it as if abandoned.",
            "Called love, it harms; called worry, it becomes an enemy.",
        ],
    },
]
