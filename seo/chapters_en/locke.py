# -*- coding: utf-8 -*-
"""John Locke — English.

The English reader knows Locke as the philosopher of the Two Treatises and the
Essay Concerning Human Understanding, and may know that he wrote on education
without having read it. These two pages read Some Thoughts Concerning
Education (1693), which began as private letters to his friend Edward Clarke
about raising Clarke's son, for what it says about a child who has stopped
talking: who went quiet first, and what happened to the questions.

Quoted lines were checked against two full texts on archive.org (R. H. Quick's
1880 edition and an 1830 edition). Words whose spelling differs between the
two ('eluding' / 'illuding', 'for ever' / 'forever') are not quoted.
Everything else is paraphrase. His advice in the same book to beat a child
for obstinate lying (section 131 and elsewhere) is not used.
"""

PARENT = {
    "name": "John Locke",
    "slug": "locke",
    "blurb": "Deep read",
    "items": [
        {"k": "open-your-mind-first", "n": "You Go First",
         "w": "A child stops confiding where the parent never started", "ready": True,
         "line": "Many fathers guard their affairs from their sons like a state secret, then wonder why the sons say nothing"},
        {"k": "travellers-in-a-strange-country", "n": "Travellers in a Strange Country",
         "w": "He stopped asking because the asking got him nowhere", "ready": True,
         "line": "A question that looks idle to an adult is urgent to someone who knows nothing yet"},
    ],
}

CHAPTERS = [
    {
        "k": "open-your-mind-first",
        "n": "You Go First",
        "w": "A child stops confiding where the parent never started",
        "src": "John Locke, Some Thoughts Concerning Education (1693), sections 95-97",
        "dek": "Your son tells you nothing. Locke asks a plainer question first: what have you ever told him?",
        "story":
            "Writing to his friend Edward Clarke about Clarke's son, Locke turned to the years when a boy grows up. "
            "Many fathers, he said, love their sons and give them a generous allowance, yet hide their estates and "
            "concerns from them as if guarding a secret of state from a spy. They keep up a stiff, distant manner "
            "for life, and the son loses the one refuge he most needed. Locke's remedy ran the other way. "
            "==If you want him to open his heart to you, you must begin to do so with him first.==",
        "f": [
            {"n": "Tell him your affairs",
             "d": "Nothing binds a father and son so well, Locke wrote, as openly sharing your concerns and plans. Other kindnesses without it still leave the son in some doubt. When he sees you open your mind, he starts to care about the family's affairs as his own.",
             "eg": "Pick one real thing, whether to move house or a problem at work, explain it over dinner and ask what he thinks."},
            {"n": "Ask his advice where he knows something",
             "d": "As the boy grows, talk with him familiarly and consult him on things he understands. \"The sooner you treat him as a man, the sooner he will begin to be one.\" If his advice is right, follow it as his, and give him the credit.",
             "eg": "Let the teenager who knows computers choose the spec for your new laptop, buy exactly that one, and tell people he picked it."},
            {"n": "Advise, do not command",
             "d": "When he does come to you, unless the matter could end in some fatal, irreparable harm, Locke says to \"advise only as a friend of more experience\", with nothing of command in it. Mix in authority and he stops asking. Nor expect twenty to think like fifty.",
             "eg": "He wants to take a year off for a project. Ask about his plan, name the risks you have seen, then say: your call."},
        ],
        "q": [
            "If you want his confidences, offer yours first.",
            "Answer his question with an order and he stops asking.",
            "A house that guards its secrets from the child gets guarded against.",
        ],
        "apply":
            "Where you are: your child tells you less and less, and every question gets 'fine' and a closed door.\n"
            "Ask first: in the past year, how many things about my own life have I told him, rather than asked about his?\n"
            "Where it goes wrong: reading this as 'tell the child everything' and pouring adult worries and marriage "
            "trouble onto him. Locke means sharing what he can understand and consulting him on what he knows. Nor is "
            "it letting go: where the harm would be fatal and irreparable, you still step in.",
    },
    {
        "k": "travellers-in-a-strange-country",
        "n": "Travellers in a Strange Country",
        "w": "He stopped asking because the asking got him nowhere",
        "src": "John Locke, Some Thoughts Concerning Education (1693), sections 118-120",
        "dek": "As a small child he asked about everything. Now he asks nothing. Locke wants to know what happened to the questions.",
        "story":
            "Locke asks the reader to imagine being set down in Japan with all our knowledge and good sense. We would ask "
            "a thousand questions that a haughty local might find idle and impertinent, and we would be glad to meet "
            "anyone willing to answer them properly. That, he says, is a child's position every day. "
            "==\"They are travellers newly arrived in a strange country, of which they know nothing\".== "
            "Questions that look trivial to us are urgent to them.",
        "f": [
            {"n": "Answer what he is really asking",
             "d": "Do not check his questions or let them be laughed at. Answer at the level of his age, without burying him in notions above it. \"Mark what it is his mind aims at in the question, and not what words he expresses it in\".",
             "eg": "A child asks why people die. What she may want to know is whether you will. Answer that first."},
            {"n": "Brush him off and he learns to brush you off",
             "d": "Children, Locke warns, \"easily perceive when they are slighted or deceived\", and quickly pick up the same tricks of neglect, pretence and falsehood. Never play false with anyone, he says, and least of all with children.",
             "eg": "You wave him away with 'you'll understand when you're older'. A few years later his answer to you is 'nothing'."},
            {"n": "When the questions stop, the boredom starts",
             "d": "He thought one great reason children trifle their time away on silly games is that their curiosity was baulked and their questions neglected. Answered properly, they would have found more pleasure in learning, where there is always something new.",
             "eg": "He comes home and disappears into his phone. Think back a few years to how you handled the questions he used to bring."},
        ],
        "q": [
            "What bores you to answer is new to him.",
            "A child who gets brushed off learns to brush off.",
            "The questions did not stop because he grew up.",
        ],
        "apply":
            "Where you are: the child who once asked about everything now asks nothing, and shrugs when you ask him.\n"
            "Ask first: the last time he asked me something, did I answer it properly, or did I wave him away?\n"
            "Where it goes wrong: thinking every question needs a complete, correct answer. Locke wants the question "
            "taken seriously and answered at his level, not a flood of explanation. If you do not know, do not invent "
            "something to get rid of him; he was clear that children should never be given deceiving answers.",
    },
]
