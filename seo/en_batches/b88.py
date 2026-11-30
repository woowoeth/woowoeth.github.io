# -*- coding: utf-8 -*-
"""Daily entry: Virginia Woolf.

Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'The work at home doesn't count' (家里的活没人算) is the emptiest scene on the Chinese side, and what hangs there
measures the work (the second shift), names its futility (Sisyphus) or teaches how to raise it. None turns to
the person doing the blaming and asks them to count the hours first, or says the hours went into children rather than money.
Her second chapter goes to 'Anger just took over': not how to cool down, but what anger does to the work you make while you carry it.

Why she qualifies: a central modernist novelist (Mrs Dalloway, To the Lighthouse); A Room of One's Own (1929) has been
in print for nearly a century. Quotations are checked against the Hogarth text held by Project Gutenberg Australia.
"""

ENTRIES = [
    {
        "c": "Family and relationships",
        "n": "Virginia Woolf",
        "slug": "woolf",
        "e": "England · 1882–1941",
        "w": "A room of one's own", "y": 1929,
        "d": "English novelist and critic, author of Mrs Dalloway and To the Lighthouse, and one of the central figures of modernist fiction. "
             "In October 1928 she spoke on women and fiction at two women's colleges in Cambridge, and expanded the talks into "
             "A Room of One's Own the next year. Its conclusion is a single opinion: \"a woman must have money and a room of her own "
             "if she is to write fiction.\" The narrator is an invented speaker; the stories are made up, the accounts are not.",
        "story":
            "The narrator says her aunt, Mary Beton, died by a fall from her horse while riding out to take the air in Bombay, "
            "and left her five hundred pounds a year for ever. The news came at about the time women in Britain won the vote. "
            "\"Of the two—the vote and the money—the money, I own, seemed infinitely the more important.\" "
            "Before it she lived on odd jobs: reporting a donkey show or a wedding, addressing envelopes, reading to old ladies, "
            "making artificial flowers, teaching small children the alphabet.",
        "f": [
            {"n": "Shakespeare's sister",
             "d": "She imagines Shakespeare with an equally gifted sister, Judith. He goes to grammar school, then London, then the theatre. She is not sent to school; when she picks up a book, her parents tell her to mend the stockings or mind the stew. Same gift, no chance to try.",
             "eg": "Two children, one in an after-school class and one not. Before saying she isn't interested, ask whether she was ever offered the chance."},
            {"n": "Not half an hour of her own",
             "d": "She quotes Florence Nightingale's complaint that \"women never have an half hour...that they can call their own\". With one shared sitting-room, a woman wrote there or nowhere, always interrupted. So women wrote novels rather than poems or plays, which need more concentration.",
             "eg": "Studying while minding small children? Pick something you can pick up again after ten interruptions, not something that needs whole afternoons."},
            {"n": "What the lock protects",
             "d": "Some will say she makes too much of material things. Read them as symbols if you like, she answers: five hundred a year \"stands for the power to contemplate\", and \"a lock on the door means the power to think for oneself\".",
             "eg": "Give everyone at home a stretch of time nobody may interrupt, even two evenings a week. When the door is shut, it counts."},
        ],
        "apply": "This week, count two things for yourself or for the busiest person in your home: how many uninterrupted half-hours they get, "
                 "and how much money they can spend without accounting to anyone. If both are zero, fight for one first: two evenings a week "
                 "behind a shut door, or a monthly sum that is theirs alone.",
        "q": [
            "Money of your own comes before opinions of your own.",
            "A day in shreds will not hold a long piece of work.",
            "The lock is on the door; what it guards is your thinking.",
        ],
        "l": ["Florence Nightingale", "Simone de Beauvoir", "Ruth Schwartz Cowan"],
        "contrast": [
            {"n": "Simone de Beauvoir", "why": "Both wrote about women held in place by housework and dependence. In The Second Sex, Beauvoir compares housework to the torture of Sisyphus, clean made dirty and dirty made clean, and looks for a way out in work that leaves something behind. Twenty years earlier Woolf left housework itself aside and asked for two things first: money of one's own and a door that locks. One wants out of the house; the other wants a room inside it that is hers."},
        ],
    },
]

INTROS = {
    "woolf":
        "Author of Mrs Dalloway and To the Lighthouse, a central figure of modernist fiction. Speaking to women students in Cambridge, "
        "she reduced her argument to one opinion: to write fiction, a woman needs money and a room of her own",
}

SCENES = [
    ("The work at home doesn't count", "At home", [
        ("Years of work, and not a penny of my own.",
         [("woolf", "thirteen-children")]),
        ("My mother worked her whole life. Why is there nothing saved?",
         [("woolf", "thirteen-children")]),
    ]),
    ("Anger just took over", "Making a call", [
        ("Everything I made while angry came out crooked.",
         [("woolf", "write-in-a-rage")]),
    ]),
]

ASKS = {
    "woolf/thirteen-children": "Years of work, and not a penny of my own.",
    "woolf/write-in-a-rage": "Everything I made while angry came out crooked.",
}
