# -*- coding: utf-8 -*-
"""Abraham Lincoln — English.

The English reader arrives knowing the Gettysburg Address, the Emancipation
Proclamation and the log cabin. These two pages read something less famous:
the letters he wrote to his generals, as a manager deciding what to do about
people who had just done well and were now letting him down.

Quoted lines were checked against the Collected Works text (Basler, 1953) as
transcribed by the House Divided project at Dickinson College: the letter to
McClellan of 13 October 1862, the telegram about the horses (October 1862),
the letter to Meade of 14 July 1863 with its envelope endorsement, and the
letter to Grant of 13 July 1863. Spellings are left as he wrote them.
Widely repeated lines with no letter behind them (the army he would like to
'borrow', and so on) are not used.
"""

PARENT = {
    "name": "Abraham Lincoln",
    "slug": "lincoln",
    "blurb": "Deep read",
    "items": [
        {"k": "what-the-horses-have-done", "n": "What the Horses Have Done",
         "w": "Before you remove someone, put the account in writing", "ready": True,
         "line": "His general had just won and his men loved him, and for six weeks he would not move"},
        {"k": "never-sent-or-signed", "n": "Never Sent, or Signed",
         "w": "Write the anger out in full and decide about sending tomorrow", "ready": True,
         "line": "The day Lee slipped away, Lincoln wrote Meade a furious letter and filed it unsent"},
    ],
}

CHAPTERS = [
    {
        "k": "what-the-horses-have-done",
        "n": "What the Horses Have Done",
        "w": "Before you remove someone, put the account in writing",
        "src": "Lincoln to George B. McClellan, 13 October 1862, and telegram of October 1862; Collected Works, vol. 5",
        "dek": "He has just won, his people love him, and he will not move. What do you do before you replace him?",
        "story":
            "In September 1862 McClellan stopped Lee's invasion at Antietam, and his soldiers adored him. Then he sat "
            "for more than a month, waiting on a railroad. Lincoln wrote him a long letter that did the arithmetic: the "
            "enemy hauls supplies by wagon from twice as far; your route is the chord, his the arc. "
            "==\"I say “try”; if we never try, we shall never succeed.\"== "
            "When McClellan later wired about sore-tongued horses, Lincoln answered in one line. On 5 November he replaced him.",
        "f": [
            {"n": "Write the account down",
             "d": "The long letter never says 'you are too slow'. It gives things McClellan could check: distances to the railroad, who had more wagons, the miles to each gap in the Blue Ridge. Hesitation often means all you have is a feeling. Written down, it becomes his chance and your test.",
             "eg": "Before replacing a long-serving colleague, put three specific incidents with dates on one page and let him answer them."},
            {"n": "Say 'I hope' once",
             "d": "Lincoln admits in the letter: \"You know I desired, but did not order, you to cross the Potomac below\". A wish can be stated once. Left as a wish, it reads as advice that may be ignored, and both of you pay for that.",
             "eg": "'Could you get to this soon?' twice with no result. The third time it is 'by Friday at five'."},
            {"n": "Sarcasm is not a decision",
             "d": "From a letter of many paragraphs to a telegram of one sentence: the tone changed when the patience ran out. The jibe about the horses felt good and moved nobody. What settled it was the order eleven days later.",
             "eg": "If you have started needling him in the team chat, the decision you owe has already waited too long."},
        ],
        "q": [
            "Hesitation is usually a feeling with no account behind it.",
            "The second time you hope, it should be an instruction.",
            "By the time you are mocking him, you are late.",
        ],
        "apply":
            "Where you are: he has a record and people like him, but he will not move, and you keep putting off the "
            "change while your remarks get sharper.\n"
            "Ask first: can I write what he is not doing as one page he could check for himself?\n"
            "Where it goes wrong: reading this as 'always write a long letter first'. Lincoln's letter was a last "
            "chance, not a way to postpone. Once the case is written and a deadline set, act when it passes. And do "
            "not let sarcasm stand in for action: the telegram vented his frustration and fixed nothing.",
    },
    {
        "k": "never-sent-or-signed",
        "n": "Never Sent, or Signed",
        "w": "Write the anger out in full and decide about sending tomorrow",
        "src": "Lincoln to George G. Meade, 14 July 1863 (unsent), and to Ulysses S. Grant, 13 July 1863; Collected Works, vol. 6",
        "dek": "You have written the angry email. Lincoln wrote one too. What was it for, and should it go?",
        "story":
            "In early July 1863 Meade beat Lee at Gettysburg. Lee fell back to the Potomac, found it flooded, and waited "
            "while Meade came up and did not attack. On 14 July Lee's army crossed and was gone. Lincoln sat down that "
            "day and wrote to Meade: \"He was within your easy grasp\". He finished the letter, put it in an envelope, "
            "and wrote on the outside: ==\"To Gen. Meade, never sent, or signed.\"==",
        "f": [
            {"n": "Write it all out",
             "d": "This was no one-line outburst. He set out the facts: twenty thousand veteran troops added to Meade's force; another general who took twelve days to cover fifty-five miles. Written out in full, anger shows which parts are facts and which are only heat.",
             "eg": "A team member botched the launch. Write the timeline and numbers in a private note first, then mark which lines you could say to his face."},
            {"n": "Open with thanks",
             "d": "The letter begins: \"I am very—very—grateful to you for the magnificent success you gave the cause of the country at Gettysburg\". Meade, hearing of the President's displeasure, had already asked to be relieved. Lincoln was angry about Lee's escape, not about the man.",
             "eg": "Before you tear into someone who has just delivered something big, name what they delivered. You may find you do not want them gone."},
            {"n": "The letter he did send",
             "d": "The day before, he wrote to Grant about Vicksburg, where he had doubted Grant's plan: \"I now wish to make the personal acknowledgement that you were right and I was wrong.\" That one he mailed. Send the apology while it is warm; the reproach can wait.",
             "eg": "Thanks and apologies go out the day you write them. Criticism gets reread the next morning before you decide whether, and to whom."},
        ],
        "q": [
            "Written out, anger separates into facts and heat.",
            "Mail the apology tonight. Sleep on the reproach.",
            "Be angry at what happened, not at the man.",
        ],
        "apply":
            "Where you are: someone let a sure thing slip, you cannot sleep, and the email is written with your finger "
            "over send.\n"
            "Ask first: if this goes, do I want him to do better next time, or do I want to feel better tonight?\n"
            "Where it goes wrong: reading this as 'never say anything critical'. Meade already knew the President "
            "was displeased. What Lincoln held back was a letter pouring all of it onto a man who had just won the "
            "battle at Gettysburg, and Meade led that army to the end of the war. Unsent is not the same as forgotten: reread "
            "it, find the real problems, and raise them another day, another way.",
    },
]
