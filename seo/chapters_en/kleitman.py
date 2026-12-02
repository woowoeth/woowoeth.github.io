# -*- coding: utf-8 -*-
"""Nathaniel Kleitman — English.

English readers who have heard of him know him as the 'father of sleep research' and the man behind REM.
This page takes two of his experiments for people who sleep badly: the 1938 month in Mammoth Cave, which showed
the body keeps its own clock whatever timetable you set, and the 1933 study that found performance rises and falls
with body temperature, lowest early in the morning and late at night. Cave details follow the US National Park
Service and The Scientist (March 2016); the student's age and the cave depth differ between sources and are left out.
Nothing is quoted: everything is paraphrased.
"""

PARENT = {
    "name": "Nathaniel Kleitman",
    "slug": "kleitman",
    "blurb": "Deep read",
    "items": [
        {"k": "twenty-eight-hours", "n": "A twenty-eight-hour day",
         "w": "Can't sleep? Check whether your clock has got there yet", "ready": True,
         "line": "He spent thirty-two days in a cave with a student; the student adapted to the new day and he did not"},
        {"k": "low-tide-hours", "n": "The low-tide hours",
         "w": "What you decide at 3 a.m. can wait for daylight", "ready": True,
         "line": "Six people tested at different hours: performance tracked body temperature, worst early and late"},
    ],
}

CHAPTERS = [
    {
        "k": "twenty-eight-hours", "n": "A twenty-eight-hour day",
        "w": "Can't sleep? Check whether your clock has got there yet",
        "src": "Nathaniel Kleitman, Sleep and Wakefulness (1939); accounts of the 1938 Mammoth Cave study by the US National Park Service and The Scientist",
        "dek": "Bedtime comes and you are wide awake. Can a broken sleep schedule be forced back into shape by one night of resolve?",
        "story":
            "On 4 June 1938 Kleitman and his student Bruce Richardson went down into Mammoth Cave in Kentucky. They came up on 6 July, "
            "thirty-two days later. No daylight reached them and the air stayed around twelve degrees. They set themselves a "
            "twenty-eight-hour day, with nine hours for sleep, and took their temperature at fixed times. The younger man fell into "
            "the new rhythm. Kleitman, forty-three, kept rising and falling on a twenty-four-hour cycle: ==his body ignored the timetable he had written==.",
        "f": [
            {"n": "The clock does not take orders",
             "d": "Same cave, same meals, same schedule, and he was the one who drew up the schedule. Still his temperature kept its old twenty-four-hour path, and sleepiness and alertness followed the temperature, not the timetable.",
             "eg": "If two in the morning has become your normal, lying down at eleven tonight will probably not put you to sleep."},
            {"n": "Clocks differ between people",
             "d": "The student shifted and the professor did not. Kleitman later said this only confirmed something long known: some people change their sleeping habits easily, and others find it very hard.",
             "eg": "Your partner drops off instantly and shrugs off jet lag in a day. Their speed is not a standard for yours."},
            {"n": "Read the thermometer, not the wall clock",
             "d": "To tell where the body's clock had got to, they did not look at a watch. They took their temperature through the day. When it was low they were sleepy and slow; when it rose they woke up.",
             "eg": "For one week, note when you feel sleepiest and sharpest each day. It beats copying someone else's routine."},
        ],
        "q": [
            "One cave, one timetable, two different clocks.",
            "The body's clock does not answer to one night's resolve.",
            "Not sleepy at bedtime does not always mean a worried mind.",
        ],
        "apply":
            "Where you are: your schedule has slipped, you go to bed early and lie there wide awake, getting more irritated by the minute.\n"
            "Ask first: Is something on my mind, or has my body's clock simply not reached sleep time yet?\n"
            "Where it goes wrong: Reading it as 'the clock can't change, so stop trying'. The cave showed that people shift at different speeds, "
            "not that schedules don't matter. The student got there by keeping the same timetable day after day.",
    },
    {
        "k": "low-tide-hours", "n": "The low-tide hours",
        "w": "What you decide at 3 a.m. can wait for daylight",
        "src": "Nathaniel Kleitman, 'Studies on the physiology of sleep VIII: Diurnal variation in performance', American Journal of Physiology 104 (1933); Sleep and Wakefulness (1939)",
        "dek": "Awake in the night, and every thought gets darker. How far should you trust a conclusion reached at that hour?",
        "story":
            "In 1933, in Chicago, Kleitman had six people repeat the same few simple tests at different hours of the day, scoring both "
            "speed and accuracy, and took their temperature each time. Everyone's scores rose and fell through the day: best in the "
            "afternoon, worst early in the morning and late at night. The line for performance lay almost on top of the line for "
            "body temperature. ==The same person, at a different hour, was close to a different person==.",
        "f": [
            {"n": "Late night is the trough",
             "d": "In his tests, late night and early morning were when people did worst. Yet that is exactly when we lie awake turning things over: the meeting, the debt, the thing we said, and then pass judgement with that hour's mind.",
             "eg": "At 2 a.m. you decide you cannot go on in this job. Write the sentence down and reread it tomorrow afternoon."},
            {"n": "Sleepiness comes in waves",
             "d": "Body temperature climbs and falls across the day, and speed and accuracy move with it. So how sleepy or clear you feel depends not only on how long you have been awake but on where your clock stands.",
             "eg": "Foggy just after waking? It may not be too little sleep, only a temperature that has not yet risen."},
            {"n": "Put the big calls on the high ground",
             "d": "If the day has highs and lows, the judgements that matter and the work that needs thought belong in your best hours. Leave the low hours for tasks that ask no decisions of you.",
             "eg": "Resigning, breaking up, moving a large sum of money: decide none of the three in the middle of the night."},
        ],
        "q": [
            "The midnight mind is the weakest one you have all day.",
            "Alertness rises and falls with body temperature.",
            "Write it down at night; judge it in the afternoon.",
        ],
        "apply":
            "Where you are: awake in the small hours, one worry growing heavier until tomorrow feels like a disaster.\n"
            "Ask first: What time is it, and is this the clearest version of me the day has to offer?\n"
            "Where it goes wrong: Reading it as 'nothing you think at night counts'. What surfaces at 3 a.m. may be real. "
            "The point is to put it on paper and weigh it in daylight, not to pretend it never came up.",
    },
]
