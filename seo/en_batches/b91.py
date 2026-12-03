# -*- coding: utf-8 -*-
"""Daily entry: Cao Can.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
On the Chinese side 'too much to do' (做不完) and 'should I take it' (该不该接) are among the emptiest scenes.
What hangs there teaches you to cut and to rank; none of it says that some places get worse when you reach in,
or that the right first move on taking over a working system can be to change nothing.
Both English chapters hang on 'I'm managing it and it's getting worse'.
Why he qualifies: second chancellor of the Han, with his own Hereditary House in Sima Qian's Records;
ranked among the first of the founding generals, then the chancellor whose rule was remembered for keeping the peace.
The entry story is the drinking officials in the garden; the chapters are his answer to the emperor and his parting
instruction in Qi.
"""
ENTRIES = [
    {
        "c": "Power and organisation",
        "n": "Cao Can",
        "slug": "cao-can",
        "e": "Western Han · died 190 BC",
        "w": "Restraint", "y": -193,
        "d": "Chancellor of the Han after Xiao He. Under Qin he was a prison clerk in Pei county, alongside Xiao He. He followed Liu Bang "
             "from the first rising, and Sima Qian credits him with taking two kingdoms and 122 counties. For nine years he governed "
             "the kingdom of Qi on the quiet principles of the Yellow Emperor and Laozi, and Qi settled. When Xiao He died in 193 BC "
             "he became chancellor of the empire, changed none of Xiao He's rules, and died three years later.",
        "story":
            "When Cao Can was chancellor, the back garden of his residence lay next to the officials' lodgings, and the officials "
            "drank there every day, singing and shouting. His attendants hated the noise but could do nothing, so they invited him "
            "for a walk in the garden, hoping that once he heard it he would summon the men and punish them. Instead he sent for wine, "
            "set out seats and drank, singing back to them over the wall. When he saw small faults in others, he covered them up, "
            "and his office stayed quiet.",
        "f": [
            {"n": "A falling-out, and still the only name",
             "d": "He and Xiao He were friends when young and fell out once they were general and minister. Yet when Xiao He was dying, the only man he recommended was Cao Can. Hearing of the death, Cao told his household to pack: he was going to be chancellor. The summons soon came.",
             "eg": "Choosing a successor, ask first who can carry the work, then who is close to you. If the answers differ, go with the first."},
            {"n": "Those who came to advise got wine",
             "d": "Officials and guests who saw him doing nothing all came wanting to speak. Each time he poured them strong wine; when they tried to begin, he poured again, until they left drunk without having said it. With everyone pressing him to act, he did not let himself be pushed.",
             "eg": "New in the job, everyone tells you this part needs fixing. Listen, write it down, and promise nobody anything on the spot."},
            {"n": "The hardest fighter, the quietest chancellor",
             "d": "Sima Qian wrote that Cao won so many battles because he fought beside Han Xin, and that as chancellor his stillness was in keeping with the Way. The people had come out of Qin's harshness and he let them rest. The man who led from the front could also hold his hand.",
             "eg": "A salesperson promoted to manager often finds the hardest part is not jumping in to close every deal personally."},
        ],
        "apply": "This week pick one thing you have been itching to step into and have not yet. Write two lines: where is it messy, and who does that "
                 "actually hold up? If I step in, where does what it is holding go? If you cannot write the second line, leave it another week and watch.",
        "q": [
            "Holding on to what works is a skill too.",
            "Not every mess is waiting for you to tidy it.",
            "Get the people right and the rules can stay still.",
        ],
        "l": ["Xiao He", "Liu Bang", "Tao Te Ching"],
        "contrast": [
            {"n": "Shang Yang", "why": "Both took charge of a state at a new beginning. Shang Yang's first act in Qin was to overturn the laws, setting up a pole at the south gate of the capital and paying gold to whoever carried it to the north gate, so people would believe the change was real. Cao Can's first act in the capital was to change nothing, and when the emperor asked why, he asked whether the emperor measured up to the founder. One used a pole to make people believe things would change; the other used wine to make them believe nothing would."},
        ],
    },
]
INTROS = {
    "cao-can":
        "Second chancellor of the Han. He kept every rule his predecessor made, and when the emperor asked why, he asked "
        "whether the emperor measured up to the founder. Leaving Qi, he told his successor only: leave the prisons and markets alone",
}
SCENES = [
    ("I'm managing it and it's getting worse", "Getting it done", [
        ("I took over something that works. Do I have to change it?",
         [("cao-can", "keep-what-works")]),
        ("I want a hand in every corner and nothing gets finished.",
         [("cao-can", "leave-the-markets-alone")]),
    ]),
]
ASKS = {
    "cao-can/keep-what-works": "I took over something that works. Do I have to change it?",
    "cao-can/leave-the-markets-alone": "I want a hand in every corner and nothing gets finished.",
}
