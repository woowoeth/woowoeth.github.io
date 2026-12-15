# -*- coding: utf-8 -*-
"""Daily entry: Kou Zhun.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Should I compromise' (该不该妥协) and 'They've started watching me' (被猜忌) are among the
emptiest scenes. What hangs there is whether to give way at all, and how to prove yourself. None says: when the
big ask is gone, draw the line for your own side; and a success that rested on someone else's risk becomes a
handle once you wear it.
Why he qualifies: chief minister under Emperor Zhenzong of the Song, with a full biography in the History of
Song (juan 281); the man behind the Chanyuan campaign of 1004.
Entry story, chapters and quotations all from that biography (Wikisource punctuated text); our own renderings.
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Kou Zhun",
        "slug": "kou-zhun",
        "e": "Northern Song · 961–1023",
        "w": "The line", "y": 1004,
        "d": "Kou Zhun passed the palace examination at nineteen and became chief minister under Emperor Zhenzong of "
             "the Song. When the Khitan invaded in 1004, he pushed the emperor to lead the army in person at Chanyuan, "
             "which led to the treaty of the following year. He was blunt: once, when Emperor Taizong rose in anger, "
             "Kou held his sleeve until he sat back down and the matter was settled, and Taizong compared him to Wei "
             "Zheng. The same bluntness brought him down several times; he ended his life in exile in the far south.",
        "story":
            "Zhang Yong, serving in Chengdu, heard that Kou Zhun had become chief minister and told his staff: "
            "remarkable talent, a pity about the learning. Years later, when Kou was out of office, Zhang passed "
            "through and Kou laid on a lavish dinner. Seeing him off outside the city, Kou asked what advice he had. "
            "Zhang said slowly: you must read the Biography of Huo Guang. Kou did not follow. At home he found it and "
            "read until he reached the phrase 'unlearned and without method'. He laughed: that is Zhang talking about me.",
        "f": [
            {"n": "Criticism often comes sideways",
             "d": "Zhang never told him outright that his learning was thin. He gave him the name of a text. Said plainly, it might not have got through to a chief minister; given as a title, Kou had to go and find it, and then the reading was his own.",
             "eg": "A senior colleague does not say what you got wrong, only suggests you read an old project post-mortem. Your mistake is probably in it."},
            {"n": "If you did not follow, go and look",
             "d": "Kou did not pretend to understand, and he did not treat it as a polite farewell line. He went home, found the biography, and read it to the end of the passage. A cryptic sentence someone leaves you is worth an evening.",
             "eg": "The interviewer ends with 'you might look at our last annual report'. Actually read it, and you will see where you sounded thin."},
            {"n": "Be able to laugh when it lands",
             "d": "Reaching 'unlearned and without method', he laughed and said it was about him. Hit on a weak spot, he did not argue or hold a grudge. Being able to laugh is what lets the next piece of advice in.",
             "eg": "A colleague covers your proposal in comments. Start your reply with 'you are right about these', then argue the rest."},
        ],
        "apply": "Next time someone leaves you a sentence without explanation, a book, a name or an old file, look it up "
                 "that same day, and when you are done ask yourself one thing: which part of me were they talking about?",
        "q": [
            "Advice that is not spelled out has to be looked up.",
            "Do not let a line you did not understand pass as politeness.",
            "If you can laugh when it lands, it got through.",
        ],
        "l": ["Wei Zheng", "Fan Zhongyan", "Zhang Liang"],
        "contrast": [
            {"n": "Zhang Liang", "why": "Both did something that saved their dynasty, and afterwards behaved in opposite ways. Offered his pick of thirty thousand households, Zhang Liang asked only for the small town where he had first met the emperor, and later said he wanted to leave worldly affairs. Kou Zhun was rather proud of Chanyuan, and one word from a rival, 'gamble', was enough to cool the emperor on him. One made his credit small; the other wore it."},
        ],
    },
]
INTROS = {
    "kou-zhun":
        "The Song chief minister behind the Chanyuan campaign of 1004, who told his own envoy he would lose his head "
        "for conceding a coin over three hundred thousand, and who fell after a rival called the victory a gamble",
}
SCENES = [
    ("It turned into a fight", "Making a call", [
        ("I've lost the big ask. How hard do I hold the rest?",
         [("kou-zhun", "three-hundred-thousand")]),
    ]),
    ("They've started watching me", "Dealing with people", [
        ("It worked, and now they say I gambled with them.",
         [("kou-zhun", "the-last-stake")]),
    ]),
]
ASKS = {
    "kou-zhun/three-hundred-thousand": "I've lost the big ask. How hard do I hold the rest?",
    "kou-zhun/the-last-stake": "It worked, and now they say I gambled with them.",
}
