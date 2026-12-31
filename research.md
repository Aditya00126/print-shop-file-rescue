# Print-Shop File Rescue

**Place:** Negi General Store, Dayalpur, North East Delhi (110094). A general store and dairy with a photostat and printout counter on the side.
**Person:** Mr. Negi (Negi ji), owner and counter operator
**Printer:** HP LaserJet M1005 MFP

## The problem in 5 lines

1. Customers send files to Negi ji's phone on WhatsApp, or bring a pen drive, and some do not print cleanly.
2. The trouble comes from locked PDFs, Word files whose layout moves, blurry WhatsApp photos, and HEIC or WEBP images that do not open.
3. He sorts out each file while also selling milk, bread and groceries, so the queue waits.
4. Nobody writes down which file type goes wrong most, or how long each fix takes.
5. He needs a simple phone page or card with ready WhatsApp messages, so customers can send the right file the first time.

## Existing solutions, and why they do not fit

### 1. Online converters (iLovePDF)

What it does: converts and unlocks files in the browser.

Why it does not fit Negi ji:

- **Privacy:** the website uploads the customer's file to iLovePDF's servers. iLovePDF says files are deleted within 2 hours, but it keeps an activity record that includes the file name. File names often contain a person's name. ([iLovePDF security page](https://www.ilovepdf.com/help/security))
- **Time:** he must save the file, upload it, wait, download it and print, for every file, while grocery customers stand there.
- **It fixes the file too late:** it does not get the customer to send a better file next time, and it does not show which files waste the most time.

To be fair: iLovePDF also has a desktop app that works without uploading. That solves the privacy point, but it still needs him to leave the counter and fix each file by hand.

### 2. Tools already on a Windows PC (Photos and Word)

What they do: open and print photos and documents without a website.

Why they do not fit Negi ji:

- **HEIC photos:** Windows Photos can ask for an extension. Microsoft says two are needed, and one of them is paid. ([Microsoft: Photos app error](https://support.microsoft.com/help/4494024))
- **DOCX files:** Word can open the file, but the layout can still move if the customer's font is not on the PC (see source 1).
- **Wrong place:** his files arrive on his phone. He finds the problem only after moving the file and trying to print it, and nothing is recorded for next time.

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
- For my tool: I record how each file arrived (WhatsApp photo, WhatsApp document or pen drive), not only its type.
