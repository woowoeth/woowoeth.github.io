# -*- coding: utf-8 -*-
"""Daily entry: Sigmund Freud.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'My partner and I are falling out' (合伙人闹掰) and 'We keep fighting' (跟伴侣吵) are among the
emptiest scenes. What hangs there is how to split the money and how to repair. None says: once you start diagnosing the
other person's motives, the work cannot be discussed; and naming an old fight does not make it stop.
Why he qualifies: founder of psychoanalysis, one of the defining figures of modern psychology.
The entry story is the rule he gave patients in "On Beginning the Treatment" (1913), quoted in the Riviere translation
(Collected Papers, vol. II, 1924); the chapters are the break with Jung (1912-13) and "Remembering, Repeating and
Working-Through" (1914).
"""
ENTRIES = [
    {
        "c": "Mind and feeling",
        "n": "Sigmund Freud",
        "slug": "freud",
        "e": "Austria · 1856–1939",
        "w": "Free association", "y": 1900,
        "d": "Born in Moravia in 1856, he practised medicine in Vienna for half a century and founded psychoanalysis: "
             "let the patient say whatever comes to mind, and look in what is said for what has been pushed down. "
             "Much of his theory, the sexual part above all, is no longer accepted. What lasted are a few practices: "
             "that talking can heal, that people repeat what they cannot remember, that a listener should not pick "
             "too early. He fled to London after the Nazi annexation of Austria in 1938 and died there the next year.",
        "story":
            "In 1913 Freud told other analysts how to begin a treatment. At the first meeting, explain one rule. In "
            "ordinary talk you keep to the point and push stray thoughts aside; here you must not. You will think "
            "something is irrelevant, unimportant or nonsensical. \"Never give in to these objections, but mention it "
            "even if you feel a disinclination against it, or indeed just because of this.\" \"Act as if you were sitting "
            "at the window of a railway train and describing to some one behind you the changing views you see outside.\"",
        "f": [
            {"n": "The thing you would rather skip",
             "d": "The one rule he gave patients was not to edit themselves: say the irrelevant, the embarrassing and the absurd as well. What a person cuts out before speaking is often exactly where the trouble is hiding.",
             "eg": "In a project post-mortem, have everyone first write down the small things they thought were not worth mentioning."},
            {"n": "The listener must not pick either",
             "d": "For the doctor the same rule ran the other way: attend evenly to everything and fix on nothing in particular. Select by what you expect, he warned, and \"there is the danger of never finding anything but what is already known\".",
             "eg": "In an exit interview, do not steer straight to 'is it the money?' Let the person finish first."},
            {"n": "Meaning arrives later",
             "d": "He reminded analysts that \"the meaning of the things one hears is, at all events for the most part, only recognizable later on.\" Rushing to a conclusion or a reply cuts off the part that has not yet taken shape.",
             "eg": "Your child comes home with a jumble of small stories. Skip the commentary; in two days you may see which one mattered."},
        ],
        "apply": "Next time someone brings you something hard to say, spend the first ten minutes doing one thing: no "
                 "interrupting, no sorting, no advice, only 'and what else?' when they pause. Afterwards, look for the "
                 "part they walked around at the start.",
        "q": [
            "The lines people delete are often the answer.",
            "Listen for what you expect and you hear only what you knew.",
            "What a sentence meant is often clear only later.",
        ],
        "l": ["Carl Jung", "Alfred Adler", "John Gottman"],
        "contrast": [
            {"n": "Alfred Adler", "why": "Both asked why a person keeps doing the same thing. Freud looked back: the repetition is an old event not yet remembered, and the work is to turn it into memory. Adler looked forward: the person repeats it because it still serves some purpose now. One asks what you went through, the other what you are using it for."},
        ],
    },
]
INTROS = {
    "freud":
        "The founder of psychoanalysis, who saw that people often do not remember an old story but act it out again, "
        "and who named Jung his heir, then broke with him after one slip of the pen",
}
SCENES = [
    ("My partner and I are falling out", "Dealing with people", [
        ("We've stopped arguing the work and started reading each other's motives.",
         [("freud", "one-of-yours")]),
        ("I made him my successor and now every objection feels like betrayal.",
         [("freud", "one-of-yours")]),
    ]),
    ("We keep fighting", "At home", [
        ("We both know what it's really about, and we still fight the same way.",
         [("freud", "not-as-a-memory")]),
        ("New partner, same fight.",
         [("freud", "not-as-a-memory")]),
    ]),
]
ASKS = {
    "freud/one-of-yours": "We've stopped arguing the work and started reading each other's motives.",
    "freud/not-as-a-memory": "We both know what it's really about, and we still fight the same way.",
}
