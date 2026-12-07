# -*- coding: utf-8 -*-
"""Daily entry: Wu Qi.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Credit taken' (功劳被抢) is one of the emptiest scenes on the Chinese side. What hangs there tells you to fight for
credit, to give it up, or to make your work seen. None says that a post is not a reward for a record but an answer to
what that moment needs. The second chapter goes to 'I don't believe what my boss says' (上面说的话不能信), where
nothing yet says that a kindness can be completely sincere and still have a use.
Why he qualifies: a leading general and reformer of the early Warring States with his own biography in Sima Qian's
Records of the Grand Historian (shared with Sunzi); held the West River for Wei against Qin, then reformed Chu.
The entry story is the princess trap that drove him out of Wei; the chapters are the contest of merits and the abscess.
The English scenes: there is no 'credit taken' scene on the English side, so the first chapter hangs on
'Someone is ahead of me'.
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Wu Qi",
        "slug": "wu-qi",
        "e": "Warring States · died 381 BC",
        "w": "Merit", "y": -381,
        "d": "General and reformer of the early Warring States, from the state of Wey. He beat Qi in the field for Lu, then "
             "served Wei, took five cities from Qin and held the West River so that Qin dared not move east. In Chu he became "
             "chief minister, tightened the laws, cut useless offices and stripped distant royal kin to pay fighting men. When "
             "his patron died, the nobles killed him. Sima Qian says his book on war was in every household.",
        "story":
            "After Tian Wen died, a man named Gongshu became chief minister of Wei, married a princess, and wanted Wu Qi gone. "
            "His servant had a plan. Wu Qi is upright and proud of his name, he said. Tell the ruler that Wu Qi may not stay "
            "and that the way to test him is to offer him a princess. Then invite Wu Qi home and have your wife, the princess, "
            "treat you with open contempt in front of him. Seeing that, he will refuse. He did refuse, the ruler grew "
            "suspicious, and Wu Qi, fearing punishment, left for Chu.",
        "f": [
            {"n": "In virtue, not in terrain",
             "d": "Sailing down the West River, the ruler of Wei looked back and said the strength of the mountains and river was his state's treasure. Wu Qi said it lay in virtue, not in terrain. Three dynasties had such defences and fell. Rule badly, he said, and everyone in this boat becomes an enemy.",
             "eg": "A company thinks its moat is patents and distribution. Customers stay because someone actually answers the phone when things go wrong."},
            {"n": "He told the ruler, then could not do it himself",
             "d": "Sima Qian ends with a sigh. Wu Qi told the ruler of Wei to rely on virtue rather than position, yet in Chu he lost his life through harshness and little kindness. He stripped the nobles to pay soldiers; Chu grew strong, and they killed him the moment the king died.",
             "eg": "The manager who talks best about trust may push through a reorganisation without winning over a single person first."},
            {"n": "Put the strongest part where it counts",
             "d": "Before hiring him, the ruler of Wei asked his adviser Li Ke about Wu Qi. Greedy and lustful, Li Ke said, but in war no one surpasses him. The ruler made him a general and later gave him the West River. Use the strength and guard against the flaw separately.",
             "eg": "You hire the best engineer with the worst temper. Decide where to put him before you spend any effort trying to fix the temper."},
        ],
        "apply": "Write down the moat you are proudest of: a big client, a skill, a title. Then write one more line: if it vanished "
                 "tomorrow, who would still stand with me? If that line has few names on it, start adding to it this week.",
        "q": [
            "Mountains and rivers do not hold people's hearts.",
            "What you can say is not always what you can do.",
            "Put a person's strongest part where it counts.",
        ],
        "l": ["Shang Yang", "Cao Can", "Sun Tzu"],
        "contrast": [
            {"n": "Cao Can", "why": "Both arrived in a new place to serve as chief minister. Wu Qi, in Chu, tightened the laws, cut offices and stripped distant royal kin; Chu grew strong quickly, and when his king died the nobles killed him. Cao Can, in the Han capital, changed none of his predecessor's rules and spent his days drinking; he died in office three years later and the people sang about him. One governed by moving, the other by staying still, and Wu Qi was the one who had said it lies in virtue, not in terrain."},
        ],
    },
]
INTROS = {
    "wu-qi":
        "Warring States general. He beat his rival on every count of merit and still lost the top post, and conceded after "
        "one question. When he sucked the pus from a common soldier's sore, the soldier's mother wept",
}
SCENES = [
    ("Someone is ahead of me", "How you're doing", [
        ("I beat him on all three counts and he got the job.",
         [("wu-qi", "whom-to-entrust")]),
    ]),
    ("I don't believe what my boss says", "Dealing with people", [
        ("My boss is unusually good to me and it makes me uneasy.",
         [("wu-qi", "sucking-the-wound")]),
    ]),
]
ASKS = {
    "wu-qi/whom-to-entrust": "I beat him on all three counts and he got the job.",
    "wu-qi/sucking-the-wound": "My boss is unusually good to me and it makes me uneasy.",
}
