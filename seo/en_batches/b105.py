# -*- coding: utf-8 -*-
"""Daily entry: Francis Bacon.

Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch of fourteen was never approved).
'Do I jump in now' and 'I've run out of energy' are among the emptiest scenes, with 11 chapters each.
What hangs under 'Do I jump in now' is about following the crowd, going later and doing it better, or betting
where nothing can be calculated. None says: the same wait can lower the price, or leave less on offer.
What hangs under 'I've run out of energy' is about afternoons, pushing through, rest and stopping in time.
None says: advice everyone calls good may not agree with your own body, and noticing no harm is not permission.

Why he qualifies: English philosopher and statesman, Lord Chancellor, a founder of empiricism; the Essays
(1597, enlarged 1612 and 1625) have been read for four centuries.

Both chapters are from the Essays, checked against the Project Gutenberg text no. 575. Quoted lines keep
Bacon's own wording. The entry story is his 1625 dedication to the Duke of Buckingham.
"""
ENTRIES = [
    {
        "c": "Body and daily life",
        "n": "Francis Bacon",
        "slug": "francis-bacon",
        "e": "England · 1561–1626",
        "w": "Waiting and trying", "y": 1625,
        "d": "Francis Bacon (1561–1626) was an English philosopher and statesman who served as Lord Chancellor. "
             "The Essays were the most widely read of his works in his lifetime: ten essays in 1597, thirty-eight in 1612, "
             "fifty-eight in the final edition of 1625, on judgement in public and private life. He is also counted among "
             "the founders of empiricism; the Novum Organum argues for rising from particular observations to general conclusions. "
             "This entry takes two essays: Of Delays, on what a wait brings, and Of Regiment of Health, on what agrees with you.",
        "story":
            "In 1625 Bacon dedicated the enlarged Essays to the Duke of Buckingham. He wrote that of all his works "
            "they had been most current, for that, as it seems, they come home to men's business and bosoms. "
            "He added that he had enlarged them both in number and weight, so that they are indeed a new work. "
            "He had kept revising them: ten essays at first, a second edition fifteen years later, and the final edition "
            "thirteen years after that, each fuller than the one before.",
        "f": [
            {"n": "The most current work stayed close to daily life",
             "d": "He wrote the Novum Organum and a history of Henry VII, yet he said the essays had been the most current of all his works. His reason was that they come home to men's business and bosoms: delays, health, friendship, anger. What stays near ordinary days gets read again.",
             "eg": "In a summary of what you learned, start with the few things colleagues meet every week, rather than a large framework."},
            {"n": "Revised piece by piece over twenty-eight years",
             "d": "Ten essays in 1597, thirty-eight in 1612, fifty-eight in 1625. He did not treat the first edition as final, but enlarged and rewrote it piece by piece. In the dedication he called the new edition indeed a new work. The most current of his works was the one he kept revising.",
             "eg": "A handbook used for years can be kept alive by changing a few entries each year to match how they were actually used."},
            {"n": "On one subject, he gives both sides",
             "d": "Of Delays begins by saying fortune is like the market, where waiting lowers the price, and then says it is sometimes like the Sibyl's offer, where waiting leaves less. He does not give one rule for every case. He sets out both sides and leaves the reader to tell which one is in front of him.",
             "eg": "When you set a rule for a team, say when to wait and when to move at once, rather than only saying be careful."},
        ],
        "apply": "Next time you meet a piece of advice that sounds true everywhere, such as wait a little or this is the healthy way, "
                 "split it into two sides: where it holds, and where it turns around. Then check which side your own case falls on.",
        "q": [
            "What stays close to daily business gets read again.",
            "The first edition was not the last word; he revised for twenty-eight years.",
            "Before taking advice, ask where it holds and where it turns.",
        ],
        "l": ["Montaigne", "Duan Yongping", "The Yellow Emperor's Inner Classic"],
        "contrast": [
            {"n": "Duan Yongping",
             "why": "Duan Yongping argues for daring to be last: wait until demand is proven, and use the waiting time to prepare. In Of Delays Bacon splits waiting in two: some opportunities get cheaper if you wait, others shrink. One says when waiting can work; the other says first tell which kind of wait you are in."},
        ],
    },
]
INTROS = {
    "francis-bacon":
        "English philosopher and statesman, Lord Chancellor; the Essays were the most widely read of his works. "
        "He says fortune is sometimes like the market, where waiting lowers the price, and sometimes like the Sibyl's offer, which shrinks; "
        "and that the best guide to health is your own observation of what agrees with you",
}
SCENES = [
    ("Do I jump in now", "AI arrived", [
        ("If I wait, what will the wait bring?",
         [("francis-bacon", "stay-a-little")]),
    ]),
    ("I've run out of energy", "Body and energy", [
        ("Everyone says this is good, but it doesn't suit me.",
         [("francis-bacon", "what-agrees")]),
    ]),
]
ASKS = {
    "francis-bacon/stay-a-little": "If I wait, what will the wait bring?",
    "francis-bacon/what-agrees": "Everyone says this is good, but it doesn't suit me.",
}
