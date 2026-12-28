# How AI was used to make NUMERON

This page says what generative AI models did in this project, what I did, and how the work is checked. It covers the web app, the desktop app, the front page and the beginner's book, up to 2026-12-28. The small [NUMERON for the Atari 2600](https://github.com/retroverse-studios/numeron-2600) has a page of its own.

## What generative AI models did

- **The specification.** Helped to work it out and wrote most of it: [`NUMERON_SPEC.md`](NUMERON_SPEC.md).
- **The code.** Wrote most of it: the sums in five systems, the web app, the desktop app, the printed report and the front page.
- **The words.** Wrote most of them: what each number is said to mean, the ten voices, the notes on history and the About page.
- **The beginner's book.** Wrote its words, in [`book/numbers.txt`](book/numbers.txt) and [`book/pages.py`](book/pages.py), and the programs that do its sums, draw its pictures and lay out its pages. No image model was used. The big numerals are made of small figures by a program.
- **The tests.** Wrote them, and ran them.

The app can also ask an AI model for a reading while you use it. That is off until you put in a key of your own, and the app says first what it will send.

## What I did

I had the idea for NUMERON and direct the work. I asked for the readings in different voices, for two people to be compared, for profiles that can be saved, and for a desktop app. I sent back the way Save worked until it was where I expected to find it. I asked for a clear statement of what is private, and for links that nobody can read at a glance. I asked for a beginner's book, with the different systems in it. I review and approve what is published.

I am not an expert on numerology or on web pages.

## What AI did not make

- **The tools:** [React](https://react.dev/), [Vite](https://vite.dev/), [Vitest](https://vitest.dev/), [Tauri](https://tauri.app/), [Tailwind CSS](https://tailwindcss.com/), [react-pdf](https://react-pdf.org/) and TypeScript. The lettering is Share Tech Mono, Courier Prime, Cinzel and Atkinson Hyperlegible.
- **Numerology.** It is an old tradition with many authors. Gematria and abjad belong to living traditions of their own.
- **The arithmetic.** It belongs to everybody. The book names the people who are known to have found the parts it shows.

## How the work is checked

- I check the work by using it. I do not review the code line by line; the automated checks below do that job.
- `pnpm test` checks the sums in all five systems, the words, the links and the patterns, on every change.
- `node book/check.mjs` compares the book's sums with the app's: every birthday from 1930 to 2015 in five systems, and ten names.
- The program that makes the book stops if a page does not fit or if any of its words are missing. A model looked at a picture of every page.
- A model checked the book's history against Wikipedia and the sources listed in [the Atari version's manual](https://numeron-2600.retroverse.studio/manual.html). The book says where no good evidence was found.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/numeron/issues) or send a pull request.

## The project history

Most commits carry a co-author line for the model that helped. A few are not marked. Treat the whole project as made with AI help. [The journal](JOURNAL.md) tells how it came about.

More of this kind of work is at [2600.retroverse.studio](https://2600.retroverse.studio/) and [worlds.retroverse.studio](https://worlds.retroverse.studio/), and the way of working is the subject of the book [*Design the Game, Direct the AI*](https://michael-borck.github.io/design-the-game-direct-ai/).
