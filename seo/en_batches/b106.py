# -*- coding: utf-8 -*-
"""Daily entry: Liu Zongyuan.

Alternates back to the Chinese tradition after Francis Bacon (12-22), filling two
of the emptiest scenes on the site ('I can't carry it anymore' and 'Nothing ships',
6 questions each on the Chinese side) and strengthening the smallest category
('Body and daily life', 20 entries).

What hangs under 'I can't carry it anymore' is about enduring unavoidable burdens.
None asks whether half the weight crushing you is what you kept picking up yourself.
What hangs under 'Nothing ships' is about standards, accountability, and delegation.
None diagnoses anxious micromanagement—the care that ruins what it tries to guard.

Both chapters are verified against Wikisource Complete Tang Prose (Quan Tang Wen),
vol. 592; the entry story is verified against Han Yu's Epitaph for Liu Zongyuan
(Quan Tang Wen, vol. 563).
"""
ENTRIES = [
    {
        "c": "Body and daily life",
        "n": "Liu Zongyuan",
        "slug": "liu-zongyuan",
        "e": "Tang dynasty · 773–819",
        "w": "Letting grow and letting go",
        "y": 805,
        "d": "Liu Zongyuan (773–819) was a Tang-dynasty writer, thinker, and official, "
             "counted among the Eight Masters of the Tang and Song. Exiled after the failed "
             "reform of 805, he spent his last fourteen years in remote southern prefectures "
             "and turned ordinary sights into razor-sharp essays and fables. This entry takes "
             "two short biographies: the Fuban, on the habit of piling on weight until you collapse, "
             "and Camel Guo, on the anxious care that ruins what it tries to grow.",
        "story":
            "In 805, at thirty-three, Liu Zongyuan was demoted to Yongzhou after a brief court "
            "reform collapsed, and stayed there ten years. Recalled to the capital in 815, he was "
            "sent even farther south as prefect of Liuzhou. Rather than giving up, he asked whether "
            "a remote post was not still a place to govern. Local custom allowed poor families to "
            "pawn their children for loans and lose them into bondage if unpaid. He devised a rule "
            "crediting their labour toward the debt; within a year, nearly a thousand people went free.",
        "f": [
            {"n": "Do the real work where you are placed",
             "d": "Demoted twice to the empire's southern edge, he did not spend his term sulking for a recall. In Liuzhou he studied local custom and fixed one concrete harm—debt bondage—with a practical wage-credit rule that freed nearly a thousand people in a year.",
             "eg": "When handed a smaller or less prestigious post than you wanted, find the one concrete bottleneck hurting the people there and fix it cleanly."},
            {"n": "Small creatures reveal large habits",
             "d": "His sharpest essays are only a few hundred characters long: a tiny bug that grabs everything in its path, a hunchbacked tree planter outside Chang'an. By stripping away grand slogans, he makes self-inflicted habits impossible to hide behind excuses.",
             "eg": "When explaining a recurring team dysfunction, describe one concrete episode everyone recognizes rather than lecturing in abstract management terms."},
            {"n": "Know when to release and when to stop",
             "d": "Across both biographies runs the same discipline of restraint: stop piling new burdens onto an already strained back, and stop shaking the trunk once a tree is properly planted. Knowing where to hold back is half of getting anything to last.",
             "eg": "Review your week for two opposite leaks: one extra task you should stop picking up, and one delegated task you should stop interrupting."},
        ],
        "apply": "Next time you feel either crushed by your own workload or frustrated by a team you watch closely, "
                 "check whether the trouble comes from not stopping—grabbing one more thing you passed, or shaking a tree you already planted.",
        "q": [
            "Even a remote post is a place to do real work.",
            "Restraint is knowing what not to pick up and what not to touch.",
            "Put care into the setup, then leave room for things to grow.",
        ],
        "l": ["Cao Can", "Tao Yuanming", "Henry David Thoreau"],
        "contrast": [
            {"n": "Cao Can",
             "why": "Cao Can left prisons and markets undisturbed to avoid upsetting a working macro order. Liu Zongyuan's Camel Guo diagnoses a closer, more personal impulse: hovering, checking, and interrupting out of anxious care until you ruin what you meant to protect."},
        ],
    },
]
INTROS = {
    "liu-zongyuan":
        "Tang-dynasty writer and official exiled for fourteen years, counted among the Eight Masters of the Tang and Song. "
        "Through a tiny bug that keeps piling weight onto its back and a hunchbacked tree planter who walks away once the roots are set, "
        "he exposes both compulsive over-carrying and anxious micromanagement",
}
SCENES = [
    ("I can't carry it anymore", "A turn in the road", [
        ("Why do I keep piling more on when I am already exhausted?",
         [("liu-zongyuan", "the-little-bug")]),
    ]),
    ("Nothing ships", "Leading people", [
        ("I check in constantly, so why is the work getting worse?",
         [("liu-zongyuan", "planting-trees")]),
    ]),
]
ASKS = {
    "liu-zongyuan/the-little-bug": "Why do I keep piling more on when I am already exhausted?",
    "liu-zongyuan/planting-trees": "I check in constantly, so why is the work getting worse?",
}
