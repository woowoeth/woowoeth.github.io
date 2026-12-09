# -*- coding: utf-8 -*-
"""Daily entry: Emperor Wen of Han.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'People close to me won't tell me the truth' (身边人不敢跟我说真话) is one of the emptiest
scenes (11 pieces). What hangs there (Rogers, Crucial Conversations, Cao Cao, Yan Ying) teaches how to ask, listen
and make people feel safe. None says that silence often comes from a standing rule that punishes speaking, and that
the rule is in your hands.
Why he qualifies: Basic Annals in Sima Qian's Records; the 'Rule of Wen and Jing' is named after him and his son.
The entry story is the terrace he decided not to build; the chapters are the slander edict and the horse at the bridge.
English scenes: the first chapter hangs on "Nobody tells me the bad news", the second on "Anger just took over".
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Emperor Wen of Han",
        "slug": "han-wendi",
        "e": "Western Han · 203–157 BC",
        "w": "Hearing", "y": -178,
        "d": "Liu Heng, a son of Liu Bang, the founder of the Han. He was King of Dai until the court ministers put him on "
             "the throne, and he reigned for twenty-three years. He abolished collective punishment of families and "
             "mutilating punishments, cut the land tax and wore plain coarse silk. His reign and his son's are "
             "remembered as the Rule of Wen and Jing.",
        "story":
            "Emperor Wen once wanted to build an open terrace and had a craftsman estimate the cost: a hundred pieces of "
            "gold. That, he said, is what ten middling households own between them. I live in the palaces my father left "
            "me and am always afraid of shaming them. What do I need a terrace for? It was never built.",
        "f": [
            {"n": "Thrift as an example",
             "d": "He wore coarse silk. His favourite consort was not allowed gowns that trailed on the floor, and the palace curtains had no embroidery. Sima Qian says he did it to show simplicity and lead the realm. How the top lives is a rule nobody has to write down.",
             "eg": "When the boss flies economy, the expense policy needs no extra clause."},
            {"n": "Even the tomb was plain",
             "d": "For his own tomb he ordered pottery only, with no gold, silver, copper or tin, and no raised mound, to save cost and spare the people. He settled the spending after his death before anyone could argue for more.",
             "eg": "Before the project ends, decide: no launch party, the money goes straight into bonuses. Then nobody gets carried away on the night."},
            {"n": "One letter changed a law",
             "d": "An official in Qi was sentenced to mutilation. His youngest daughter, Tiying, wrote to the emperor offering to become a palace slave to redeem him. Emperor Wen read it and abolished mutilating punishments. A girl's letter ended a long-standing penalty.",
             "eg": "One customer complaint, specific enough, made a company drop a refund rule it had kept for ten years."},
        ],
        "apply": "Take one thing you plan to spend on this month mainly for appearances. Convert it into months of one team "
                 "member's pay. Write that number down before you decide.",
        "q": [
            "Before you spend, count it in other people's livelihoods.",
            "Doing it yourself beats writing it into the rules.",
            "What you save is money. What you set is the standard.",
        ],
        "l": ["Liu Bang", "Emperor Wu of Han", "Cao Can"],
        "contrast": [
            {"n": "Emperor Wu of Han", "why": "Grandfather and grandson. Emperor Wen would not spend a hundred gold on a terrace and counted the people's strength at every step. His grandson fought wars for decades and only in old age issued the Luntai edict to stop, going back over the accounts. One counted from the start; the other counted after it was spent."},
        ],
    },
]
INTROS = {
    "han-wendi":
        "The Han emperor who wanted to hear his own faults and began by abolishing the crime of slander. When a man "
        "startled his horse and the judge set only a fine, he raged, and then agreed",
}
SCENES = [
    ("Nobody tells me the bad news", "Leading people", [
        ("They stay quiet because saying it gets punished.",
         [("han-wendi", "the-slander-law")]),
    ]),
    ("Anger just took over", "Making a call", [
        ("He offended me, and I want to punish him past the rules.",
         [("han-wendi", "the-horse-at-the-bridge")]),
    ]),
]
ASKS = {
    "han-wendi/the-slander-law": "They stay quiet because saying it gets punished.",
    "han-wendi/the-horse-at-the-bridge": "He offended me, and I want to punish him past the rules.",
}
