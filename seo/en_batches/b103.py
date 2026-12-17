# -*- coding: utf-8 -*-
"""Daily entry: Sima Guang.

Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Should I buy this' is among the emptiest scenes. What hangs there asks whether
you are buying to be seen, whether you understand the thing, and whether the price is high. None asks
whether the household could step back down if the income stopped, or whether children copy the spending
a success made look harmless.
Why he qualifies: chancellor of the Northern Song; biography in the History of Song; editor of the
Comprehensive Mirror. This entry does not retell that book. Entry story and both chapters are from
his letter to his son, checked against the Guwen guanzhi text on Wikisource.
"""
ENTRIES = [
    {
        "c": "Money and risk",
        "n": "Sima Guang",
        "slug": "sima-guang",
        "e": "Northern Song · 1019–1086",
        "w": "The way back", "y": 1084,
        "d": "Sima Guang (1019–1086), courtesy name Junshi, was a chancellor of the Northern Song, with a biography "
             "in the History of Song. For nineteen years he directed the Comprehensive Mirror; that book has its "
             "own entry here, on talent and virtue and on what a history should keep. This one leaves the book "
             "alone. It takes the letter he wrote to his son Sima Kang: a standard, once raised, is hard to step "
             "back down from, and spending that merit has covered becomes the next generation's ordinary day.",
        "story":
            "At twenty he passed the jinshi examination. At the banquet for the new graduates everyone wore the "
            "flowers; he did not. A classmate said the flowers were the emperor's gift and could not be refused, "
            "so he put on one. Years later, writing to his son, he set that evening first: clothes were for "
            "keeping off the cold, food for filling the stomach. He would not dress in deliberate rags to buy a "
            "name for austerity. He was only following his own bent.",
        "f": [
            {"n": "One flower, not the whole table",
             "d": "He left the flower off not to show the room how plain he was. When they invoked the emperor's gift he put on a single flower, took the part he could not refuse, and did not take the rest of the display with it.",
             "eg": "Accept the one obligatory toast at a client dinner, and skip the round of bottles that is only custom."},
            {"n": "A gift and a fashion are different pressures",
             "d": "The emperor's flower was one concrete gift he could not decline. Everyone wearing flowers was fashion. He bent for the first, once, and by one flower. He did not follow the second.",
             "eg": "Wear the badge the office requires on the day of the visit. Do not rebuild your wardrobe because the office wears it."},
            {"n": "Austerity can be a sign too",
             "d": "He adds that he would not dress in dirt and rags to purchase a reputation. Living plainly, if it is done for an audience, is the same fault as living high. Only the sign has changed.",
             "eg": "Refusing every shared lunch so people will notice you are frugal is still spending attention on being seen."},
        ],
        "apply": "Next time you want to refuse a cost everyone around you is paying, split it in two: the part you "
                 "cannot decline, and the part that exists only because everyone does it. Take the smallest share "
                 "of the first. Leave the rest, and do not dress the refusal up as a display.",
        "q": [
            "Take the smallest share of what you cannot refuse.",
            "Do not follow the spending, or perform the poverty.",
            "A gift you cannot decline is not the same as a fashion.",
        ],
        "l": ["Thorstein Veblen", "Kou Zhun", "Henry David Thoreau", "The Comprehensive Mirror"],
        "contrast": [
            {"n": "Thorstein Veblen",
             "why": "Veblen asks whether you would still buy the thing if nobody could see it: the test is other people's eyes. Sima Guang asks whether the household could step back down if the income stopped: the test is the floor under your own house. One measures the gaze, the other the way back."},
        ],
    },
]
INTROS = {
    "sima-guang":
        "Northern Song chancellor who edited the Comprehensive Mirror, writing to his son that a household "
        "steps up easily and almost never steps back down, and that children copy the spending a success made look harmless",
}
SCENES = [
    ("Should I buy this", "Money", [
        ("I can pay today. Could we step back down?",
         [("sima-guang", "step-down")]),
        ("My child will treat this spending as normal.",
         [("sima-guang", "what-they-copy")]),
    ]),
    ("I want to change a habit", "Body and energy", [
        ("I moved up a notch and can't step back.",
         [("sima-guang", "step-down")]),
    ]),
]
ASKS = {
    "sima-guang/step-down": "I can pay today. Could we step back down?",
    "sima-guang/what-they-copy": "My child will treat this spending as normal.",
}
