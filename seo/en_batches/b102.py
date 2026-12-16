# -*- coding: utf-8 -*-
"""Daily entry: John Stuart Mill.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Straight A's, then no more grades' (一路优秀，突然没了标准) and 'All this effort and
nothing has changed' (努力也没用) are among the emptiest scenes. What hangs there is about having no
scoreboard and accepting what you cannot control. None says: a goal placed far enough away spares you from
asking whether arriving would make you glad; and the feeling does not come back by thinking, something has
to touch it.
Why he qualifies: author of On Liberty (1859) and Utilitarianism, one of the founding figures of liberal
political thought and of classical economics' later form; Member of Parliament for Westminster, 1865-68.
Entry story and both chapters from his Autobiography (1873), checked against Project Gutenberg eBook 10378.
"""
ENTRIES = [
    {
        "c": "Reading people",
        "n": "John Stuart Mill",
        "slug": "mill",
        "e": "England · 1806–1873",
        "w": "Owning it", "y": 1859,
        "d": "John Stuart Mill was born in London in 1806 and educated entirely by his father, James Mill; by his own "
             "account he began Greek at three. He worked at the East India Company for thirty-five years and wrote "
             "On Liberty, Utilitarianism and the Principles of Political Economy. Elected to Parliament in 1865, he "
             "moved to give women the vote on the same terms as men. At twenty, the model pupil found he no longer "
             "wanted anything, and his Autobiography describes that winter in detail.",
        "story":
            "In 1865 some electors asked Mill to stand for Westminster. He refused to spend money or canvass. About a "
            "week before nomination he went to a meeting made up mostly of working men. An opponent had printed a "
            "line from an old pamphlet of his on a placard: the working classes, though ashamed of lying, are yet "
            "generally liars. Was this his? He answered at once, \"I did.\" The hall broke into applause.",
        "f": [
            {"n": "They were waiting for you to dodge",
             "d": "Mill's own reading: working people were used to evasion from anyone asking for their votes. A man who owned something unwelcome without hedging was, they concluded, a man they could trust. The plain admission weighed more than the sentence itself.",
             "eg": "A client points to an error in last year's quote. Start with 'we got that wrong', then say how you will fix it."},
            {"n": "Say first what you will not answer",
             "d": "He announced from the start that he would take no questions on his religious opinions, and answered everything else plainly. Drawing the line in advance meant the rest could be answered directly, and nobody thought he was hiding.",
             "eg": "At a staff Q&A, say up front that individual pay is not for this room, then answer the rest on the spot."},
            {"n": "Own it, and they will hear their faults",
             "d": "The first working man to speak afterwards, George Odger, said the working classes had no wish to be spared their faults: they wanted friends, not flatterers. Having owned his words, Mill had earned the right to keep talking.",
             "eg": "In a team review, own your part of the failure first; then your point about someone else's part will land."},
        ],
        "apply": "Next time someone quotes back to you something harsh you once said, skip the context for the first "
                 "sentence. Say 'yes, I said that', then explain why, and whether you still think it.",
        "q": [
            "When people expect you to dodge, not dodging is the answer.",
            "Name what you will not answer, and the rest comes easily.",
            "Own the harsh line, and you may point out theirs.",
        ],
        "l": ["Wei Zheng", "Shang Yang", "John Locke"],
        "contrast": [
            {"n": "Shang Yang", "why": "Both faced people who did not believe them. Shang Yang set up a log at the city gate, promised a reward for moving it, and paid in full: trust bought by keeping a promise. Mill was handed his own harsh sentence in public and owned it at once: trust earned by not dodging. One gave, the other admitted."},
        ],
    },
]
INTROS = {
    "mill":
        "The English philosopher of On Liberty, raised by his father as a model pupil, who at twenty asked whether "
        "achieving every goal would make him happy and heard himself answer no",
}
SCENES = [
    ("Straight A's, then no more grades", "Starting out", [
        ("If it all came true tomorrow, I don't think I'd be glad.",
         [("mill", "all-realized")]),
    ]),
    ("I'm at the bottom", "How you're doing", [
        ("The harder I try to think my way out, the flatter I feel.",
         [("mill", "stock-or-stone")]),
    ]),
]
ASKS = {
    "mill/all-realized": "If it all came true tomorrow, I don't think I'd be glad.",
    "mill/stock-or-stone": "The harder I try to think my way out, the flatter I feel.",
}
