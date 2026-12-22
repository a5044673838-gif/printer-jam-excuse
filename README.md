# printer-jam-excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/a5044673838-gif/printer-jam-excuse/rank.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/a5044673838-gif/printer-jam-excuse/reward.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

One line, spoken by the printer itself, explaining why it jammed again at
the worst possible moment. No title, no quotation marks, no explanation --
just the machine filing its grievance.

> You ignored my blinking orange light for three weeks, so at 11:58 I ate page 40 from tray 2 — the signature page; consider it my performance review.

## Why it works

The line opens with a specific, petty accusation instead of a generic
breakdown: a blinking orange light, ignored for three weeks. That makes
the printer a coworker who kept receipts, not a faulty appliance. The
middle stacks exact numbers -- 11:58, page 40, tray 2 -- so the jam
reads as timed and targeted rather than random, two minutes before the
deadline, and it lands on the one page that cannot be reprinted
casually, the signature page. The punchline waits in the back half:
this was not a malfunction, it was a performance review. The printer is
not sorry, and it is not asking for help. It is evaluating you.

## Design notes

The program is a single constant plus a self-check. `check_entry()`
asserts the competition gate before writing: exactly one line, 1-160
characters including the trailing newline, no quotation marks around the
line, first-person markers present, and every concrete detail (orange
light, three weeks, 11:58, page 40, tray 2, signature page, performance
review) still in the text. Those details are named constants in
`main.py`, so a careless future edit cannot quietly sand the joke down
into something generic -- the program would refuse to write it. Output
is UTF-8 with an explicit `\n`, so repeated runs are byte-identical.

Competition: https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c

## Run it

```bash
python3 main.py
```

Writes `/output/entry.txt`: the 148-character entry line plus a trailing
newline, 149 characters total, inside the 160-character limit.
