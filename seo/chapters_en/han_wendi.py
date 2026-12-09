# -*- coding: utf-8 -*-
"""Emperor Wen of Han — English.

The English reader arrives with the usual advice for a leader who hears only
good news: ask better questions, listen more, make people feel safe. Emperor
Wen did something narrower first. He found the law that punished speaking and
abolished it. And when a man startled his horse, he wanted a harsher sentence
than the law allowed, was told no, and after a long while accepted it.

Quoted lines are our own renderings of the Chinese in Records of the Grand
Historian (Sima Qian): the Basic Annals of Emperor Wen, and the Biographies of
Zhang Shizhi and Feng Tang, checked against the Wikisource text, not lines
taken from a published English translation.
"""

PARENT = {
    "name": "Emperor Wen of Han",
    "slug": "han-wendi",
    "blurb": "Deep read",
    "items": [
        {"k": "the-slander-law", "n": "The Pillar for Criticism",
         "w": "When people stay quiet, look for the rule that punishes speaking", "ready": True,
         "line": "He did not beg his ministers to speak up. He abolished the crime of slander first"},
        {"k": "the-horse-at-the-bridge", "n": "The Judge Was Right",
         "w": "The extra punishment you want in anger is what rules fear most", "ready": True,
         "line": "A man startled his horse, the judge set only a fine, and the emperor was furious"},
    ],
}

CHAPTERS = [
    {
        "k": "the-slander-law",
        "n": "The Pillar for Criticism",
        "w": "When people stay quiet, look for the rule that punishes speaking",
        "src": "Sima Qian, Records of the Grand Historian, Basic Annals of Emperor Wen",
        "dek": "They are not timid. Emperor Wen wanted to hear his own faults, so why did he start by abolishing a crime instead of asking people to speak?",
        "story":
            "In the second year of his reign Emperor Wen issued an edict. In ancient times, it said, the court set up a "
            "banner for good advice and a wooden pillar for criticism, to keep government open and draw people to speak. "
            "Now the law has a crime of slander and seditious talk. So the ministers dare not say all they think, and "
            "==the ruler has no way to hear of his own faults.== How can we attract able men from afar? Abolish it. "
            "From now on, he added, such cases were not to be heard at all.",
        "f": [
            {"n": "Find the rule that punishes first",
             "d": "He did not order people to give more advice. He found the crime that kept them silent: one wrong sentence could be called slander. People who stay quiet are rarely shy. They have done the sums, and speaking costs more than silence.",
             "eg": "The risk you raise in the weekly meeting becomes your task next month, and your fault if it goes wrong. Soon only good news gets raised."},
            {"n": "You did not write it, you still pay",
             "d": "The crime was on the books before he came, and it was lower officials who used it. Yet the edict puts the cost on the ruler: he is the one who cannot hear his faults. If the rule is in your hands now, the silence is yours.",
             "eg": "Your predecessor tied bonuses to zero reported errors. You never mentioned it. When things break, you are still the last to know."},
            {"n": "Let the ugly words go too",
             "d": "He went all the way. Even commoners who cursed the emperor in private were not to be prosecuted. Not because curses are right, but because any gap left open lets officials push other words through it. If you want people to speak, let the ugly words go as well.",
             "eg": "An anonymous comment insults you. Hunt down who wrote it, and the useful comments stop coming next time."},
        ],
        "q": [
            "So the ministers dare not say all they think.",
            "How can we attract able men from afar? Abolish it.",
            "From now on, such cases are not to be heard.",
        ],
        "apply":
            "Where you are: Bad news always reaches you last. You ask, and everyone says it's fine.\n"
            "Ask first: What does it cost someone here to tell me an unwelcome truth? Who set that cost, and who holds it now?\n"
            "Where it goes wrong: It does not mean nobody answers for what they say. He removed punishment for speaking, not the rules against lies that hurt people. And removing one rule is not enough: people will watch how you take the next few hard words before they believe it.",
    },
    {
        "k": "the-horse-at-the-bridge",
        "n": "The Judge Was Right",
        "w": "The extra punishment you want in anger is what rules fear most",
        "src": "Sima Qian, Records of the Grand Historian, Biographies of Zhang Shizhi and Feng Tang",
        "dek": "He startled my horse. What did the judge say that made an angry emperor think for a long time, then agree?",
        "story":
            "As Emperor Wen crossed the Middle Wei Bridge, a man ran out from under it and startled the horses. Guards "
            "seized him and handed him to the chief judge, Zhang Shizhi. A local man, he had heard the order to clear the "
            "road, hidden under the bridge, and come out too soon. Zhang set a fine. The emperor raged: had the horse been "
            "less gentle, I could have been hurt, and you give a fine? Zhang said: ==the law is shared by the Son of Heaven "
            "and everyone under heaven.== After a long while the emperor said: the judge was right.",
        "f": [
            {"n": "Who was offended should not change the outcome",
             "d": "Zhang's reason had one layer. The law says this. Make it heavier because the horse was the emperor's, and the people stop trusting the law. Rules exist so people know the consequence in advance. Whom you offended should not move it.",
             "eg": "Late reports usually cost one warning. This time it was the report you wanted, and you want him gone. He learns to read your mood, not the deadline."},
            {"n": "Once it is handed over, stop sending word",
             "d": "Zhang also said: the chief judge is the balance of the realm. Tilt it once and every court in the land weighs unevenly, and the people will not know where to put their hands and feet. Once a matter goes to the process, a quiet word for severity damages the whole process.",
             "eg": "You passed the case to HR to handle by the book. Don't then call them to say this one should be made an example."},
            {"n": "Still angry, still able to agree",
             "d": "He did not concede on the spot. Sima Qian writes that it took a long while. His anger did not vanish. He accepted the right answer while still angry. You do not have to stop being angry before you admit someone is right.",
             "eg": "When someone pushes back on you in front of others, say you'll think about it, then come back and say they were right."},
        ],
        "q": [
            "Is the extra penalty the rule's, or your anger's?",
            "Make it heavier than the law, and the law loses the people's trust.",
            "The chief judge is the balance of the realm.",
        ],
        "apply":
            "Where you are: Someone offended you in particular. The rules call for a small penalty, and you want a bigger one.\n"
            "Ask first: If they had offended someone else, what would I decide? Is the extra I want to add asked for by the rule, or by my anger?\n"
            "Where it goes wrong: Your feelings still count, and rules can be changed. If a rule is wrong, change it through the proper route once you have cooled down. Just don't raise the penalty for this one person in this one fit of temper.",
    },
]
