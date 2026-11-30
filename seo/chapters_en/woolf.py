# -*- coding: utf-8 -*-
"""Virginia Woolf — English.

English readers know A Room of One's Own as a feminist slogan: money and a room. This page reads two passages
that are less quoted and more useful: the dinner where the narrator blames the mothers and then does the sums,
and the comparison of Austen and Charlotte Brontë, where a justified anger bends the work.
Quotations are checked against the full text (Hogarth Press, 1929) as held by Project Gutenberg Australia.
The narrator is Woolf's invented speaker (Mary Beton), and the page treats her stories as hers, not as Woolf's own life.
"""

PARENT = {
    "name": "Virginia Woolf",
    "slug": "woolf",
    "blurb": "Deep read",
    "items": [
        {"k": "thirteen-children", "n": "The sum for thirteen children",
         "w": "When the work at home counts for nothing, count it in hours", "ready": True,
         "line": "She blamed the mothers for leaving their daughters no money, then worked out the hours behind thirteen children"},
        {"k": "write-in-a-rage", "n": "Writing in a rage",
         "w": "The grievance is real; don't let it hold the pen", "ready": True,
         "line": "Austen hid her pages whenever the door creaked and wrote without bitterness; Brontë had more fire, and it bent her books"},
    ],
}

CHAPTERS = [
    {
        "k": "thirteen-children", "n": "The sum for thirteen children",
        "w": "When the work at home counts for nothing, count it in hours",
        "src": "Virginia Woolf, A Room of One's Own (1929), chapter 2",
        "dek": "A lifetime of work and nothing saved. Why does the work at home look as if it never happened, and how do you count it?",
        "story":
            "The narrator eats a thin dinner at a women's college, ending in prunes and custard. Afterwards she and her friend "
            "Mary Seton wonder why the college is so poor, and scoff: what were our mothers doing, that they left us nothing? "
            "Powdering their noses? On the mantelpiece is a photograph of Mary's mother, who had thirteen children. "
            "So they do the sums: nine months before each birth, three or four months of feeding, five years of play. "
            "==\"Making a fortune and bearing thirteen children—no human being could stand it.\"==",
        "f": [
            {"n": "Blame first, then count",
             "d": "Their first reflex is to blame: the mothers must have frittered their days away. The photograph shows an old lady in a plaid shawl, coaxing a spaniel to face the camera. Once the months and years are added up, the accusation falls over by itself.",
             "eg": "Before you decide the person at home does nothing all day, list yesterday hour by hour. Then decide."},
            {"n": "The work became children, not money",
             "d": "Had Mrs Seton gone into business at fifteen, Woolf says, the college would be rich, and there would be no Mary. The years went into a childhood in Scotland, games, quarrels, fine air. They did not go into anything that could be left behind.",
             "eg": "If the effort at home leaves no trace, keep a tally: school runs, homework evenings, sick days. Read it out at month end."},
            {"n": "Even if she earned it, it wasn't hers",
             "d": "And had those mothers earned money, it would not have been theirs. Mrs Seton, Woolf notes, has had a penny of her own only for the last forty-eight years; before that it was her husband's. Nobody works hard for money they must hand over.",
             "eg": "If someone in the household earns no wage, give them a monthly sum that is theirs to spend with no questions asked."},
        ],
        "q": [
            "Before you blame, count the hours.",
            "Work that leaves no trace needs a ledger.",
            "Nobody earns hard for money they must hand over.",
        ],
        "apply":
            "Where you are: years of work at home, no money of your own, and a family that thinks you haven't done much. Or you quietly blame someone for saving nothing.\n"
            "Ask first: counted in hours, what do those years come to? What did the hours turn into, and why not into money?\n"
            "Where it goes wrong: reading it as housework being nobler than paid work, or women belonging at home. Woolf concludes the opposite: women need money and rooms of their own. She does the sums to stop blaming the people who did the work, not to gild it.",
    },
    {
        "k": "write-in-a-rage", "n": "Writing in a rage",
        "w": "The grievance is real; don't let it hold the pen",
        "src": "Virginia Woolf, A Room of One's Own (1929), chapter 4",
        "dek": "You are carrying a grievance. It is a real one. Why does the work you make while carrying it come out bent?",
        "story":
            "Jane Austen had no study. Her nephew recalled that she wrote in the family sitting-room, open to every interruption, "
            "and kept her work hidden from servants and visitors. She was glad a hinge creaked, Woolf writes, so she could hide "
            "the manuscript before anyone came in, or slip blotting-paper over it. Woolf reads a page or two of Pride and Prejudice "
            "and finds no damage at all: ==a woman about 1800 \"writing without hate, without bitterness, without fear, without protest, without preaching.\"==",
        "f": [
            {"n": "One sitting-room, two ways of writing",
             "d": "The Brontës also wrote in a parsonage sitting-room, too poor to buy more than a few quires of paper at a time. Reading Jane Eyre on the roof, longing for the busy world, Woolf grants its author perhaps more genius than Austen. Then the seam jerks with indignation.",
             "eg": "Two colleagues get the same snub. One hands in a plain proposal, the other one bristling. The boss remembers the bristle."},
            {"n": "The anger picks the subject",
             "d": "With that anger, Woolf says, Brontë will never get her genius down whole. \"She will write in a rage where she should write calmly.\" She will write of herself where she should write of her characters. \"She is at war with her lot.\"",
             "eg": "The post-mortem written the night your plan was rejected: four pages on how you were treated, two paragraphs on the project."},
            {"n": "Blame the circumstances, not her",
             "d": "Woolf never says Brontë should not be angry. Brontë herself wished she had known more of the busy world and more kinds of people; experience, company and travel were withheld from her. The question is where the anger goes, not whether it belongs.",
             "eg": "Save what you wrote in anger as a draft. Tomorrow, cut every sentence defending yourself, then see what is left."},
        ],
        "q": [
            "Be angry. Just don't let anger hold the pen.",
            "What you make in a temper looks crooked by morning.",
            "Keep the grievance for yourself; give the work to the work.",
        ],
        "apply":
            "Where you are: you have been wronged, and everything you made this week, an email, a proposal, a draft, is arguing back.\n"
            "Ask first: is this paragraph about the thing, or about what was done to me? With every self-defence cut, what is left?\n"
            "Where it goes wrong: reading it as swallow your anger and write calmly. Woolf does not ask Brontë to pretend; she credits her with perhaps more genius than Austen and blames what hemmed her in. The point is that anger should not decide the work.",
    },
]
