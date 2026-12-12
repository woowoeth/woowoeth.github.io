# -*- coding: utf-8 -*-
"""Daily entry: Abraham Lincoln.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side, 'Can't bring myself to do it' (下不了手) and 'Anger just took over' (情绪上头) are among the
emptiest scenes. What hangs there is whether to punish and how to cool down. None says: before you remove someone
who has just done well, write him the account he can check; and an angry letter can be written in full and not sent.
Why he qualifies: sixteenth President of the United States, who led the Union through the Civil War and signed the
Emancipation Proclamation; his letters to his generals are in the Collected Works (Basler, 1953).
The entry story is the letter to Hooker (26 January 1863); the chapters are McClellan (October 1862) and Meade (July 1863).
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Abraham Lincoln",
        "slug": "lincoln",
        "e": "United States · 1809–1865",
        "w": "Command", "y": 1863,
        "d": "Born in a log cabin in Kentucky in 1809, he taught himself enough law to practise it and became the "
             "sixteenth President of the United States in 1861. He led the Union through the Civil War, signed the "
             "Emancipation Proclamation in 1863 and was assassinated in 1865. In the first years of the war he went "
             "through one commander after another in the East, and his letters to them survive in the Collected Works.",
        "story":
            "In January 1863 Lincoln gave Joseph Hooker command of the Army of the Potomac and wrote to him the same "
            "day. He listed what he liked: brave, skilful, confident, ambitious within reason. Then what he did not: "
            "Hooker had undermined his predecessor, and had been heard saying the army and the government needed a "
            "dictator. \"Only those generals who gain successes, can set up dictators. What I now ask of you is "
            "military success, and I will risk the dictatorship.\"",
        "f": [
            {"n": "Appoint him and tell him your doubts",
             "d": "Appointment letters are usually all praise. Lincoln put the praise and the reservations in the same letter: there are some things, he wrote, \"in regard to which, I am not quite satisfied with you.\" From the first day Hooker knew where he stood.",
             "eg": "In the conversation where you promote someone, name the one thing that worries you, instead of saving it for the day it goes wrong."},
            {"n": "Agree on results, not opinions",
             "d": "Lincoln did not put Hooker on trial for the remark about a dictator, nor argue with it. He pulled the conversation back to one thing: victories. Whether the talk was right could wait. What he would deliver was settled now.",
             "eg": "A new manager says in private that the company's processes are nonsense. Skip the debate and agree on what he delivers by next quarter."},
            {"n": "What you did to your boss comes back",
             "d": "He warned Hooker that the spirit of criticising the commander, which Hooker had helped to spread through the army, would now \"turn upon you\", and promised to help put it down. A culture does not check who started it.",
             "eg": "If you rose by picking at your predecessor behind his back, that is what your own team has learned from you."},
        ],
        "apply": "Before you promote someone or hand them something large next week, write three lines: why I chose you; "
                 "what I am not sure of; what I need you to deliver. Then say all three to their face.",
        "q": [
            "Praise and doubt in one letter tell a person where he stands.",
            "Argue less about views; agree more about results.",
            "The mood you stir up will come back for you.",
        ],
        "l": ["Zhuge Liang", "Otto von Bismarck", "Liu Xiu"],
        "contrast": [
            {"n": "Zhuge Liang", "why": "Both had a general who let the big chance slip. Zhuge Liang executed Ma Su and paid for military discipline with a life. Lincoln wrote Meade a furious letter, filed it unsent, and left him in command. Ma Su lost a battle by disobeying orders; Meade won one and did not finish it. One was a fault to punish, the other a victory to be angry about, and they called for different answers."},
        ],
    },
]
INTROS = {
    "lincoln":
        "The sixteenth President, who went through general after general in the Civil War: before removing McClellan "
        "he wrote out the whole case, and when Meade let Lee escape he wrote a furious letter and marked it never sent",
}
SCENES = [
    ("Nobody believes there are consequences", "Leading people", [
        ("He's popular and he just won. He still won't move.",
         [("lincoln", "what-the-horses-have-done")]),
        ("He has been with me longest and the post no longer fits.",
         [("lincoln", "what-the-horses-have-done")]),
    ]),
    ("Anger just took over", "Making a call", [
        ("I've written the angry email. Do I send it?",
         [("lincoln", "never-sent-or-signed")]),
        ("I'm halfway through the reply and it's getting sharper.",
         [("lincoln", "never-sent-or-signed")]),
    ]),
]
ASKS = {
    "lincoln/what-the-horses-have-done": "He's popular and he just won. He still won't move.",
    "lincoln/never-sent-or-signed": "I've written the angry email. Do I send it?",
}
