# Print-Shop File Rescue

A small tool that shows which customer files waste the most time at a print counter, and gives the shopkeeper ready messages to ask for a better file.

- **Place:** Negi General Store, Dayalpur, North East Delhi (110094)
- **Person:** Mr. Negi (Negi ji), owner and counter operator
- **Visit:** 29 December 2026. Photos were taken from 18:55 to 18:58 IST.
- **Printer:** HP LaserJet M1005 MFP
- **Demo video (3 minutes):** VIDEO LINK TO BE ADDED

## Read this first: the data is not verified

The tool works, but `data.csv` is not a reliable log. Some rows were reconstructed and times were adjusted to fit the evening, and I cannot say which rows are exact. It does not meet the rule of 20 real entries. Treat the results below as a demonstration of the tool, not as facts about this shop. Details are in `fieldwork.md`.

## Why it is built for a phone

Negi ji gets most print files on his phone, while he is also serving grocery customers. He told me anything he checks has to be in WhatsApp or on a small card, not on a laptop.

So he does not run Python. I run the tool on my computer, and it makes three things for him:

- **A phone page** (`docs/index.html`): he taps a file type, sees the risk, and copies a message or opens it in WhatsApp.
- **A card** (`--card`): he can pin it in his own WhatsApp chat, or print it and tape it beside the printer.
- **Replies** (`--replies`): he can save them as starred messages and forward them. Quick Replies also work if he uses WhatsApp Business.

## How to run it

You need Python 3.8 or newer. There is nothing else to install. Open a terminal in this folder.

### The interface

On Windows, double-click `START.bat`. On other computers, run `python app.py`.

Your browser opens with four tabs:

- **Check:** choose a file type and see the risk, the usual fix and what to tell the customer.
- **Messages:** ready WhatsApp messages with Copy and WhatsApp buttons.
- **Record:** time a fix with a stopwatch and save the file to `data.csv`. Bad entries are refused with a reason.
- **Report:** minutes lost, problems by channel, and rows that were skipped or need checking.

It runs only on your own computer. On Windows it opens in Edge. Keep the black window open while you use the tool, and close it to stop.

### The terminal

```
python tool.py                       full report
python tool.py pdf                   check one file type
python tool.py jpg whatsapp_photo    check one file type from one channel
python tool.py --card                cheat sheet for the phone or the wall
python tool.py --replies             WhatsApp messages to copy
python tool.py --page                make the phone page again
```

On Windows, use `py` if `python` does not work. Run `--page` again after `data.csv` changes, because the phone page does not update by itself.

### Put the phone page online (optional, free)

On GitHub, open Settings, then Pages. Choose the `main` branch and the `/docs` folder. GitHub then gives you a link you can send on WhatsApp.

## Change how strict it is

Edit the constants at the top of `tool.py`:

| Constant | Value | Meaning |
|---|---|---|
| `HIGH_RISK` | 0.50 | Half or more of the files had a problem |
| `MEDIUM_RISK` | 0.20 | At least 20% had a problem |
| `SLOW_FIX_MINUTES` | 5 | An average fix this slow is also high risk |
| `MIN_ROWS` | 3 | With fewer rows, it says "not enough data" |
| `MAX_FIX_MINUTES` | 60 | A longer time is treated as a typing mistake |

## Real output

### `python tool.py`

```
PRINT-SHOP FILE RESCUE: 23 rows used, 1 skipped

MINUTES LOST BY FILE TYPE AND ISSUE
  pdf / password       15.5 min  (4 files)
  docx / layout_moved   9.0 min  (3 files, 1 with time unknown)
  jpg / blurry          5.0 min  (2 files)
  heic / wont_open      4.5 min  (1 file)
  webp / wont_open      3.0 min  (1 file)
  png / other           2.5 min  (1 file)

RISK BY FILE TYPE
  pdf   MEDIUM           4 of 13 had a problem, avg fix 3.9 min
  docx  HIGH             3 of 4 had a problem, avg fix 4.5 min
  jpg   HIGH             2 of 3 had a problem, avg fix 2.5 min
  heic  not enough data  1 of 1 had a problem, avg fix 4.5 min
  webp  not enough data  1 of 1 had a problem, avg fix 3.0 min
  png   not enough data  1 of 1 had a problem, avg fix 2.5 min

BY CHANNEL
  whatsapp_document  6 of 13 had a problem (46%), 20.5 min lost
  whatsapp_photo     5 of 6 had a problem (83%), 15.0 min lost
  pen_drive          1 of 3 had a problem (33%), 4.0 min lost
  other              0 of 1 had a problem (0%), 0.0 min lost

HOW THE ROWS WERE RECORDED
  operator_told  21 rows
  seen           2 rows

COUNTED FOR RISK, BUT TIME UNKNOWN
  line 19: docx / layout_moved, fix_minutes is blank

KEPT, BUT WORTH CHECKING
  line 9: heic sent as whatsapp_photo; WhatsApp normally makes it JPG, so the channel may be wrong
  line 18: webp sent as whatsapp_photo; WhatsApp normally makes it JPG, so the channel may be wrong

SKIPPED ROWS
  line 21: fix_minutes '~3' is not a number
```

Line 19 has a blank time, so it counts towards risk but not towards the average. Line 21 is skipped because `~3` is not a number.

### `python tool.py pdf`

```
PDF via any channel
Risk:        MEDIUM (4 of 13 had a problem)
Avg fix:     3.9 min (4 timed)
Usual issue: password (4 of 4 problems)
Usual fix:   no repeated fix; fastest was: unlocked and saved new PDF (3.0 min)
Tell them:   PDF ka lock hata kar bhejiye. Password chat mein mat bhejiye.
```

### `python tool.py jpg whatsapp_photo`

```
JPG via whatsapp_photo
Risk:        HIGH (2 of 3 had a problem)
Avg fix:     2.5 min (2 timed)
Usual issue: blurry (2 of 2 problems)
Usual fix:   no repeated fix; fastest was: asked customer to retake photo (2.0 min)
Tell them:   Photo ko Document ki tarah bhejiye. iPhone ho to HD photo bhejiye.
```

### `python tool.py --card`

```
*PRINT FILE CARD*
Sabse zyada time lene wale pehle

*1. PDF - password*
4 file, 15.5 min gaye
PDF ka lock hata kar bhejiye.
Password chat mein mat bhejiye.

*2. DOCX - layout moved*
3 file, 9.0 min gaye
Word file ko PDF banakar bhejiye.

*3. JPG - blurry*
2 file, 5.0 min gaye
Photo ko Document ki tarah
bhejiye. iPhone ho to HD photo
bhejiye.

*4. HEIC - wont open*
1 file, 4.5 min gaye
iPhone photo ko JPG banakar
bhejiye, ya HD photo ki tarah.

*5. WEBP - wont open*
1 file, 3.0 min gaye
Image ka screenshot lekar photo
bhejiye.

*6. PNG - other*
1 file, 2.5 min gaye
Screenshot ke kaale border crop
karke bhejiye.

*Sabse safe:* bina lock ki PDF
```

### `python tool.py --replies`

```
--- 1. Locked PDF ---
Namaste ji, yeh PDF password se lock hai, isliye print nahi ho rahi. PDF kholkar password daaliye, phir Print > Save as PDF karke nayi file bhej dijiye. Password chat mein mat bhejiye. Na ho paaye to counter par madad kar denge.

--- 2. Blurry WhatsApp photo ---
Namaste ji, photo WhatsApp par compress ho gayi hai, print saaf nahi aayega. Attach > Document se wahi photo dobara bhej dijiye. iPhone ho to photo bhejte waqt HD select kar lijiye.

--- 3. Word file (DOCX) ---
Namaste ji, Word file yahan khulne par setting hil jaati hai. Please File > Save as PDF karke PDF bhej dijiye, usme setting same rehti hai.

--- 4. iPhone photo (HEIC) ---
Namaste ji, yeh iPhone ki HEIC photo hai, yahan nahi khul rahi. Isko JPG banakar bhej dijiye, ya normal photo ki tarah HD mein bhejiye.

--- 5. WEBP image ---
Namaste ji, yeh image WEBP format mein hai, yahan nahi khul rahi. Iska screenshot lekar photo bhej dijiye.

--- 6. Screenshot with dark border ---
Namaste ji, screenshot mein kaale border aa rahe hain. Photo ko crop karke dobara bhej dijiye, print saaf aayega.
```

### Bad-row test

I added these made-up bad rows to a temporary copy of `data.csv`. They are not in the real file.

```
2026-12-29,20:20,whatsapp_document,,password,3,test,seen,TEST
2026-12-29,20:21,whatsapp_document,pdf,password,-2,test,seen,TEST
2026-12-29,20:22,whatsapp_document,pdf,password,400,test,seen,TEST
2026-12-29,20:23,fax,pdf,password,3,test,seen,TEST
2026-12-29,20:24,whatsapp_document,pdf,password,3,test,seen,TEST,extra
```

The tool skipped each one and gave the reason:

```
PRINT-SHOP FILE RESCUE: 23 rows used, 6 skipped
...
SKIPPED ROWS
  line 21: fix_minutes '~3' is not a number
  line 26: file_type is missing
  line 27: fix_minutes -2 is negative
  line 28: fix_minutes 400 is above the 60 minute limit
  line 29: unknown channel 'fax'
  line 30: too many columns (extra comma?)
```

## What it gets wrong

- **The data is not verified:** some rows were reconstructed, so the ranking, risk levels and minutes should not be trusted for real decisions.
- **Small sample:** even real rows from one shop on one day would be too few to be sure of the ranking.
- **HEIC, WEBP and PNG are not proven:** each has only 1 row, so the tool will not give them a risk level.
- **JPG is a weak HIGH:** it is based on 3 files.
- **Two channels may be wrong:** the tool marks lines 9 and 18 because WhatsApp normally turns photos into JPG.
- **It does not open files:** it only knows the type you choose. It cannot tell if a particular PDF is locked.
- **It does not check everything:** wrong dates and duplicate rows are not caught.
- **The messages are untested:** I have not measured whether customers follow them.

## Files

- `research.md`: the problem, existing solutions and sources
- `fieldwork.md`: the visit, photos and conversation
- `data.csv`: the rows the tool reads (not verified)
- `tool.py`: the calculations and terminal commands
- `START.bat`: double-click to start the tool on Windows
- `app.py`: opens the interface on your computer
- `page.html`: the design used by the interface and the phone page
- `docs/index.html`: the finished phone page, made by `python tool.py --page`
- `photos/`: the shop front and the printer
- `reflection.md`: my reflection
- `ai-chats/`: the AI chats I used

I used Claude to help write the code and draft the other documents.
