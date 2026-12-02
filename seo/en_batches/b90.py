# -*- coding: utf-8 -*-
"""Daily entry: Nathaniel Kleitman.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'I can't sleep' (睡不好) is the emptiest scene on the Chinese side. What hangs there treats bad sleep as a problem of
the mind: a racing head, fear of not sleeping, stress, exercise. None of it says the other half, that the body runs
its own clock and does not take orders. Both chapters hang there.
Why he qualifies: founder of modern sleep research, who set up the first sleep laboratory at the University of Chicago,
wrote Sleep and Wakefulness (1939) and co-discovered REM sleep (Science, 1953).
The entry story is the REM discovery; the chapters are the 1938 cave study and the 1933 performance study.
"""
ENTRIES = [
    {
        "c": "Body and daily life",
        "n": "Nathaniel Kleitman",
        "slug": "kleitman",
        "e": "United States · 1895–1999",
        "w": "Sleep", "y": 1939,
        "d": "American physiologist and the founder of modern sleep research. Born in Kishinev in the Russian Empire, he reached "
             "the United States in 1915 and joined the physiology department of the University of Chicago in 1925, where he ran "
             "the first laboratory devoted to sleep. His Sleep and Wakefulness (1939) gathered the field into one book; in 1953 "
             "he and his student Eugene Aserinsky reported rapid eye movement sleep. He died in 1999 aged 104.",
        "story":
            "In the early 1950s Kleitman set his graduate student Eugene Aserinsky to watch the eyes of people asleep, babies first "
            "and then adults. Aserinsky found that at certain points in the night the eyes darted about under the lids, stopped, "
            "and some time later started again. Woken during those spells, sleepers often said they had been dreaming, and vividly. "
            "In September 1953 the two published the finding in Science. Until then many assumed that a sleeping brain was simply idle.",
        "f": [
            {"n": "A night is not one solid block",
             "d": "The spells of rapid eye movement come back again and again through the night. Sleep is not one flat stretch from lights out to morning; it runs in stages, and the brain is busy inside them.",
             "eg": "You woke once in the night. Don't conclude straight away that the whole night was wasted."},
            {"n": "An unfashionable subject, for decades",
             "d": "In the early twentieth century many researchers thought sleep was not a serious subject. He worked on it from 1925 onwards, wrote Sleep and Wakefulness in 1939 and brought out a revised edition in 1963.",
             "eg": "If others think your subject is beneath notice, make it into something the next person can build on."},
            {"n": "His own first subject",
             "d": "He did not only watch other people sleep. Besides a month in a cave, he studied sleep and waking in submarines and above the Arctic Circle, and the first subject was often himself.",
             "eg": "Wondering whether a new routine suits you? Try it yourself for two weeks, note how you feel each day, then advise others."},
        ],
        "apply": "For seven days running, get up at the same time every morning, whatever time you fell asleep. Three times a day, "
                 "morning, afternoon and evening, note how sleepy you are. After the week, check whether your sleepiest moments "
                 "fall at roughly the same hours each day.",
        "q": [
            "Asleep is not the same as switched off.",
            "An unfashionable subject can still be worth a lifetime.",
            "Test it on yourself before you advise anyone else.",
        ],
        "l": ["Robert Sapolsky", "John Ratey", "Charles Darwin"],
        "contrast": [
            {"n": "Benjamin Franklin", "why": "Franklin's Poor Richard told readers that early to bed and early to rise made a man healthy, wealthy and wise, treating the schedule as a virtue of self-discipline. In the cave Kleitman watched two men keep the same timetable, one adapting and one never managing it. One saw sleep hours as a matter of will; the other went to measure where the body's clock actually stood."},
        ],
    },
]
INTROS = {
    "kleitman":
        "Founder of modern sleep research. In 1938 he lived a month in a cave on a twenty-eight-hour day: his student "
        "adapted and his own body stayed on twenty-four. He also found people perform worst early in the morning and late at night",
}
SCENES = [
    ("I can't sleep", "Body and energy", [
        ("I want to sleep earlier, but at bedtime I'm just not tired.",
         [("kleitman", "twenty-eight-hours")]),
        ("I'm awake in the night and everything feels like it's over.",
         [("kleitman", "low-tide-hours")]),
    ]),
]
ASKS = {
    "kleitman/twenty-eight-hours": "I want to sleep earlier, but at bedtime I'm just not tired.",
    "kleitman/low-tide-hours": "I'm awake in the night and everything feels like it's over.",
}
