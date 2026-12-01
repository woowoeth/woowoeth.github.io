# -*- coding: utf-8 -*-
"""Daily entry: Sun Quan.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Should I go back to school' (要不要接着读书) is among the emptiest scenes on the Chinese side. What hangs there argues
about credentials, deliberate practice and practical learning; none of it says what reading is for once you are already
working, or that the list should be cut to the decision you face tomorrow. The second chapter goes to 'Everyone says
it's great' (全票通过): the advice there is to invert or doubt the consensus; Lu Su instead asks what each adviser stands to lose.
Why he qualifies: founding emperor of Eastern Wu, with his own annals-style biography in Chen Shou's Records of the Three Kingdoms.
The entry story is the day his brother died and Zhang Zhao put him on a horse; the chapters are the reading list and the council before Red Cliffs.
Nothing is taken from the novel Romance of the Three Kingdoms.
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Sun Quan",
        "slug": "sun-quan",
        "e": "Late Han · Eastern Wu · 182–252",
        "w": "Back in the saddle", "y": 208,
        "d": "Founding emperor of Eastern Wu, one of the Three Kingdoms. His father and elder brother won the lands south of the Yangtze; "
             "when his brother died in 200 the whole enterprise passed to him before he was twenty. In 208 he allied with Liu Bei "
             "and turned back Cao Cao at Red Cliffs; later he took Jingzhou, held off Liu Bei's invasion, proclaimed himself emperor in 229 "
             "and died in 252 aged seventy-one. The historian Chen Shou praised his talent for using able men, and noted that he grew "
             "more suspicious with age.",
        "story":
            "In 200 his brother Sun Ce died and left everything to him. Sun Quan could not stop weeping. His brother's chief of staff, "
            "Zhang Zhao, asked him whether this was a time for tears. Rivals were everywhere; to sit mourning by the rules of ritual "
            "was to open the gate and bow the robbers in. Zhang Zhao changed him out of his mourning clothes, helped him onto a horse "
            "and sent him out to review the troops. The family held five commanderies, and many of the men who served it were still "
            "waiting to see which way things went.",
        "f": [
            {"n": "Seat the old guard first",
             "d": "Taking over, he treated Zhang Zhao with the respect due a teacher, made Zhou Yu, Cheng Pu and Lü Fan his commanders, and brought in Lu Su and Zhuge Jin. He kept his brother's people and put each in the right place before thinking about changes.",
             "eg": "Inheriting a team, don't bring your own people in during week one. Find the veteran most willing to argue with you and seat them beside you."},
            {"n": "Tell a strong enemy the truth",
             "d": "In 213 Cao Cao attacked at Ruxu and the armies faced each other for over a month. Sun Quan sailed a light boat into view of Cao's camp. Then he wrote that the spring floods were rising and Cao should leave soon, and added that while Cao lived he could not rest. Sun Quan does not lie to me, Cao said, and withdrew.",
             "eg": "In a negotiation, naming plainly the thing the other side fears most can end it faster than ten arguments."},
            {"n": "Late in life, he stopped hearing the truth",
             "d": "In old age he trusted an inspector, Lü Yi, who applied the law harshly. His heir objected again and again; he did not listen, and his ministers fell silent. When Lü Yi's crimes came out and he was executed, Sun Quan blamed himself and sent an envoy to apologise to his generals and ask what should change.",
             "eg": "Find out you were misled by one report-writer for years? Apologise first to the people who stopped speaking up, then ask what you missed."},
        ],
        "apply": "If you have just inherited something, list three people your predecessor left behind and ask which of them would tell you to your face "
                 "that this is not what you should be doing now. Seat that one closest to you. If you have been in charge a long time, ask "
                 "when someone last openly disagreed with you.",
        "q": [
            "The day you take over, grief has to wait its turn.",
            "Seat the people you inherit before deciding whether to replace them.",
            "The longer you sit, the more you should count who still speaks.",
        ],
        "l": ["Liu Bei", "Cao Cao", "Zhuge Liang"],
        "contrast": [
            {"n": "Liu Bei", "why": "Allies at Red Cliffs, enemies afterwards, each became an emperor. Late in life Liu Bei marched on Wu in a fury and ignored every minister who objected. Facing Cao Cao's fleet with a room urging surrender, Sun Quan listened to the one man who followed him outside. One shut the door in anger; the other left a gap in a room full of one voice."},
        ],
    },
]
INTROS = {
    "sun-quan":
        "Founding emperor of Eastern Wu, who inherited his brother's domain before he was twenty. He told a busy general "
        "he need not become a scholar, only read some history, and when his council urged surrender he listened to the one man "
        "who followed him outside",
}
SCENES = [
    ("Should I go back to school", "Starting out", [
        ("I'm already working. What would reading even do for me?",
         [("sun-quan", "busier-than-me")]),
    ]),
    ("There's never enough time", "Body and energy", [
        ("I'm far too busy to read anything.",
         [("sun-quan", "busier-than-me")]),
    ]),
    ("Everyone says it's great", "Dealing with people", [
        ("The whole room wants me to give in, and I don't buy it.",
         [("sun-quan", "where-would-you-go")]),
    ]),
    ("A decision I can't undo", "Making a call", [
        ("They all say back down, but they'd land on their feet.",
         [("sun-quan", "where-would-you-go")]),
    ]),
]
ASKS = {
    "sun-quan/busier-than-me": "I'm already working. What would reading even do for me?",
    "sun-quan/where-would-you-go": "The whole room wants me to give in, and I don't buy it.",
}
