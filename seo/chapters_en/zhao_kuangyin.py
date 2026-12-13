# -*- coding: utf-8 -*-
"""Zhao Kuangyin — English.

English readers who know the founder of the Song at all know him from the
story of the generals retired over wine. This page leaves that story aside
(Liu Xiu's chapter already makes the same point) and takes two others: a
snowy night spent deciding which war to leave for last, and a general who
won a kingdom, broke the law, and was held down for years so that the next
army would behave.

Sources: History of Song (Song Shi), juan 256 (Zhao Pu), juan 255 (Wang
Quanbin) and juan 2 (Annals of Taizu), checked against the Wikisource
punctuated text. Quoted lines are our own renderings of the Chinese, not
lines from a published English translation.
"""

PARENT = {
    "name": "Zhao Kuangyin",
    "slug": "zhao-kuangyin",
    "blurb": "Deep read",
    "items": [
        {"k": "the-snowy-night", "n": "The Snowy Night",
         "w": "Leave the hardest piece for last while it still shields you from something worse", "ready": True,
         "line": "On a night of heavy snow he knocked at his minister's door to decide which war came first"},
        {"k": "for-the-law", "n": "To Set the Law",
         "w": "When you punish someone who earned a lot, the weight is set for whoever comes next", "ready": True,
         "line": "His best general broke the law in Shu. He neither killed nor shamed him, and explained years later"},
    ],
}

CHAPTERS = [
    {
        "k": "the-snowy-night", "n": "The Snowy Night",
        "w": "Leave the hardest piece for last while it still shields you from something worse",
        "src": "History of Song, Biography of Zhao Pu; Annals of Taizu",
        "dek": "Hardest goes last. Why did the founder of the Song, with a pile of wars ahead of him, agree to leave the toughest one until the end?",
        "story":
            "Late one snowy evening, the minister Zhao Pu assumed the emperor would not come. Then came a knock: "
            "Zhao Kuangyin stood in the snow, his brother on the way. They sat on thick mats on the floor, grilling "
            "meat over charcoal. The emperor wanted to talk about attacking Taiyuan. Zhao Pu said Taiyuan shielded "
            "the west and north; take it, and we face both alone. ==Better to settle the southern states first; then "
            "where could that tiny place run?== The emperor laughed: that was his plan too, he was only testing him.",
        "f": [
            {"n": "Ask what it is shielding you from",
             "d": "Zhao Pu did not say Taiyuan was hard to take. He said what would happen after: the pressure from the west and north would land on Song directly. A hard problem sometimes stands between you and a bigger one.",
             "eg": "A difficult old client eats a third of your time, but he also keeps his parent company's procurement office off your back."},
            {"n": "The early work builds capital for the hard part",
             "d": "Taking the south first was not avoiding the problem. It turned the last war into one small state against everything else. Do the rest well and the hard piece shrinks. Leaving it last is not dropping it.",
             "eg": "The billing module is the worst part of the migration. Move everything else first, so the whole team takes on billing together."},
            {"n": "The order is easy to set and hard to keep",
             "d": "Despite the plan, in 969 the emperor led an army against Taiyuan himself, dammed the Fen River to flood the city, failed to take it and came home in the sixth month. Agreeing over dinner is easy; holding the order when the hard thing beckons is the test.",
             "eg": "You planned three small projects before the big account. The big account called, and you moved the whole team."},
        ],
        "q": [
            "Taiyuan guards the west and north. Take it and we face both alone.",
            "That was my thought exactly. I was only testing you.",
        ],
        "apply":
            "Where you are: everything is piling up, the hardest piece is right in front of you, and everyone says start there.\n"
            "Ask first: if I solve this now, what do I face directly next? Would doing the rest first make it smaller?\n"
            "Where it goes wrong: this is not permission to procrastinate. The southern wars were real work that built "
            "real strength, not a way of hiding. The hard piece stays on the list, and one day you go and take it.",
    },
    {
        "k": "for-the-law", "n": "To Set the Law",
        "w": "When you punish someone who earned a lot, the weight is set for whoever comes next",
        "src": "History of Song, Biography of Wang Quanbin",
        "dek": "Punish for the next ones. Why did the emperor spare a conquering general who broke the law, hold him down for years, and only then explain?",
        "story":
            "Wang Quanbin conquered the kingdom of Shu, the first merit of the campaign. Then he and his commanders "
            "killed surrendered soldiers, seized property and took women, and Shu rose in revolt. Recalled, he was not "
            "handed to jailers; officials questioned him and he admitted everything. The court called for death. The "
            "emperor spared him and stripped his command. Years later, after Jinling fell, he summoned him: ==the south "
            "was not yet won, so I held you down for some years, to set the law for me.== Now I return your command.",
        "f": [
            {"n": "The weight is set for the next ones",
             "d": "The emperor said it plainly afterwards: there were still wars to fight in the south. When he punished Wang Quanbin, the people he was really watching were the generals about to march. Go light, and they learn that merit buys a licence to loot.",
             "eg": "Your top salesperson faked a deal this quarter. As you decide, a dozen other reps are watching to see whether good numbers bend the rules."},
            {"n": "Punish without humiliating",
             "d": "The court asked for death. The emperor did not kill him or throw him to the jailers; he had him questioned, then took away his command. The crime was admitted, the penalty was real, and the man kept his dignity.",
             "eg": "The discipline can be a demotion. It should not be a name read out in the company chat. Close the door, then put it in writing."},
            {"n": "When you restore, say why",
             "d": "Once Jinling fell, the emperor called him back and settled the account face to face: holding you down was to set the law; now your command returns, with silver, silk and cash. Said aloud, the punishment became part of the rules, not a private grudge.",
             "eg": "A year after demoting someone over an incident, you promote them back and tell them the demotion was for the team, not about them."},
        ],
        "q": [
            "I held you down for some years, to set the law for me.",
            "I am not without mercy. Reflect on yourself.",
        ],
        "apply":
            "Where you are: someone who achieved a great deal has done something seriously wrong, and everyone is watching how you handle it.\n"
            "Ask first: how heavy is this, and what will the people still heading into battle read from it?\n"
            "Where it goes wrong: \"to set the law\" was said afterwards, not used as an excuse at the time. The crimes "
            "were established and admitted, and the demotion was real. Making an example of someone whose case was "
            "never checked sets no law; it only spreads fear.",
    },
]
