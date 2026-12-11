# -*- coding: utf-8 -*-
"""Daily entry: Xie An.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Someone is being unreasonable' (遇上不讲理) and 'I've been tense for a long time' (长期紧绷)
are among the emptiest scenes (11 pieces each). What hangs there teaches how to reason, push back or relax.
None says that a trap laid in private loses half its force once you name it politely in public, or that
calm shown for others is a job that needs a threshold where it can be put down.
Why he qualifies: biography in the Book of Jin (juan 79); chief minister of the Eastern Jin who checked Huan Wen's
usurpation and directed the defence at the Battle of the Fei River (383).
The entry story is his late coming-out from the Eastern Hills; the chapters are Huan Wen's banquet and the Fei River.
"""
ENTRIES = [
    {
        "c": "Reading people",
        "n": "Xie An",
        "slug": "xie-an",
        "e": "Eastern Jin · 320–385",
        "w": "Composure", "y": 383,
        "d": "Xie An was a chief minister of the Eastern Jin. For years he refused office and lived in the Eastern Hills at "
             "Kuaiji, coming out only in his forties. With Wang Tanzhi he blocked the warlord Huan Wen's attempt on the "
             "throne, and when Fu Jian of Former Qin came south with an army said to be a million strong, he held the "
             "capital and directed the generals who won at the Fei River in 383.",
        "story":
            "Xie An turned down summons to office for years and lived quietly in the Eastern Hills. Only after his "
            "brother Xie Wan was dismissed did he think of serving, and by then he was over forty. When he set out from "
            "Xinting to join Huan Wen's staff, the court came to see him off. The censor Gao Song teased him: people used "
            "to say, if Anshi won't come out, what will become of the people? Now what will the people make of you? "
            "Xie An looked deeply ashamed.",
        "f": [
            {"n": "He came out when no one else was left",
             "d": "The history records only the order of events. While his brother held office, Xie An stayed in the hills. When his brother was dismissed and the family had no one at court, he began to think of serving. The question that year was not whether he wanted to, but whether he was needed.",
             "eg": "You turned down the management role for years because someone else carried it. When that person leaves, the question changes."},
            {"n": "A reputation is a debt",
             "d": "Gao Song's joke stung, and Xie An did not answer back. He was ashamed. A name others built for you while you stayed out is a loan. Once you come out, you repay it in work. Owning the debt helps more than arguing.",
             "eg": "Everyone said you were the one who should lead the project. Now you lead it, and the praise has turned into a list of expectations."},
            {"n": "Watch who someone enjoys life with",
             "d": "Before he came out, Emperor Jianwen, then chief minister, judged that a man who shares his pleasures with others cannot avoid sharing their troubles, so a summons would bring him. How someone enjoys company tells you whether they turn up when it is hard.",
             "eg": "The colleague who organises every team outing is often the first to stay late on the night a launch goes wrong."},
        ],
        "apply": "Take something you have put off for years: a promotion, a successor's role, going out on your own. Write "
                 "down who steps in if not you, and whether they can carry it. Then decide whether you can keep saying no.",
        "q": [
            "A name built while you stayed out is repaid in work.",
            "Whoever shares the pleasure cannot dodge the trouble.",
            "Whether to come out depends on whether you are needed now.",
        ],
        "l": ["Lin Xiangru", "Guo Ziyi", "Zhuge Liang"],
        "contrast": [
            {"n": "Lin Xiangru", "why": "Both sat through a meeting set up against them. At Mianchi, Lin Xiangru pushed: within five paces, he said, he could splash the King of Qin with his own blood, and the king did not dare move. At Xinting, Xie An smiled, named the men behind the wall and left Huan Wen a way down. One made the other side afraid to strike; the other made it embarrassing to."},
        ],
    },
]
INTROS = {
    "xie-an":
        "The Eastern Jin minister who sat down at a banquet meant to kill him and politely named the soldiers behind "
        "the wall, and who kept playing weiqi when news of a great victory arrived",
}
SCENES = [
    ("Someone is being unreasonable", "Dealing with people", [
        ("He has set a trap in private. Do I call it out?",
         [("xie-an", "the-men-behind-the-wall")]),
    ]),
    ("I've been tense for a long time", "Body and energy", [
        ("I hold it together in front of everyone. Nobody knows how tight I am.",
         [("xie-an", "the-broken-clog")]),
    ]),
]
ASKS = {
    "xie-an/the-men-behind-the-wall": "He has set a trap in private. Do I call it out?",
    "xie-an/the-broken-clog": "I hold it together in front of everyone. Nobody knows how tight I am.",
}
