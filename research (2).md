# Print-Shop File Rescue

**Place:** a Xerox and photocopy shop in Dayalpur, North East Delhi (110094)
**Person:** the operator who runs the counter
**Status:** shop name and operator's name to be confirmed on my visit on 29 Dec 2026

## The problem in 5 lines

1. Customers send files to the shop on WhatsApp or bring them on a pen drive, and some do not print cleanly.
2. Over the last week I saw this with iPhone HEIC photos, locked PDFs, DOCX files whose layout moved, compressed WhatsApp images and WEBP downloads.
3. The operator fixes each one by trial and error, which takes minutes, while other customers wait.
4. Nobody writes down which file type goes wrong most, or how long each fix takes.
5. I want to log real files at the counter and give the operator a quick check: is this file type risky, and how long will it take to fix?

## Existing solutions, and why they do not fit

### 1. Online converters (iLovePDF)

What it does: converts and unlocks files in the browser.

Why it does not fit this counter:

- **Privacy:** the website version uploads the customer's file to iLovePDF's servers. iLovePDF says files are deleted within 2 hours, but it keeps an activity record that includes the file name. File names often contain a person's name. ([iLovePDF security page](https://www.ilovepdf.com/help/security))
- **Time:** the operator must open the site, upload, wait, download and then print, for every file. It also needs working internet.
- **No tracking:** it fixes one file at a time. It does not show which file type wastes the most time in this shop.

To be fair: iLovePDF also has a desktop app that works on the computer without uploading. That solves the privacy point, but not the tracking one.

### 2. Tools already on a Windows PC (Photos and Word)

What they do: open and print photos and documents without a website.

Why they do not fit this counter:

- **HEIC photos:** Windows Photos can ask for an extension. Microsoft says two are needed, and one of them is paid. ([Microsoft: Photos app error](https://support.microsoft.com/help/4494024))
- **DOCX files:** Word can open the file, but the layout can still move if the customer's font is not on the shop PC (see source 1).
- **No warning, no tracking:** the operator finds the problem only after opening or printing the file, and nothing is recorded for next time.

To check on my visit: which computer and software the shop really uses.

## Sources

### 1. Microsoft Support: Benefits of embedding custom fonts

https://support.microsoft.com/en-us/office/fonts/benefits-of-embedding-custom-fonts

- If the other computer does not have the same fonts, a document's layout can change and special characters can show up as empty boxes.
- The sender can prevent this by embedding the fonts when saving, but some fonts do not allow it.
- For my tool: DOCX trouble starts on the customer's side, so the useful advice is "please send it as a PDF".

### 2. Apple Support: Using HEIF or HEVC media on Apple devices

https://support.apple.com/en-in/116944

- iPhones can save photos as HEIF, which takes less space than JPEG, but Apple says the older formats work on more devices.
- The same photo may arrive as HEIF or as JPEG. It depends on how it was sent, because some sharing methods convert it automatically.
- For my tool: I should record how each file arrived (WhatsApp photo, WhatsApp document or pen drive), not only its type.