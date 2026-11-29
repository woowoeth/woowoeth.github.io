# -*- coding: utf-8 -*-
"""Daily entry: Liu Bei.

Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Anger just took over' (情绪上头) is among the emptiest scenes on the Chinese side, and what hangs there is how to
cool yourself: judgments not things, the view from above, changing your answer mid-sentence. None asks who, besides
you, can stop you once you are past cooling, or says that person has to be chosen on a calm day.

Why he qualifies: founding emperor of Shu Han, with his own biography in Chen Shou's Records of the Three Kingdoms.
The entry story is the retreat through Dangyang; the chapters are the eastern war and the flesh on his thighs.
Nothing is taken from the novel Romance of the Three Kingdoms.
"""

ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Liu Bei",
        "slug": "liu-bei",
        "e": "Late Han · Shu Han · 161–223",
        "w": "People first", "y": 221,
        "d": "Founding emperor of Shu Han, one of the Three Kingdoms. Orphaned young, he sold straw sandals and mats with his mother, "
             "raised a band of local men against the Yellow Turbans, and spent the next twenty years with few troops and no land, "
             "serving in turn under Gongsun Zan, Tao Qian, Cao Cao, Yuan Shao and Liu Biao. In his forties he was still a guest in Jingzhou. "
             "After Red Cliffs he took Jingzhou, Yi province and Hanzhong, proclaimed himself emperor in 221, lost a war against Sun Quan, "
             "and died in 223 aged sixty-three. The histories say he spoke little and never let his face show his feelings.",
        "story":
            "In 208 Cao Cao marched south, Liu Biao died, and his son surrendered. Liu Bei fell back from Fancheng. "
            "Officials and townspeople of Jingzhou followed him until, at Dangyang, he had over a hundred thousand people "
            "and thousands of baggage carts, moving barely ten li a day. Someone urged him to hurry ahead and hold Jiangling. "
            "To do great things, he answered, you must put people first; they have come to me, how can I abandon them? "
            "Cao Cao's cavalry caught them at Changban. Liu Bei fled with a few dozen riders, leaving his wife and children behind.",
        "f": [
            {"n": "Shield the newcomer from the old guard",
             "d": "As Liu Bei grew close to Zhuge Liang, Guan Yu and Zhang Fei grumbled. Liu Bei told them that having Kongming was like a fish having water, and asked them to say no more. They stopped. When you bring someone in, the old hands' resentment is yours to answer.",
             "eg": "You hire an outsider to run a team and the veterans mutter. Speak up for the new person in front of them, once, yourself."},
            {"n": "Hand it over all the way",
             "d": "Dying at Yong'an, he told Zhuge Liang his talent was ten times Cao Pi's; if the heir was worth helping, help him, and if not, take the throne yourself. He ordered his son to serve the chancellor as he would a father.",
             "eg": "When you hand over a role, hand over the authority too, in front of the team. Don't add: you can still come to me."},
            {"n": "Small things, for his son",
             "d": "His last edict to his heir said a man who reaches fifty has not died young, and he was past sixty. Then: do no wrong because it is small, and do not skip a good deed because it is small. Only worth and virtue win people over. Your father's was thin; don't copy him.",
             "eg": "With children, skip the big speeches. Hold the line on the small this-once-won't-matter things, starting with yourself."},
        ],
        "apply": "This week think of one person you brought in, promoted, or recently handed work to. Ask whether you have ever spoken up for them "
                 "when others resented them, and whether you really handed the work over or kept half of it. Fix whichever one you haven't done.",
        "q": [
            "Having him is like a fish having water.",
            "They came to me. How can I abandon them?",
            "Do no wrong because it is small.",
        ],
        "l": ["Zhuge Liang", "Cao Cao", "Liu Bang"],
        "contrast": [
            {"n": "Liu Bang", "why": "Liu Bei claimed descent from the Han imperial house and fought under its banner four centuries after Liu Bang founded it. Both rose from ordinary families on the strength of able men around them. When Liu Bang lost his temper, a kick under the table from Zhang Liang and Chen Ping could turn him round mid-sentence. Liu Bei rarely showed anger at all, yet when he finally did, before the eastern war, no one could turn him. One could be pulled back in a rage; the other was calm until he wasn't, and then nobody could reach him."},
        ],
    },
]

INTROS = {
    "liu-bei":
        "Founding emperor of Shu Han, still a guest in another man's province in his forties. He wept when he saw he had grown soft "
        "from not riding, and late in life went to war in a rage that only one man, already dead, could have stopped",
}

SCENES = [
    ("Anger just took over", "Making a call", [
        ("I'm furious and nobody can talk me down.",
         [("liu-bei", "if-fa-zheng-were-here")]),
    ]),
    ("Middle of my life", "A turn in the road", [
        ("I'm past forty and I haven't built anything.",
         [("liu-bei", "flesh-on-the-thighs")]),
    ]),
    ("They've put me on the shelf", "Nothing's moving", [
        ("I've been a guest here for years and nobody uses my ideas.",
         [("liu-bei", "flesh-on-the-thighs")]),
    ]),
]

ASKS = {
    "liu-bei/if-fa-zheng-were-here": "I'm furious and nobody can talk me down.",
    "liu-bei/flesh-on-the-thighs": "I'm past forty and I haven't built anything.",
}
