# -*- coding: utf-8 -*-
"""Daily entry: Jia Yi.

Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Starting over' is among the emptiest scenes. What hangs there is about age, what to do first, and not
letting go of the old title. None says: once you are moved aside, you borrow a predecessor's ending and
take it for your own; or a bad omen arrives and you write the ending before anything is settled.

Why he qualifies: the leading prose writer and rhapsodist of the early Western Han, with biographies in
both the Records of the Grand Historian and the Book of Han; his essay on the faults of Qin and his
memorials shaped Han political writing.

Entry story and both chapters are from his biography in the Book of Han, checked against the Wikisource
punctuated text. Quoted lines are our own renderings of the Chinese.
"""
ENTRIES = [
    {
        "c": "Mind and feeling",
        "n": "Jia Yi",
        "slug": "jia-yi",
        "e": "Western Han · 200–168 BC",
        "w": "Self and omen", "y": -176,
        "d": "Jia Yi (200–168 BC) of Luoyang was a writer of political prose and rhapsodies under Emperor Wen of "
             "the Western Han, with biographies in both the Records of the Grand Historian and the Book of Han. "
             "At eighteen he was known in his commandery for reciting the classics and writing; in his early "
             "twenties he became an erudite and within a year rose to grand palace grandee. He was then sent away "
             "to be tutor to the king of Changsha, recalled some years later, and made tutor to the king of Liang. "
             "He died at thirty-three. This entry takes the two rhapsodies of the Changsha years: mourning Qu Yuan "
             "as a way of speaking of himself, and, after an owl flew into his room, writing to widen himself.",
        "story":
            "Some years after Jia Yi was sent to Changsha, Emperor Wen thought of him and summoned him back. "
            "On the day of the audience the emperor had just received the sacrificial meat and was sitting in the "
            "Xuan hall. His mind was on spirits and gods, so he asked what they fundamentally were. Jia Yi set out "
            "the reasons why things were so, and talked until midnight. The emperor, on his mat, moved forward "
            "towards him without noticing. Afterwards the emperor said: I have not seen Jia Yi for a long time; "
            "I thought I had gone beyond him, and now I see I have not. He then made him tutor to the king of Liang.",
        "f": [
            {"n": "Being set aside was not the verdict",
             "d": "A few years earlier he had been pushed out of court and sent to Changsha. After the recall the emperor listened until midnight, moved forward on his mat, and admitted that he had thought himself ahead of Jia Yi and was not. Being set aside once does not settle what a person is.",
             "eg": "Two years after being moved off the core project, the person who doubted you asks you to explain the business, and changes his mind."},
            {"n": "What drew him forward was the explaining",
             "d": "The history does not record what he said about spirits. It records that he set out the reasons why things were so, layer by layer. What made the emperor move forward was that clarity, not the years away themselves.",
             "eg": "After leaving a team, write up the work you owned so someone else can follow it. When someone asks later, you have it."},
            {"n": "Being recognised is not being restored",
             "d": "The emperor said he was not Jia Yi's equal, and still appointed him tutor to a prince, not the ministerial post that had been discussed before. Being seen again and being put back where you were are two different things.",
             "eg": "A former boss admits he misjudged you, and offers a different role. Take the admission as real, then see whether it changes the arrangement."},
        ],
        "apply": "Next time you are set aside and later remembered, do not use this reception to rewrite the earlier one. "
                 "Make what you know clear first, then see whether the other person's admission changes anything in practice.",
        "q": [
            "Being set aside once does not settle what you are.",
            "What drew the emperor forward was a clear account.",
            "Being seen again is not the same as being restored.",
        ],
        "l": ["Su Shi", "Goujian of Yue", "Sima Qian"],
        "contrast": [
            {"n": "Su Shi",
             "why": "Both were sent away to distant places. Su Shi farmed, cooked and helped repair a dike where he was exiled, putting his strength into the work in front of him. Jia Yi wrote rhapsodies in Changsha, first speaking of himself through Qu Yuan, then writing to widen himself. One turns to the work; the other turns to how he reads his own situation."},
        ],
    },
]
INTROS = {
    "jia-yi":
        "Early Han writer, promoted fast in his twenties and then pushed out to Changsha, where he mourned "
        "Qu Yuan in a rhapsody that spoke of himself, and later wrote another to widen himself after an unlucky bird flew in",
}
SCENES = [
    ("Starting over", "A turn in the road", [
        ("I was moved aside, and I've decided I'm finished.",
         [("jia-yi", "self-explained")]),
        ("A bad sign came, and I took it as the end.",
         [("jia-yi", "widen-himself")]),
    ]),
    ("It's already done and I can't undo it", "Nothing's moving", [
        ("Nothing is settled, and I've already written the ending.",
         [("jia-yi", "widen-himself")]),
    ]),
]
ASKS = {
    "jia-yi/self-explained": "I was moved aside, and I've decided I'm finished.",
    "jia-yi/widen-himself": "A bad sign came, and I took it as the end.",
}
