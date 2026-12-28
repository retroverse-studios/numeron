"""The words of the book, page by page, except for the twelve numbers, which are in numbers.txt.

Each page is (id, class, html). `@id@` in the text becomes the number of that page.
"""
from sums import CHAL, HEB, PYTH, life, name, red, steps

NELL, NELL_BORN = "Nell Archer", (1988, 4, 26)
GEORGE, GEORGE_BORN = "George Ash", (1985, 10, 19)
digits = lambda n: " + ".join(str(n))


def chain(n, stop=True):
    """51 -> '51, then 5 + 1 = 6'"""
    s = steps(n, stop)
    return ", then ".join([str(s[0])] + [f"{digits(a)} = {b}" for a, b in zip(s, s[1:])])


def date_sum(y, m, d):
    """The sum of a birth date, set out in lines."""
    def line(what, n):
        s = steps(n, False)
        how = " &nbsp; ".join(f"{digits(a)} = {b}" for a, b in zip(s, s[1:])) or "one digit already"
        return f"<tr><th>{what}</th><td>{n}</td><td>{how}</td><td><b>{s[-1]}</b></td></tr>"
    parts = [red(n, False) for n in (d, m, sum(map(int, str(y))))]
    year = f"<tr><th>Year</th><td>{y}</td><td>{digits(y)} = {sum(map(int, str(y)))}" + "".join(f" &nbsp; {digits(a)} = {b}" for a, b in zip(steps(sum(map(int, str(y))), False), steps(sum(map(int, str(y))), False)[1:])) + f"</td><td><b>{parts[2]}</b></td></tr>"
    total = sum(parts)
    rest = "".join(f" &nbsp; {digits(a)} = {b}" for a, b in zip(steps(total), steps(total)[1:]))
    return f'<table class="sum">{line("Day", d)}{line("Month", m)}{year}<tr class="all"><th>All</th><td></td><td>{" + ".join(map(str, parts))} = {total}{rest}</td><td><b>{red(total)}</b></td></tr></table>'


def letters(who, table=PYTH, only=None):
    """A name with its numbers under it."""
    cells = "".join(f'<td class="gap"></td><td class="gap"></td>' if c == " " else f'<td class="{"off" if only is not None and (c in "AEIOU") != only else ""}">{c}<b>{table[c] if only is None or (c in "AEIOU") == only else "&nbsp;"}</b></td>' for c in who.upper())
    return f'<table class="letters"><tr>{cells}</tr></table>'


def nine_columns():
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r.ljust(9)) + "</tr>" for r in ("ABCDEFGHI", "JKLMNOPQR", "STUVWXYZ"))
    return '<table class="nine"><tr>' + "".join(f"<th>{n}</th>" for n in range(1, 10)) + f"</tr>{rows}</table>"


def groups(table):
    """Which letters are worth what."""
    by = {}
    for c, v in table.items():
        by.setdefault(v, []).append(c)
    return '<table class="groups">' + "".join(f"<tr><th>{v}</th><td>{' '.join(by[v])}</td></tr>" for v in sorted(by)) + "</table>"


HEBREW = [("א", "alef", 1), ("ב", "bet", 2), ("ג", "gimel", 3), ("ד", "dalet", 4), ("ה", "he", 5), ("ו", "vav", 6), ("ז", "zayin", 7), ("ח", "chet", 8), ("ט", "tet", 9), ("י", "yod", 10), ("כ", "kaf", 20), ("ל", "lamed", 30), ("מ", "mem", 40), ("נ", "nun", 50), ("ס", "samekh", 60), ("ע", "ayin", 70), ("פ", "pe", 80), ("צ", "tsadi", 90), ("ק", "qof", 100), ("ר", "resh", 200), ("ש", "shin", 300), ("ת", "tav", 400)]
ARABIC = [("ا", "alif", 1), ("ب", "ba", 2), ("ج", "jim", 3), ("د", "dal", 4), ("ه", "ha", 5), ("و", "waw", 6), ("ز", "zay", 7), ("ح", "ḥa", 8), ("ط", "ṭa", 9), ("ي", "ya", 10), ("ك", "kaf", 20), ("ل", "lam", 30), ("م", "mim", 40), ("ن", "nun", 50), ("س", "sin", 60), ("ع", "ayn", 70), ("ف", "fa", 80), ("ص", "ṣad", 90), ("ق", "qaf", 100), ("ر", "ra", 200), ("ش", "shin", 300), ("ت", "ta", 400), ("ث", "tha", 500), ("خ", "kha", 600), ("ذ", "dhal", 700), ("ض", "ḍad", 800), ("ظ", "ẓa", 900), ("غ", "ghayn", 1000)]
worth = lambda word, table: sum(next(v for c, _, v in table if c == x) for x in word)
script = lambda table, kind: f'<ul class="script {kind}">' + "".join(f"<li><b>{c}</b>{n}<i>{v:,}</i></li>" for c, n, v in table) + "</ul>"
# the words that the text gives a number to
assert worth("חי", HEBREW) == 18 and worth("אהבה", HEBREW) == worth("אחד", HEBREW) == 13 and worth("יהוה", HEBREW) == 26
assert worth("خاك", ARABIC) + worth("مصلي", ARABIC) == 791 and worth("الله", ARABIC) == 66
assert worth("بسم", ARABIC) + worth("الله", ARABIC) + worth("الرحمن", ARABIC) + worth("الرحيم", ARABIC) == 786

LOSHU = ((4, 9, 2), (3, 5, 7), (8, 1, 6))


def loshu(date=None):
    have = "".join(map(str, date)) if date else None
    return '<table class="loshu">' + "".join("<tr>" + "".join(f"<td>{n if have is None else str(n) * have.count(str(n)) or '&nbsp;'}</td>" for n in r) + "</tr>" for r in LOSHU) + "</table>"


def pairs():
    ns = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22]
    clash = {(1, 8), (4, 5), (3, 7)}
    cell = lambda a, b: f'<td class="{"clash" if (min(a, b), max(a, b)) in clash else "same" if a == b else ""}">{red(a + b)}</td>'
    return '<table class="pairs"><tr><th></th>' + "".join(f"<th>{n}</th>" for n in ns) + "</tr>" + "".join(f"<tr><th>{a}</th>" + "".join(cell(a, b) for b in ns) + "</tr>" for a in ns) + "</table>"


# the figures that the words below rely on
nell, george = life(*NELL_BORN), life(*GEORGE_BORN)
N = {k: name(NELL, PYTH, o)[0] for k, o in (("all", None), ("heart", True), ("face", False))}
assert (nell, george) == (2, 7) and [red(N[k]) for k in ("all", "heart", "face")] == [6, 11, 4]
assert red(26 + 4 + 2 + 7 + 0 + 2) == 5 and red(name(NELL, CHAL)[0]) == 7 and red(name(NELL, HEB)[0]) == 6
assert [red(name(n)[0]) for n in ("Elizabeth", "Liz", "Betty")] == [7, 2, 9]
G = name(GEORGE)[0]

FIVE = [("Pythagorean", PYTH), ("Lo Shu", PYTH), ("Chaldean", CHAL), ("Hebrew", HEB), ("Arabic", HEB)]


def five(who):
    return '<table class="plain"><tr><th>The way</th><th>The sum</th><th>It says</th></tr>' + "".join(f"<tr><th>{n}</th><td>{chain(name(who, t)[0])}</td><td><b>{red(name(who, t)[0])}</b></td></tr>" for n, t in FIVE) + "</table>"


def year_table():
    return '<table class="years"><tr><th></th>' + "".join(f"<th>{n}</th>" for n in range(10)) + "</tr>" + "".join(f"<tr><th>{d}_</th>" + "".join(f"<td>{red(sum(map(int, str(d * 10 + n))), False)}</td>" for n in range(10)) + "</tr>" for d in range(191, 204)) + "</table>"


def before(means):
    glance = "".join(f'<li class="n{n}"><b>{n}</b> {t}<span>page @n{n}@</span></li>' for n, t in means.items())
    return [
        ("cover", "cover", '<h1>NUMERON</h1><p class="sub">Adding people up</p><p class="by">A book for beginners</p>'),
        ("mine", "mine", '<div><h2>This book belongs to</h2><p class="line"></p><h2>whose number is</h2><p class="box"></p><p>If you do not know yet, it will take you three minutes. Turn to page @start@.</p></div>'),
        ("contents", "contents", "<h2>What is in it</h2>@CONTENTS@"),
        ("start", "", f"""<h2>Three minutes</h2><p>Numerology is adding up. You add up a birthday, or a name, until there is one digit left, and then you look up what the digit is supposed to mean. If you can do 7 + 5, you can do all of it.</p>
<p>Here is a birthday. It is 14 July 1987, and it belongs to nobody in particular.</p>{date_sum(1987, 7, 14)}
<h3>Now do yours</h3><ol><li>Write down the day, the month and the year, as numbers.</li><li>Add up the digits of each one. If you get two digits, add those up as well.</li><li>Add the three answers together, and bring that down in the same way.</li><li>If the last sum comes to <b>11</b> or <b>22</b>, stop there. Those two are kept.</li></ol>
<p>The number at the end is called your <b>Life Path</b>. It is the one that people mean when they say "I am a five". Look it up on the next page.</p>"""),
        ("glance", "glance", f"<h2>What you are, apparently</h2><ul>{glance}</ul><p>Each of them has four pages of its own, where it says these things at more length.</p>"),
        ("work", "work", f'<h2>Room for sums</h2><p>Do somebody else’s as well. You will want to compare.</p>' + "".join(f'<table class="blank"><tr><th>Who</th><td colspan="2"></td></tr><tr><th>Day</th><td></td><td class="small"></td></tr><tr><th>Month</th><td></td><td class="small"></td></tr><tr><th>Year</th><td></td><td class="small"></td></tr><tr><th>All</th><td></td><td class="small big"></td></tr></table>' for _ in range(3))),
        ("read", "", """<h2>How to read a number</h2><p>In this book, each number has three sides.</p>
<p><b>Light</b> is what it is good at. <b>Truth</b> is what it stands for, in the old tradition. <b>Shadow</b> is the same good thing when there is too much of it. That is the part your friends will read aloud.</p>
<p>Read all three. A lot of books give you the light and leave it there, and then every number comes out as a kind of angel.</p>
<h3>Do not believe it. Try it on</h3><p>Read it as you would try on a hat. Some of it fits, and some of it is not you at all. The useful part is when you find out why.</p>
<ul><li>Which line made you smile? Say it out loud.</li><li>Which one made you cross? Read that one twice.</li><li>What is missing? Then you have said something about yourself, and nobody had to add anything up.</li></ul>
<h3>There are no bad ones</h3><p>There is no unlucky number here, and no best one. An 8 is not richer than a 2. A 22 will sometimes tell you that it is rare. So is a 2: about one birthday in 27.</p>"""),
        ("not", "", """<h2>What it will not do</h2><p>It will not tell you what is going to happen. There is no scientific evidence that a birthday or a name says anything about who you are, or about next Thursday. The sums are real. What the numbers mean is a tradition, and people made it up, and went on making it up.</p>
<p>So do not use this book to choose a house, a doctor, a job or a husband. Do not use it to get rid of one either.</p>
<h3>What it is good for</h3><ul><li>It is a way to start talking. It is easier to say "it says here that you never ask for help" than to say it yourself.</li><li>It makes you think about one thing at a time, and there are only twelve.</li><li>The adding up is interesting in its own right. Look at pages @nines@ to @trap@, when you are in the mood.</li></ul>
<h3>If somebody is really worried</h3><p>Shut the book. Ask how they are, and listen. If it is serious, help them to find a person whose job it is.</p>"""),
        ("date", "", f"""<h2>The day you were born</h2><p class="part">Part one: the birthday</p><p>You have done the big one already. The birthday has some smaller ones in it.</p>
<h3>The Birthday number</h3><p>Take the day of the month by itself, and bring it down. Somebody born on the 26th is an <b>8</b>, as 2 + 6 = 8. It is said to be a gift that you came with. The Life Path is the road, and this is what you had in your pocket.</p>
<table class="plain"><tr><th>Number</th><th>Born on the</th></tr>{"".join(f'<tr><th>{n}</th><td>{", ".join(str(d) for d in range(1, 32) if red(d) == n)}</td></tr>' for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22))}</table>
<p>The lists are not the same length. There are four chances to be a 1 and only one to be a 22, and that is because of the calendar and nothing else.</p>"""),
        ("ways", "", f"""<h2>Two ways to add up</h2><p>Sooner or later somebody will tell you that you have done it wrong. This is why.</p>
<p>Meet Nell Archer, who will be helping us for the rest of the book. She was born on 26 April 1988.</p>
<h3>Bit by bit</h3>{date_sum(*NELL_BORN)}
<h3>All in one go</h3><p>2 + 6 + 4 + 1 + 9 + 8 + 8 = 38, and 3 + 8 = <b>11</b>.</p>
<p>So Nell is a 2 in this book, and an 11 in the one next to it on the shelf. Both of them are adding correctly.</p>
<p>Without the stop at 11, 22 and 33 there would be no difference at all, since both ways come down to the same digit. It is the stopping that does it. We tried every birthday from 1930 to 2015, and about one in seven came out differently.</p>
<p>This book adds bit by bit, and so does NUMERON. Choose one way and keep to it. It is not fair to do both and take the one you like.</p>"""),
        ("year", "", f"""<h2>What sort of year is it?</h2><p>This one changes. Take your day and your month, as they are, and the digits of <i>this</i> year. Add them up, and bring it down.</p>
<p>For Nell, in 2027: 26 + 4 + 2 + 0 + 2 + 7 = 41, and 4 + 1 = <b>5</b>. It is a 5 year, a year when things move.</p>
<h3>Months and days</h3><p>For your month, add the number of the month to the number of your year. For your day, add the day of the month to that. Bring it down each time. In June, Nell has 5 + 6 = <b>11</b>. On 9 June she has 11 + 9 = 20, and that is a <b>2</b>.</p>
<p>So she has a number for every day. Nobody should look at it before breakfast.</p>
<h3>Every nine years</h3><p>The years go up by one, and after nine they begin again. It is meant to be like a garden:</p>
<ul class="tight"><li><b>1 to 3</b> &nbsp;Dig, wait, and see something come up.</li><li><b>4 to 6</b> &nbsp;Work, change it all round, and look after it.</li><li><b>7 to 9</b> &nbsp;Sit and think, bring it in, and clear the ground.</li></ul>
<p>You could tell that story about any nine years. Try it with the last nine of yours. Then begin somewhere else, and try it again.</p>"""),
        ("house", "", f"""<h2>Numbers on doors</h2><p>People do this with houses as well. Take the number on the door and bring it down. Number 47 is 4 + 7 = 11. Number 128 is 1 + 2 + 8 = 11, and so is number 29. The street is full of them.</p>
<p>If you live in a flat, use the number of the flat. That is the door you walk in at.</p>
<p>There is a line about houses for each number, so do your own, and then the one where you grew up. Then do the neighbours’.</p>
<h3>What else has a number?</h3><p>Everything has. Try a telephone number, a bus, the score in last night’s match, and the price of the shoes. You will find that they all mean something. That ought to make you a little suspicious, and it is a good thing to know about numbers.</p>
<h3>A house with a name</h3><p>If the gate says Rose Cottage, then add up the letters. That is the next part of the book but one, and it begins on page @letters@.</p>
<p>But first, here they are.</p>"""),
        ("twelve", "twelve", """<div><h2>The numbers</h2><p class="part">Part two</p><p>One to nine, and the three that some people do not add up any further.</p>
<p>The first two pages are what it means. The next two are what it means in different places, and something about the number itself. That part is arithmetic, so it is true on Thursdays as well.</p></div>"""),
    ]


def after():
    e = "Elizabeth"
    return [
        ("letters", "", f"""<h2>Every letter has a number</h2><p class="part">Part three: the name</p><p>Write out the alphabet in rows of nine. That is the whole secret. Each letter is worth the number at the top of its column.</p>{nine_columns()}
<p>Now write down a name, put the numbers under it, and add them up.</p>{letters(NELL)}
<p>That comes to {chain(N["all"])}. So Nell’s name is a <b>6</b>.</p>
<p>It is called the <b>Name</b> number here. Other books call it the Expression, or the Destiny. It is said to be what you can do, and the Life Path is where you are going to have to do it.</p>
<h3>Spaces and accents</h3><p>Leave out the spaces, the hyphens and the apostrophes. Treat é as e, and ø as o. If you have a number in your name, count it as itself, and tell us how you came by it.</p>"""),
        ("heart", "", f"""<h2>Heart and face</h2><p>There are two more numbers inside a name. You take it to pieces.</p>
<h3>The heart</h3><p>Add up the vowels only: A, E, I, O and U. They are the soft part, that you can sing. This is said to be what you want, whether or not you have mentioned it. Books call it the Heart’s Desire, or the Soul Urge.</p>{letters(NELL, PYTH, True)}
<p>That is {N["heart"]}, and it stops there. Nell’s heart is an <b>11</b>.</p>
<h3>The face</h3><p>Then add up all the others. They are the hard part, that knocks on the door. This is what people see first. Books call it the Personality.</p>{letters(NELL, PYTH, False)}
<p>That is {chain(N["face"])}. Nell’s face is a <b>4</b>.</p>
<p>So she looks like somebody who has brought a spare fuse. Inside, she had a feeling about this.</p>
<h3>It checks itself</h3><p>The heart and the face must add up to the name: {N["heart"]} + {N["face"]} = {N["all"]}. If they do not, you have dropped a letter.</p>"""),
        ("why", "", f"""<h2>What about Y?</h2><p>This has kept people busy for a hundred years. In this book, and in NUMERON, Y is always a consonant. It goes with the face.</p>
<p>That is hard on a <b>Lynn</b>. She has a face, and no heart at all. So other books say that Y is a vowel when it sounds like one, as in Lynn and Mary, and not when it does not, as in Yolanda. Some of them have rules for W.</p>
<p>If your name has a Y in it, do it both ways. The name does not change, since every letter is in there somewhere. Only the heart and the face do.</p>
<h3>The letter you have most of</h3><p>Count how many times each number turns up under a name. Nell Archer has three 5s and three 3s, and one or two of some others. The one you have most of is called your <b>Hidden Passion</b>. Hers are travelling, and making things. She has both, and so do a lot of people, because E is worth 5 and English is full of it.</p>
<h3>And the ones you have none of</h3><p>Nell has no 2, 4, 6 or 7. Some books call those lessons that you came here to learn. A short name has more of them. It does seem rough on anybody called Al.</p>"""),
        ("which", "", f"""<h2>Which name?</h2><p>Most books want the one on your birth certificate, all of it, with the middle names. They say that it is the one you came with.</p>
<p>But look at what happens to one person in one day.</p>
<table class="plain"><tr><th>Who is asking</th><th>The name</th><th>The sum</th><th></th></tr>{"".join(f"<tr><td>{w}</td><td>{n}</td><td>{chain(name(n)[0])}</td><td><b>{red(name(n)[0])}</b></td></tr>" for w, n in (("The bank", e), ("Her friends", "Liz"), ("Her granny", "Betty")))}</table>
<p>At the bank she asks why. With her friends, she listens. At her granny’s she gives it all away. That is not a bad description of anybody.</p>
<p>So do more than one. The birth name is said to be what you started with, and the name you use is what you have made of it.</p>
<h3>If you changed it</h3><p>Then you have two, and one of them you chose. Use that one. You will hear people say that the first is the real one. It is your name, so you can tell them which it is.</p>
<h3>Changing it on purpose</h3><p>People have been charged money for a luckier spelling. It costs nothing to add up a name, and an extra N will not bring you anything except letters addressed to the wrong person.</p>"""),
        ("grown", "", f"""<h2>Some extras</h2><h3>The grown-up number</h3><p>Add your Life Path to your Name, and bring it down. This is the <b>Maturity</b> number, and it is supposed to arrive at about the time that you begin to enjoy gardening programmes. Nell’s is 2 + 6 = <b>8</b>. She has started a list.</p>
<h3>Owing something</h3><p>Look at the two-digit numbers that you went through on the way down. Four of them have a bad name. Some books call them debts, left over from another life.</p>
<table class="plain"><tr><th>13</th><td>on to 4</td><td>You took short cuts. Now do it properly.</td></tr><tr><th>14</th><td>on to 5</td><td>You overdid it. Now stop at one.</td></tr><tr><th>16</th><td>on to 7</td><td>You were proud. There will be a banana skin.</td></tr><tr><th>19</th><td>on to 1</td><td>You never asked for help. Now you must.</td></tr></table>
<p>Plenty of people pass through one of these. If you do, it only means that your letters came to 13 and not to 22. There is nothing to pay.</p>
<h3>Master numbers</h3><p>These are 11, 22 and 33. Many modern books stop there and add no further, and so do we. They are meant to be the same as a 2, a 4 and a 6, but louder, and harder to live with. Some older ways do not use them at all. If yours bothers you, go on adding.</p>"""),
        ("fives", "", f"""<h2>Five old ways</h2><p class="part">Part four: other people’s sums</p><p>All of that was one way of doing it. There are others, from different places, and they give the letters different numbers. NUMERON does five. Here is Nell in all of them.</p>{five(NELL)}
<p>Four of them agree, and it is not a miracle. A is 1 in all of those, B is 2, and so on. In the Hebrew and Arabic ways the later letters are worth 10, 20 and 100, but a nought adds nothing when you bring it down. The Chaldean one goes its own way.</p>
<p>They can still disagree about where to stop. If one way passes through 11 and another does not, then you get an 11 and a 2.</p>
<h3>Whichever way, it is English</h3><p>The Hebrew and Arabic ways were made for Hebrew and Arabic. Doing them with an English name is a game that we play with the alphabet. The real thing is a good deal older, and the next pages are about that as well.</p>"""),
        ("choose", "", f"""<h2>Which one is right?</h2><p>People ask this. Nobody has ever found a way to tell, because that would mean checking what the numbers say against what happens. When they disagree, they cannot all be right. They can all be good company.</p>
<h3>How to choose</h3><p>Choose before you see the answer. Once you have seen it, you will like the one that says you are clever.</p>
<ul><li>If you are starting, use the <b>Pythagorean</b>. It is the one that most English books mean.</li><li>If you like the sound of things, try the <b>Chaldean</b>.</li><li>If you read Hebrew or Arabic, use your own letters. You will find that people have been there before you.</li><li>If you would sooner have a picture than a digit, go to the <b>Lo Shu</b>.</li></ul>
<h3>For a birthday it makes no odds</h3><p>Letters are where they differ. By the sums in NUMERON, a birth date comes out the same in all five.</p>
<h3>A thing to try</h3><p>Do your own name in the Chaldean way and in the Pythagorean way, and read both numbers. Decide which is more like you. Then ask somebody who knows you. You may not get the same answer, and that is worth more than either of the numbers.</p>"""),
        ("pyth", "", f"""<h2>Pythagorean</h2><p class="part">The rows of nine</p>{nine_columns()}
<p>This is the one you know by now. It has the name of Pythagoras on it, who lived in the sixth century BC, and whose followers thought that number was underneath everything. They had odd numbers and even ones for opposites, and they found out that the notes of a string go by simple fractions. That last part is true. Press a string down half way along, and it plays the same note, higher.</p>
<h3>But did he do this?</h3><p>He cannot have made this table. It is the English alphabet, and it was not there yet. He left no writings, and the fullest accounts of his life were written more than 700 years after he died.</p>
<h3>Where it does come from</h3><p>Mostly from America, in the early 1900s. Mrs L. Dow Balliett taught it in Atlantic City, New Jersey, and she is usually given the credit for its modern shape. The word <i>numerology</i> does not turn up in English until about 1907.</p>
<p>So it is about as old as the teddy bear. It is none the worse for that.</p>"""),
        ("chal", "", f"""<h2>Chaldean</h2><p class="part">It goes by the sound</p><p>In this one the letters do not go in order. They are said to go by how they sound. And no letter is worth 9, because 9 is holy, or because somebody liked it better that way.</p>{groups(CHAL)}
{letters(NELL, CHAL)}<p>That comes to {chain(name(NELL, CHAL)[0])}. So Nell is a <b>7</b> here, and asks why.</p>
<h3>Two things are different</h3><p>Chaldean books want the name you are known by, and not the one on the certificate. They also like to look at the two-digit number before you bring it down. Nell’s is 34, so she would have two things to read.</p>
<h3>Is it from Babylon?</h3><p>The Chaldeans were a people of Babylonia, and good at the stars. The table is often said to be theirs. We looked for good evidence of that, and did not find any. It was made popular by a palm reader called Cheiro, in a book of 1926. He was born William Warner, in Dublin.</p>"""),
        ("heb", "", f"""<h2>Hebrew letters</h2><p class="part">Gematria</p><p>In Hebrew, letters were used as numbers, so every word was a sum before anybody tried to make it one.</p>{script(HEBREW, "he")}
<p>The word for life, <span class="he">חי</span>, comes to 8 + 10 = <b>18</b>. That is why 18 is thought lucky, and why people give presents of money in eighteens.</p>
<p>The word for love, <span class="he">אהבה</span>, comes to 13, and so does the word for one, <span class="he">אחד</span>. Together they are 26, and 26 is the number of the name of God.</p>
<h3>What it is for</h3><p>It is a way to read. If two words come to the same number, you put them side by side and ask what they have to say to each other. Scholars have done this with the Bible for many centuries, and people still do. It belongs to their faith, and it is not about whether you will be good with money.</p>"""),
        ("ara", "", f"""<h2>Arabic letters</h2><p class="part">Abjad</p><p>The first four letters, in this old order, are alif, ba, jim and dal. Say them quickly and you have the name.</p>{script(ARABIC, "ar")}
<p>Before the figures that we all use now, people did their arithmetic with these. In Arabic today they are mostly for lists, as we might write (a), (b) and (c). In the west of North Africa, six of the letters have different numbers.</p>
<h3>A date in a poem</h3><p>If letters are numbers, you can hide a year in a sentence. The poet Hafez is buried at Shiraz, in a place called Musalla. The words on his tomb, <span class="ar">خاك مصلى</span>, <i>the earth of Musalla</i>, are also a sum. They come to <b>791</b>, and that is the year they give for his death, by the Islamic calendar. It was 1389 or 1390 by ours.</p>"""),
        ("losh", "", f"""<h2>Lo Shu</h2><p class="part">The square on the turtle</p>{loshu()}
<p>Add up any row, any column, or either slope. It is always <b>15</b>. Turned round, or in a mirror, it still works. There is no other way to do it with the numbers from 1 to 9.</p>
<p>The story is that there was a great flood in China. A turtle climbed out of the river Luo, and it had this on its shell, in dots. It was certainly known there by about AD 80.</p>
<h3>Put yourself in it</h3><p>Some people write their birth date in it. Each digit goes in its own place, and noughts are left out. Here is Nell, 26 4 1988:</p>
{loshu(NELL_BORN)}
<p>The top row is said to be the head, the middle one the heart, and the bottom one the hands. Nell has a full head and full hands, and nothing in between.</p>
<p>Everybody born in the 1900s has a 1 and a 9. Nobody is supposed to mention it.</p>"""),
        ("base", "", f"""<h2>If we had eight fingers</h2><p>We count in tens because we have ten fingers. It could have gone another way.</p>
<p>Suppose that we had eight. We should count 1, 2, 3, 4, 5, 6, 7, and then write 10 for eight, as we would have run out of hands. Thirteen would be a ten and a five over, so we should write it 15.</p>
<p>Now bring thirteen down. With our fingers, it is 1 + 3 = <b>4</b>. With eight of them, it is 1 + 5 = <b>6</b>. It is the same thirteen eggs.</p>
<p>So a digit is a fact about our hands as much as about the eggs. The Maya counted in twenties, and by their figures you would have had another number altogether.</p>
<h3>And if it were another year?</h3><p>The year is counted from somewhere, too. The year 2000 was 1420 to 1421 in the Islamic calendar and 5760 to 5761 in the Jewish one. The baby would have been the same baby.</p>
<h3>Does it matter?</h3><p>Only if you thought that the universe was doing the adding. If you know that it is us, then it is a very good game, and all of it was made by hand.</p>"""),
        ("two", "", f"""<h2>You and somebody else</h2><p class="part">Part five: more than one of you</p><p>Find both of your Life Paths. Then look three ways.</p>
<h3>Are they the same?</h3><p>Then you will understand each other, and want the same chair.</p>
<h3>Do they clash?</h3><p>By tradition, three pairs do. They are <b>1 and 8</b>, who both want to drive. <b>3 and 7</b> are next, as one wants to talk and the other was reading. Then there are <b>4 and 5</b>, who have packed very different bags. Plenty of people like that have been married for fifty years. They will tell you about it.</p>
<h3>What do they make?</h3><p>Add them together and bring it down. That is the number of the two of you, and you can read it like any other. It is what you are like when you are both in the room.</p>
<p>Nell is a 2, and her friend George Ash is a 7, as he was born on 19 October 1985. They make 2 + 7 = <b>9</b>. So she listens, he asks why, and between them they give away all the biscuits.</p>
<h3>It is not a score</h3><p>There is no such thing as 83 per cent. Do not break up with anybody over this. Do not get back together with anybody over it either.</p>"""),
        ("pairs", "", f"""<h2>Every pair</h2><p>Find yours along the top, and the other person’s down the side. The dark ones are the pairs that are supposed to clash. The pale ones are the same number twice.</p>{pairs()}
<h3>What the two of you are for</h3><ul class="two"><li><b>1</b> Starting things. Somebody must finish.</li><li><b>2</b> Being together, and not saying much.</li><li><b>3</b> Giving parties.</li><li><b>4</b> Putting up shelves.</li><li><b>5</b> Going away for the weekend.</li><li><b>6</b> Having people to stay.</li><li><b>7</b> Talking until two in the morning.</li><li><b>8</b> Running a shop.</li><li><b>9</b> Taking in strays.</li><li><b>11</b> Knowing what the other is thinking.</li><li><b>22</b> Doing up a ruin.</li><li><b>33</b> Being everybody’s aunts.</li></ul>
<p>If you do not like yours, you could still put up a shelf.</p>"""),
        ("tale1", "tale", f"""<h2>A whole reading</h2><p class="part">Told from start to finish</p><p>It is raining, and Nell is at George’s kitchen table. She has two sisters. For eleven years she has booked the family holiday, and now she wants to go to Portugal by herself. She has not told them.</p>
<p>"Do my numbers," she says.</p>
<p>George gets a pencil. He asks her what the question is, and she says that there is no question. He waits.</p>
<p>"All right," she says. "Am I allowed to go?"</p>
<p>He writes that at the top, and the birthday under it, 26 April 1988.</p>
{date_sum(*NELL_BORN)}
<p>"You are a 2," he says. "<i>Listens.</i>" He finds the page and reads her the light. She looks pleased. Then he reads her the shadow. <i>You said that you did not mind. You did mind.</i></p>
<p>"That is not fair," says Nell. She takes the book from him and reads it again.</p>"""),
        ("tale2", "tale", f"""<p class="cont">He does the name next. It comes to {N["all"]}, and that is a <b>6</b>.</p>
<p>"<i>Looks after people,</i>" he reads. "It says that you should let somebody else make the tea."</p>
<p>"Then make the tea," says Nell. While he is up, she does the vowels herself, and gets 11. She adds it up again. It is still 11.</p>
<p>"<i>You want to be understood without having to explain,</i>" she reads out. "<i>It would save time if you explained.</i>"</p>
<p>Nobody says anything for a bit. The kettle does.</p>
<p>"And the face is a 4," says George, over his shoulder. "People think that you are the grown-up. They have given you the keys."</p>
<table class="plain"><tr><th>Life Path</th><td><b>2</b></td><td>Listens</td></tr><tr><th>Name</th><td><b>6</b></td><td>Looks after people</td></tr><tr><th>Heart</th><td><b>11</b></td><td>Has a feeling about this</td></tr><tr><th>Face</th><td><b>4</b></td><td>Builds</td></tr><tr><th>The year, 2027</th><td><b>5</b></td><td>Travels</td></tr></table>
<p>He puts the cups down and looks at the list. This is the part that no table will do for you. You have to look at them all together, and say what you see.</p>"""),
        ("tale3", "tale", """<p class="cont">"There is a 2, and a 6, and a 4," says George. "That is a person who sees what everybody needs, and then does it, and looks as if it was no trouble."</p>
<p>"And the 11?"</p>
<p>"That is the one that is waiting for them to notice."</p>
<p>Nell drinks her tea. "They think that I like it," she says. "Booking everything."</p>
<p>"Have you told them that you do not?"</p>
<p>"I said that I did not mind."</p>
<p>George turns back to the 2, and taps it with the pencil. He is a 7, and he likes to have it in writing.</p>
<p>Then he does her year, and it comes to 5, <i>a year when things move</i>. Nell laughs, since it is exactly what she wanted it to say. "So the numbers say that I can go," she says.</p>
<p>"They would have said something," says George. "If it had been a 4, it would have told you to fix the roof, and you would have gone all the same. You asked if you were allowed. Who were you asking?"</p>
<p>She rings her sisters from the hall. It takes four minutes. One of them says that she has never much liked the holiday either.</p>"""),
        ("tale4", "", """<h2>What George did</h2><p>He did not tell her anything that she did not know. It is worth seeing how.</p>
<ul class="steps"><li><b>He asked for the question.</b> She said that there was none, and he waited. That was most of the reading.</li><li><b>He did the sums where she could see them.</b> There is nothing to hide, and people like to find their own mistakes.</li><li><b>He read out the shadow as well.</b> She argued with it, and that is how they found the thing.</li><li><b>He let her do one.</b> She read out the hard part herself.</li><li><b>He looked at them together.</b> Four numbers are four words. The reading is the sentence that you make out of them.</li><li><b>He did not say that the numbers had decided.</b> When she tried to say so, he gave it back to her.</li></ul>
<h3>How to put them together</h3><p>Look for two that agree. Nell’s 2 and 6 both look after somebody. Then look for one that does not fit in, like the 11. Ask what it is doing there. That is nearly always where the talking starts.</p>"""),
        ("others", "", """<h2>Reading for other people</h2><p>Sooner or later somebody will see the book and say "do me". This is how to do it and stay friends.</p>
<h3>Say it with a question mark</h3><p>"Do you find it hard to ask for help?" is something they can answer. "You find it hard to ask for help" is something they have to put up with.</p>
<h3>Do not</h3><ul><li>tell anybody what is going to happen to them. You do not know.</li><li>tell them what to do. They will do it, and then it will be your fault.</li><li>do the sums for somebody who is not there, and then report back.</li><li>say anything at all about whether anyone is ill, or expecting, or being cheated on.</li><li>charge them for a new spelling.</li></ul>
<h3>Mind the birthday</h3><p>A full name and a date of birth are what a bank asks for. If you write somebody’s down, give them the paper afterwards.</p>
<h3>And when it goes well</h3><p>They will say, "how did it know that?" It did not. They told you, and you were listening. It is nice to say so.</p>"""),
        ("nines", "", """<h2>Why it works</h2><p class="part">Part six: the sums themselves</p><p>This is about the arithmetic, and that part really does work.</p>
<p>When you bring a number down to one digit, you are throwing out nines. What is left is what remains when you divide by nine.</p>
<h3>Why?</h3><p>Think of 47. It is four tens and seven ones. But a ten is a nine and a one. So it is four nines, and four ones, and seven ones. Throw away the nines, and you have 4 + 7. That is what adding the digits does. A hundred is ninety-nine and one, so it works for those too, and for all the others.</p>
<table class="plain"><tr><td>47 ÷ 9 = 5, and <b>2</b> over</td><td>4 + 7 = 11, and 1 + 1 = <b>2</b></td></tr><tr><td>128 ÷ 9 = 14, and <b>2</b> over</td><td>1 + 2 + 8 = 11, and 1 + 1 = <b>2</b></td></tr><tr><td>36 ÷ 9 = 4, and <b>0</b> over</td><td>3 + 6 = <b>9</b></td></tr></table>
<p>If nothing is left over, you get a 9 and not a nought. It is the same thing. The nine has thrown itself out.</p>
<p>So your Life Path is what is left of your birthday when you have taken away all the nines. We did not say that it was romantic.</p>"""),
        ("cast", "", """<h2>Checking the bill</h2><p>Before there were calculators, people used this to check long sums. It is called <b>casting out nines</b>. There is a description of it in an Indian book of about AD 950.</p>
<p>You want to know if 347 × 26 is really 9,022.</p>
<table class="plain"><tr><th>347</th><td>3 + 4 + 7 = 14, 1 + 4</td><td><b>5</b></td></tr><tr><th>26</th><td>2 + 6</td><td><b>8</b></td></tr><tr><th>5 × 8</th><td>40, 4 + 0</td><td><b>4</b></td></tr><tr><th>9,022</th><td>9 + 0 + 2 + 2 = 13, 1 + 3</td><td><b>4</b></td></tr></table>
<p>They match, so it is probably right. If they had not, it would certainly have been wrong. It works for adding and taking away as well.</p>
<h3>What gets past it</h3><p>It cannot see two digits that have changed places. If you had written 9,202, it would have said yes. It also misses any mistake of exactly nine, or eighteen, and so on. So about one wrong answer in nine will get by, if you make your mistakes at random.</p>
<p>It is not a bad thing to remember about digit sums. They will tell you that something is wrong. They will not promise that it is right.</p>"""),
        ("magic", "", """<h2>Three tricks</h2><h3>The missing digit</h3><p>Ask a friend to write down any big number, such as 5,283. They jumble up the digits to make another, 2,385, and take the smaller from the larger: 2,898. Now they cross out one digit, but not a nought, and read you the others.</p>
<p>They say "two, eight, eight". You add those: 18. You want the next nine up, 27, so the missing digit is <b>9</b>. If they had said "eight, nine, eight", that is 25, and it needs a <b>2</b>.</p>
<p>It works because taking one from the other gets rid of everything but nines.</p>
<h3>One thousand and eighty-nine</h3><p>Write 1089 on a piece of paper, and put it under the teapot. Ask for a number with three digits, where the first is at least two more than the last. Say 752. Turn it round and take it away: 752 − 257 = 495. Turn that round, and add: 495 + 594 = 1089. Lift the teapot.</p>
<h3>A hole that numbers fall into</h3><p>Take four digits that are not all the same. Put them in order, largest first and then smallest first, and take one from the other. Do it again with the answer. With 1987 you get 9871 − 1789 = 8082, then 8820 − 0288 = 8532, and then 8532 − 2358 = <b>6174</b>. It stays there for ever. It never takes more than seven goes. D. R. Kaprekar, a schoolteacher in India, found it in the 1940s.</p>"""),
        ("trap", "", """<h2>How to find a sign</h2><p>Here are some true things. The speed of light, in metres a second, comes down to 1. The four digits of 6174 add up to 18, and 1 + 8 = 9. There are 108 beads on a Hindu or Buddhist string of prayer beads, and that is 9 as well. The Great Fire of London was in 1666, which is 19, and 10, and 1.</p>
<p>You could write a mysterious book with that. It would leave out all the ones that came to 4.</p>
<h3>The odds</h3><p>There are only nine digits to land on, or eleven or twelve if you stop at the master numbers. So any two things you like have about one chance in nine of matching. You know hundreds of things. Look for an hour and you will have a notebook full of them.</p>
<h3>And you can always stir it</h3><p>If a name does not come out, there is a middle name, a nickname, and Y. If a date does not, there is another way to add. If that fails, there are four more tables in this very book.</p>
<h3>Eleven past eleven</h3><p>People say that they keep seeing 11:11 on the clock. They see 10:47 as often, but nobody has ever rung a friend about it.</p>
<p>We are very good at finding patterns. It is how we find our friends in a crowd. It does go off by itself now and then.</p>"""),
        ("old", "", """<h2>Where it comes from</h2><h3>When letters were numbers</h3><p>The Greeks, the Jews and the Arabs all wrote their numbers with the letters of the alphabet. So every word had a total, whether it wanted one or not, and people noticed.</p>
<p>It is older than that, even. In the eighth century BC, King Sargon II of Assyria put up an inscription to say that he had built a wall 16,283 cubits long, <i>to match the number of his name</i>. Nobody is quite sure how he added it up.</p>
<h3>On a wall in Pompeii</h3><p>Somebody wrote this, in Greek, before the volcano went off in AD 79: <i>I love her whose number is 545.</i></p>
<p>We do not know who she was. You can see why it was good. She could work out that it was about her, and her father would have had to do some adding.</p>
<h3>Then the magicians</h3><p>In the 1500s Cornelius Agrippa, who wrote about magic, set out our own alphabet in rows, with the numbers from 1 to 9, then the tens and then the hundreds. The word for it then was <i>arithmancy</i>.</p>
<h3>And then us</h3><p>The rows of nine, the Life Path and the rest belong to the 1900s. You can tell the age of a table by its planets. Uranus was found in 1781, Neptune in 1846 and Pluto in 1930, so no ancient person ever gave one to a number.</p>"""),
        ("works", "", """<h2>Why does it feel true?</h2><p>In 1948 a psychologist, Bertram Forer, gave his 39 students a personality test. A week later he handed each of them a private description. He asked how well it fitted, from 0 to 5. They were impressed. The average was 4.3.</p>
<p>They had all been given the same page. He had put it together from an astrology book from a news-stand.</p>
<p>It is called the <b>Barnum effect</b>, after the circus man. It works because the sentences are kind, and wide, and somebody has told you that they are yours. We are good at finding ourselves in things.</p>
<h3>And this book?</h3><p>This book does it too. Look at the 6: <i>you gave advice, and nobody had asked</i>. Is there anybody that it is not true of?</p>
<h3>Try it yourself</h3><p>Do somebody’s number. Then read them the page for a different one, as if it were theirs. Watch them nod. Tell them afterwards, and pour them something.</p>
<h3>So why do it?</h3><p>Because it gave you an excuse to ask. Because for ten minutes, you thought about whether you are any good at being helped. The digits did not know a thing about you. You did.</p>"""),
        ("games", "", """<h2>Games</h2><h3>Whose is it?</h3><p>For four or more. Everybody works out their Life Path in secret and writes it on a slip. Put them in a hat. Take one out, read the shadow aloud, and everybody points at somebody. The person who gets pointed at most must read out their own.</p>
<h3>Number of the day</h3><p>For one. Work out your day, on page @year@. Decide at breakfast what it would mean for the dullest possible Tuesday. Look out for it.</p>
<h3>Find a name</h3><p>For two, with a pencil each. Pick a number. The first to think of a girl’s name, a boy’s name and a kind of cheese that come to it has won. Edam is a 5.</p>
<h3>Down to four</h3><p>For the car. Somebody says a number, and everybody counts letters until they come to four, as on page @f4@. The person who gives the number with the longest road wins. Twenty-three is a good one.</p>
<h3>The street</h3><p>For a walk. Bring down the numbers on the doors as you pass them. By the end of the road you will be able to do it without thinking, and the postman will be wondering about you.</p>"""),
        ("tables", "", f"""<h2>Quick sums</h2><p>The first steps, done for you. Take a digit from each table, and add up the three.</p>
<h3>The day</h3><table class="years"><tr><th></th>{"".join(f"<th>{n}</th>" for n in range(10))}</tr>{"".join(f"<tr><th>{'' if t == 0 else t}_</th>" + "".join(f"<td>{red(t * 10 + n, False) if 0 < t * 10 + n < 32 else ''}</td>" for n in range(10)) + "</tr>" for t in range(4))}</table>
<h3>The month</h3><table class="years"><tr>{"".join(f"<th>{m}</th>" for m in "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}</tr><tr>{"".join(f"<td>{red(m, False)}</td>" for m in range(1, 13))}</tr></table>
<h3>The year</h3>{year_table()}
<p>For 1988, look along the row 198_ until you are under the 8. It says 8.</p>"""),
        ("own", "own", """<h2>People I have added up</h2><table class="people"><tr><th>Who</th><th>Born</th><th>Life</th><th>Name</th><th>Heart</th><th>Face</th></tr>""" + "<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>" * 16 + "</table><p>Ask them first. They may not want their age in it.</p>"),
        ("about", "", """<h2>About this book</h2>
<p>NUMERON is made by RetroVerse Studios with the help of generative AI models, under the direction of Michael Borck. The models wrote the words of this book, and the program that lays out its pages, does its sums and draws its pictures. Michael had the idea for NUMERON, and asked for a beginner’s book. The full account is at <a href="https://github.com/retroverse-studios/numeron/blob/main/AI-USE.md">github.com/retroverse-studios/numeron</a>.</p>
<p>Mistakes may remain. If you find one, please <a href="https://github.com/retroverse-studios/numeron/issues">open an issue or send a pull request</a>.</p>
<p>NUMERON does all of these sums for you, at <a href="https://numeron.retroverse.studio/">numeron.retroverse.studio</a>. No account is needed, and no server gets your name or your birthday. There is a small one for the Atari 2600 at <a href="https://numeron-2600.retroverse.studio/">numeron-2600.retroverse.studio</a>, and both belong to <a href="https://fortune.retroverse.studio/">the Fortune Machines</a>.</p>
<p>Where the history comes from is listed at the end of <a href="https://numeron-2600.retroverse.studio/manual.html">the Atari version’s manual</a>. For this book we also used Wikipedia on isopsephy, abjad numerals, chronograms, the Luoshu square and casting out nines.</p>
<p>Numerology belongs to the many people who have added up names, and written about it. Gematria and abjad belong to living traditions, and two pages cannot do them justice.</p>
<p>This book is under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>. You may print it, share it and change it, if you say where it came from, share it the same way and do not sell it. The pages are A5, so two fit on a sheet of A4.</p>
<p>It is all for fun.</p>"""),
        ("back", "back", ""),
    ]


CONTENTS = [("start", "Three minutes"), ("read", "How to read a number"), ("date", "Part one: the birthday"), ("twelve", "Part two: the numbers"), ("letters", "Part three: the name"), ("fives", "Part four: five old ways"), ("two", "Part five: you and somebody else"), ("tale1", "A whole reading"), ("nines", "Part six: the sums themselves"), ("old", "Where it comes from"), ("works", "Why does it feel true?"), ("games", "Games"), ("tables", "Quick sums"), ("own", "People I have added up")]
