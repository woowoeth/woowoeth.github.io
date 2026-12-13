# -*- coding: utf-8 -*-
"""Daily entry: Zhao Kuangyin (Emperor Taizu of Song).
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Too much to do' (做不完) and 'Setting rules' (要立规矩) are among the emptiest scenes.
What hangs there teaches what to cut and how to make rules stick. None says that the hardest piece can be
left for last because it still shields you from something worse, or that punishing someone who earned a lot
sets the price for whoever comes next.
Why he qualifies: founder of the Song dynasty; Annals of Taizu, History of Song, juan 1-3.
The entry story is the morning decision he regretted and the opened palace gates; the chapters are the
snowy night with Zhao Pu and the punishment of Wang Quanbin.
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Zhao Kuangyin",
        "slug": "zhao-kuangyin",
        "e": "Northern Song · 927–976",
        "w": "Proportion", "y": 960,
        "d": "Zhao Kuangyin, Emperor Taizu of Song, was commander of the Later Zhou palace army until his troops "
             "proclaimed him emperor at Chenqiao in 960. He founded the Song dynasty, brought Jinghu, Later Shu, "
             "Southern Han and Southern Tang under it one by one, and took command of the palace armies back from "
             "the veteran generals. He died in 976.",
        "story":
            "One day after court the emperor sat in a side hall, gloomy for a long time. His attendants asked why. "
            "Do you think being the Son of Heaven is easy, he said. This morning, in a moment of haste, I decided "
            "something wrongly, and that is why I am unhappy. When the new palace at Bianjing was finished, he sat in "
            "the main hall, had every gate thrown open, and said: this is like my heart. The slightest crookedness, "
            "and everyone can see it.",
        "f": [
            {"n": "Own the mistake first",
             "d": "Nobody had complained. He sat with it, then said it aloud to the people around him. When the person in charge decides something wrongly, they should be the first to know and the first to say so.",
             "eg": "You signed off a plan at the weekly meeting and found a missing assumption that afternoon. Open the next meeting by saying you decided too fast."},
            {"n": "Haste, not ignorance",
             "d": "He did not blame bad judgement. He blamed the speed of a good mood that morning. People who sit high and whose word is final make their worst calls when a decision feels easy.",
             "eg": "A client praises the team in a meeting and you promise a deadline on the spot. Back at your desk, the schedule cannot hold it."},
            {"n": "Open the gates",
             "d": "He kept the palace gates open so that any crookedness would show. The point was not to display his virtue. It was to leave himself nowhere to hide a small bias.",
             "eg": "Put budgets and the reasons for decisions where the whole team can see them. If you start favouring someone, you will feel it first."},
        ],
        "apply": "Tonight, pick one thing you decided too quickly today. Tomorrow, tell the people it affects that you "
                 "moved too fast and want to look at it again.",
        "q": [
            "When you get it wrong, you should be the first to know.",
            "Most bad calls come from haste, not ignorance.",
            "Open gates leave crookedness nowhere to hide.",
        ],
        "l": ["Liu Xiu", "Li Shimin", "Zhu Yuanzhang"],
        "contrast": [
            {"n": "Zhu Yuanzhang", "why": "Both founded dynasties and both had to deal with the generals who won them. Zhu Yuanzhang used harsh law and great purges, one case after another, dragging in huge numbers of people. Zhao Kuangyin punished the conqueror of Shu without jail or execution, held him down for some years, then told him to his face it had been to set the law and gave his command back. One made people afraid; the other made them see where the line was."},
        ],
    },
]
INTROS = {
    "zhao-kuangyin":
        "The founder of the Song who spent a snowy night grilling meat with his minister to decide which war to "
        "leave for last, and who punished his best general for looting, then explained years later why",
}
SCENES = [
    ("Everything is urgent at once", "Getting it done", [
        ("Should I start with the hardest thing?",
         [("zhao-kuangyin", "the-snowy-night")]),
    ]),
    ("Nobody believes there are consequences", "Leading people", [
        ("He earned a lot and he did wrong. How do I punish him?",
         [("zhao-kuangyin", "for-the-law")]),
    ]),
]
ASKS = {
    "zhao-kuangyin/the-snowy-night": "Should I start with the hardest thing?",
    "zhao-kuangyin/for-the-law": "He earned a lot and he did wrong. How do I punish him?",
}
