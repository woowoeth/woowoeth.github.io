# -*- coding: utf-8 -*-
"""Daily entry: Joseph Schumpeter.
Picked the old way (the queue in DAILY_QUEUE.md is finished and the next batch is not yet approved).
'Red ocean or not' (进不进红海) is one of the emptiest scenes on the Chinese side. What hangs there tells you to avoid
competition (Thiel), to be different rather than better (Porter), or to wait. None of it says that the competition that
decides things was never about price in the first place. The second chapter goes to 'I can't get people to move'
(推不动别人), where nothing yet says that resistance is part of the definition of doing something new.
Why he qualifies: one of the most influential economists of the twentieth century; his theory of innovation and the
entrepreneur (The Theory of Economic Development, 1911) and Capitalism, Socialism and Democracy (1942) made "creative
destruction" the standard account of how markets change.
The entry story is the 1911 book and the circular flow; the chapters are chapter VII and chapter XII of the 1942 book.
"""
ENTRIES = [
    {
        "c": "How the world works",
        "n": "Joseph Schumpeter",
        "slug": "schumpeter",
        "e": "Austria and the United States · 1883–1950",
        "w": "Creative destruction", "y": 1942,
        "d": "Austrian economist, born in Moravia in 1883. He studied law and economics in Vienna and was a professor at "
             "Czernowitz at twenty-six. In 1919 he was Austria's finance minister for a few months; later he ran a private "
             "bank that failed and left him in debt. From 1932 he taught at Harvard until his death. He saw the economy as a "
             "process that never stands still, driven by entrepreneurs who carry out new combinations, the new replacing "
             "the old outright. He made the phrase creative destruction famous.",
        "story":
            "In 1911, at twenty-eight, Schumpeter published The Theory of Economic Development. The economics of the day "
            "was best at describing an economy that turned the same circle every year: so much produced, so much consumed, "
            "prices as before, everything in balance. In such an economy, he said, there is no development. More people "
            "and slowly saved capital are only growth in size. Development is when someone breaks the circle from inside "
            "and combines what already exists in a new way. The person who does it he called the entrepreneur.",
        "f": [
            {"n": "New combinations come in five kinds",
             "d": "He listed what moves an economy: new consumer goods, new methods of production or transport, new markets, new sources of supply, new forms of industrial organisation. Wars and revolutions condition industrial change, he said, but they are not its prime movers.",
             "eg": "A shop that has lasted thirty years may owe it less to a new dish than to a new supplier or a move onto delivery apps."},
            {"n": "It comes in rushes",
             "d": "In a footnote he says the revolutions are not strictly incessant. They come in discrete rushes separated by spans of comparative quiet, and the quiet is the economy absorbing the last rush. Revolution and absorption together are what people call the business cycle.",
             "eg": "An industry with no big news for five years has not necessarily settled. It may be spreading the last wave through every corner."},
            {"n": "The theorist of entrepreneurs could not save his bank",
             "d": "In 1921 he became president of a private bank in Vienna. It ran into trouble, he ended up in debt, and when the bank was taken over in 1924 his resignation was a condition. He wrote that the aptitudes for doing new things are rare. Understanding the job is not the same as doing it.",
             "eg": "A professor who has studied startups for ten years will not necessarily run one better than an owner who never read a book on it."},
        ],
        "apply": "On one sheet, write the three biggest changes in your field over the last ten years. Mark each one: new product, "
                 "new method, new market, new source of supply or new organisation. Then add a line: which kind is the next one most "
                 "likely to be, and from which industry outside yours? The box you cannot fill is where your time should go.",
        "q": [
            "The economy does not turn in circles. It changes in rushes.",
            "Understanding the job is not the same as doing it.",
            "The quiet years are the economy digesting the last rush.",
        ],
        "l": ["Friedrich Hayek", "The Innovator's Dilemma", "Technological Revolutions"],
        "contrast": [
            {"n": "John Maynard Keynes", "why": "Both were born in 1883 and wrote through the same Depression. Keynes looked at the present: demand had fallen short, people had no work, and someone had to fill the gap. Schumpeter looked across decades: new products and methods arrive in rushes and replace the old, and part of every slump is the economy absorbing the last rush. One asked how to get the machine running again; the other asked how the machine gets replaced."},
        ],
    },
]
INTROS = {
    "schumpeter":
        "Austrian economist who made creative destruction famous. The competition that matters, he said, is not about price "
        "but a new thing striking at the foundations of the old; the entrepreneur's work is not inventing but getting it done",
}
SCENES = [
    ("Winning is costing too much", "Facing an opponent", [
        ("Everyone is cutting prices. Do I have to cut too?",
         [("schumpeter", "bombardment-not-a-door")]),
    ]),
    ("They said no to my plan", "Making a call", [
        ("My new way is plainly better and nobody will move.",
         [("schumpeter", "getting-things-done")]),
    ]),
]
ASKS = {
    "schumpeter/bombardment-not-a-door": "Everyone is cutting prices. Do I have to cut too?",
    "schumpeter/getting-things-done": "My new way is plainly better and nobody will move.",
}
