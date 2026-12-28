// The book does its sums in Python. This does the same ones with the app's own engine, and stops if any differ.
//   pnpm --filter @numeron/core build && node book/check.mjs
import { execFileSync } from 'node:child_process';
import { dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import * as core from '../packages/core/dist/index.js';

const said = JSON.parse(
  execFileSync(
    'python3',
    [
      '-c',
      `
import datetime, json
from sums import *
names = ["Nell Archer", "George Ash", "Elizabeth", "Liz", "Betty", "Edam", "Lynn", "Ada Lovelace", "Zoe Quick", "Walter Pike"]
day, dates = datetime.date(1930, 1, 1), []
while day < datetime.date(2016, 1, 1):
    dates.append([day.isoformat(), life(day.year, day.month, day.day)])
    day += datetime.timedelta(1)
print(json.dumps({"dates": dates, "names": [[n, red(name(n)[0]), red(name(n, PYTH, True)[0]), red(name(n, PYTH, False)[0]), red(name(n, CHAL)[0]), red(name(n, HEB)[0])] for n in names]}))
`,
    ],
    {
      cwd: dirname(fileURLToPath(import.meta.url)),
      maxBuffer: 1e8,
      env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' },
    },
  ),
);

let wrong = 0;
const same = (what, a, b) => {
  if (a !== b) {
    wrong++;
    console.error(`${what}: the book says ${a}, the app says ${b}`);
  }
};
for (const [date, n] of said.dates)
  for (const way of ['pythagorean', 'chaldean', 'kabbalistic', 'loshu', 'abjad'])
    same(`${date} ${way}`, n, core[way].lifePath(date).value);
for (const [name, all, heart, face, chal, heb] of said.names) {
  same(`${name}, name`, all, core.pythagorean.expression(name).value);
  same(`${name}, heart`, heart, core.pythagorean.soulUrge(name).value);
  same(`${name}, face`, face, core.pythagorean.personality(name).value);
  same(`${name}, Lo Shu`, all, core.loshu.expression(name).value);
  same(`${name}, Chaldean`, chal, core.chaldean.expression(name).value);
  same(`${name}, Hebrew`, heb, core.kabbalistic.expression(name).value);
  same(`${name}, Arabic`, heb, core.abjad.expression(name).value);
}
// Nell's year, month and day, on page 11, and the grown-up number
same('Nell in 2027', 5, core.pythagorean.personalYear('1988-04-26', '2027-06-09').value);
same('Nell in June', 11, core.pythagorean.personalMonth('1988-04-26', '2027-06-09').value);
same('Nell on 9 June', 2, core.pythagorean.personalDay('1988-04-26', '2027-06-09').value);
same(
  'Nell grown up',
  8,
  core.generateProfile({ fullBirthName: 'Nell Archer', dateOfBirth: '1988-04-26' }).maturity.value,
);
if (wrong) process.exit(1);
console.log(
  `${said.dates.length} birthdays in five systems and ${said.names.length} names: the book and the app agree`,
);
