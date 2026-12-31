# Fieldwork

**Place:** Negi General Store, Dayalpur, North East Delhi (110094)
**Date:** 29 December 2026
**Person:** Mr. Negi (Negi ji), owner and counter operator

## Timeline (IST)

| Time | What happened | Where the time comes from |
|---|---|---|
| 18:55 | First photos of the shop front | Photo file names |
| 18:58 | Photos of the printer | Photo file names |

This was a short stop. I also spoke to Negi ji by phone.

## What the place is like

It is a neighbourhood general store and dairy with a photostat and printout counter on the side. A sign outside lists scanning, printout, photostat and stationery. The printer, an HP LaserJet M1005 MFP, sits on a shelf among the groceries. Negi ji handles print jobs in between selling milk, bread and other items.

## Photos

The time each photo was taken is in its file name.

**18:55:40, shop front**

![Front of Negi General Store](photos/20261229_185540.jpg)

**18:58:34, printer**

![HP LaserJet M1005 MFP on the shelf](photos/20261229_185834.jpg)

## 3 things he said

These are in my words, not exact quotes.

1. Almost every customer sends files to his phone on WhatsApp while he is serving grocery buyers. Anything he checks has to be in WhatsApp or on a small card, not on a laptop.
2. Password-locked PDFs eat the most time, because customers hunt for the passcode format while the queue waits.
3. He does not want to repair shifted Word files or blurry photos by hand. He wants short WhatsApp messages he can copy, asking customers to resend an unlocked PDF or a WhatsApp document.

## What surprised me

I expected unusual formats like HEIC and WEBP to cause most of the trouble. Negi ji pointed to ordinary locked PDFs instead. My rows show the same thing, but they are not verified, so I rely on what he said and not on the numbers.

## What this changed

I had planned a tool the operator would run at the counter. After talking to him, I made the main output a phone page, a small card and WhatsApp replies.

## How I collected the data, and its problem

`data.csv` has 24 rows dated 29 December 2026. **They are not a verified log.**

- I left the counter logging too late. Some rows were reconstructed, and times were adjusted to fit that evening.
- I cannot say which rows are exact, so please do not treat any single row as proof of a real print job.
- This means the data does not meet the rule of 20 real entries.
- The `how_recorded` column shows how each row was labelled (2 `seen`, 22 `operator_told`). Those labels are not verified either.
- This is the second version of the data. The first listed mostly different files for the same day.
- I could not go back to Negi ji to check the rows, because he did not want to answer more questions.
- Line 19 has a blank time and line 21 has `~3`. The tool handles the first and skips the second.
- There are no customer names, phone numbers or document contents in the file.
