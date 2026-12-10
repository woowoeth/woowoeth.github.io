# -*- coding: utf-8 -*-
"""Daily entry: John Locke.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'My kid stopped talking to me' (孩子不说话) is among the emptiest scenes (11 pieces). What hangs
there (attachment theory, Rogers, Gordon, Satir, Nonviolent Communication, Winnicott) teaches how to listen and how
not to intrude. None says that a child often stops confiding because the parent never confided in him, or that the
questions dried up because they were brushed off.
Why he qualifies: author of the Two Treatises of Government and An Essay Concerning Human Understanding, a founder
of British empiricism and of liberal political thought; Some Thoughts Concerning Education has been in print since 1693.
The entry story is how the book began, as letters to Edward Clarke; the chapters are sections 95-97 and 118-120.
English scenes: both chapters hang on "My kid stopped talking to me", which had a single question on the English side.
"""
ENTRIES = [
    {
        "c": "Family and relationships",
        "n": "John Locke",
        "slug": "locke",
        "e": "England · 1632–1704",
        "w": "Confiding", "y": 1693,
        "d": "English philosopher who trained in medicine and served as physician to the Earl of Shaftesbury. His Two "
             "Treatises of Government and An Essay Concerning Human Understanding (1689–90) made him a founder of liberal "
             "political thought and of British empiricism. Some Thoughts Concerning Education (1693), first written as "
             "letters to a friend about raising a son, has been in print ever since.",
        "story":
            "Locke never married and had no children. In 1683 he followed the fallen Shaftesbury into exile in Holland, "
            "and for a time had to live in hiding. Over those years he wrote letter after letter to his friend Edward "
            "Clarke about how to bring up Clarke's son. When the letters were published in 1693, he told Clarke in the "
            "dedication that they were written for his sake, and read more like the private conversation of two friends "
            "than a discourse meant for the public.",
        "f": [
            {"n": "Reason with children",
             "d": "Reasoning with children, Locke wrote, is the true way of dealing with them. They understand it as early as they understand language, and they like being treated as rational creatures sooner than adults imagine. That pride should be cherished, not trampled.",
             "eg": "'No more games tonight, you have an exam at eight' works better than 'because I said so'."},
            {"n": "Credit and shame beat the rod",
             "d": "Of everything that moves the mind, he held, esteem and disgrace are the strongest. Once a child loves credit and dreads shame, you have planted a principle that keeps working on its own, without an adult standing over him.",
             "eg": "Mentioning something he did well in front of someone he admires will stay with him longer than a new toy."},
            {"n": "Harsh punishment does little good",
             "d": "Severe punishment, Locke thought, does little good and much harm, and the children beaten most seldom turn out best. He did not rule it out: for obstinate defiance he still allowed blows, but only as a last resort and never for small faults.",
             "eg": "A beating may stop it today. It also teaches him to hide it better next time."},
        ],
        "apply": "This week, when you talk with your child, count two things: how many questions you ask, and how many "
                 "things you tell about yourself. If it is all questions, start tomorrow with something that happened "
                 "to you today, and do not follow it with a question.",
        "q": [
            "It is never too early to reason with a child.",
            "A love of credit outlasts the fear of a beating.",
            "What holds him for a day may not hold him for life.",
        ],
        "l": ["Maria Montessori", "Donald Winnicott", "Thomas Gordon"],
        "contrast": [
            {"n": "Franz Kafka", "why": "Locke urged fathers to drop the stiff manner as their sons grew and to talk over the family's affairs with them. At thirty-six Kafka wrote his father a long letter about a father who never dropped it, and a son who found it harder and harder to speak in front of him. One is advice to fathers; the other reads like a reply from a house where the advice was never taken."},
        ],
    },
]
INTROS = {
    "locke":
        "The philosopher of the Two Treatises, who never had children, spent years writing to a friend about raising "
        "a son: if you want a child to open up to you, open up to him first, and never brush off his questions",
}
SCENES = [
    ("My kid stopped talking to me", "At home", [
        ("I ask about his life but never tell him about mine.",
         [("locke", "open-your-mind-first")]),
        ("As a little kid he asked about everything. Now he asks nothing.",
         [("locke", "travellers-in-a-strange-country")]),
    ]),
]
ASKS = {
    "locke/open-your-mind-first": "I ask about his life but never tell him about mine.",
    "locke/travellers-in-a-strange-country": "As a little kid he asked about everything. Now he asks nothing.",
}
