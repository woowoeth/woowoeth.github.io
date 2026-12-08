# -*- coding: utf-8 -*-
"""Daily entry: Bertrand Russell.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Days filled up by tools' (日子被工具占满) is the emptiest scene on the Chinese side (10 pieces). What hangs there
(Illich, Postman, Newport, Carse, Simon) explains how tools take your time. None says that where saved time goes is
a choice people make, and that we chose overwork because idleness feels shameful.
Why he qualifies: a founder of analytic philosophy, co-author of Principia Mathematica, Nobel Prize in Literature 1950.
The entry story is his own reversal on the work ethic; the chapters are the pin factory and passive leisure.
English scenes: the first chapter hangs on "I don't want to race but I'm scared to stop", the second on
"Too busy to have a life".
"""
ENTRIES = [
    {
        "c": "How the world works",
        "n": "Bertrand Russell",
        "slug": "russell",
        "e": "Britain · 1872–1970",
        "w": "Leisure", "y": 1932,
        "d": "British mathematician and logician, one of the founders of analytic philosophy. In 1901 he found the paradox "
             "that bears his name and shook the foundations of mathematics; with Alfred North Whitehead he wrote the three "
             "volumes of Principia Mathematica (1910–13). He won the Nobel Prize in Literature in 1950. In 1932 he argued "
             "that where the time saved by machines goes is a choice, and that we chose overwork.",
        "story":
            "Russell was brought up on the saying \"Satan finds some mischief for idle hands to do.\" He had been, he said, "
            "a virtuous child who believed what he was told, and his conscience kept him working hard for the rest of his "
            "life. At sixty he wrote that, although his conscience still governed what he did, his opinions had gone "
            "through a revolution. There was far too much work done in the world, and the belief that work is virtuous "
            "had done immense harm.",
        "f": [
            {"n": "Two kinds of work",
             "d": "Work, Russell joked, is of two kinds: moving matter about near the surface of the earth, and telling other people to do it. The first is unpleasant and badly paid, the second pleasant and well paid. Those who praise hard work loudest are seldom doing the hardest kind.",
             "eg": "The person in the meeting urging everyone to push harder is rarely the one who worked the most overtime that week."},
            {"n": "The war had already shown it",
             "d": "During the First World War, he wrote, scientific organisation of production kept whole populations in fair comfort on a small part of the working capacity available. After the war the long hours came back. The proof had been there, and it was ignored.",
             "eg": "In the year a team lost half its people, the work still got done. When everyone returned, so did the long hours."},
            {"n": "Not a lazy man's case",
             "d": "He was sixty when he wrote it, and about ten years of his life had gone into Principia Mathematica with Whitehead. This was not a plea for laziness but a hard worker's reckoning: working more is not the same as living better.",
             "eg": "'Don't push so hard' means more from someone who worked ten years of late nights than from someone in their first week."},
        ],
        "apply": "List three tools that made you faster this year. Next to each, write what filled the time it saved. If all "
                 "three say 'more work', pick one and keep the time it saves for yourself, unfilled.",
        "q": [
            "Where saved time goes is a choice.",
            "Those who praise hard work rarely do the hardest kind.",
            "Look back and count which work was wasted.",
        ],
        "l": ["Ivan Illich", "Henry David Thoreau", "Neil Postman"],
        "contrast": [
            {"n": "John Maynard Keynes", "why": "They wrote about the same thing two years apart. Keynes, in 1930, said that at the rate technology was improving, a hundred years on people would need only three-hour shifts, and the hard part would be knowing what to do with the leisure. Russell, in 1932, said there was no need to wait a hundred years: there was enough already, and what stood in the way was treating work as a virtue. One put leisure in the future; the other said we had already turned it down."},
        ],
    },
]
INTROS = {
    "russell":
        "British logician and Nobel laureate. At sixty he argued that when a machine doubles output, people should work "
        "half as long, and that instead we keep half of them overworked and half without work",
}
SCENES = [
    ("I don't want to race but I'm scared to stop", "How you're doing", [
        ("My tools got faster and I still don't dare leave early.",
         [("russell", "twice-as-many-pins")]),
    ]),
    ("Too busy to have a life", "How you're doing", [
        ("After work I only have the energy to scroll.",
         [("russell", "passive-pleasures")]),
    ]),
]
ASKS = {
    "russell/twice-as-many-pins": "My tools got faster and I still don't dare leave early.",
    "russell/passive-pleasures": "After work I only have the energy to scroll.",
}
