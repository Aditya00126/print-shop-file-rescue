"""Print-Shop File Rescue: which customer files waste time, and what to ask for.

python tool.py                      full report
python tool.py <file_type> [channel]  check one file type, e.g. pdf
python tool.py --card               short cheat sheet for WhatsApp or print
python tool.py --replies            ready-to-send WhatsApp messages
python tool.py --page               make the phone page (docs/index.html)

For the full interface, run: python app.py
"""
import csv
import json
import math
import os
import sys
import textwrap
from collections import Counter
from datetime import datetime

# ---- Thresholds: change these ----
HIGH_RISK = 0.50        # this share of files (or more) had a problem
MEDIUM_RISK = 0.20
SLOW_FIX_MINUTES = 5    # an average fix this slow is also HIGH risk
MIN_ROWS = 3            # fewer rows than this = "not enough data"
MAX_FIX_MINUTES = 60    # anything above this is treated as a typing mistake

CARD_WIDTH = 34         # characters per line, fits a phone screen
FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(FOLDER, "data.csv")
TEMPLATE_FILE = os.path.join(FOLDER, "page.html")
PHONE_PAGE = os.path.join(FOLDER, "docs", "index.html")
COLUMNS = ["date", "time", "channel", "file_type", "issue", "fix_minutes",
           "how_fixed", "how_recorded", "note"]
CHANNELS = ["whatsapp_document", "whatsapp_photo", "pen_drive", "other"]
ISSUES = ["none", "password", "layout_moved", "blurry", "wont_open", "other"]
RECORDED = ["seen", "operator_told"]
# WhatsApp normally turns photos into JPG, so these types are odd as a "photo".
ODD_AS_PHOTO = ["heic", "webp", "pdf", "docx"]

# One line to tell the customer, for each (file type, issue).
ACTIONS = {
    ("pdf", "password"): "PDF ka lock hata kar bhejiye. Password chat mein mat bhejiye.",
    ("pdf", "wont_open"): "PDF poori download karke dobara bhejiye.",
    ("docx", "layout_moved"): "Word file ko PDF banakar bhejiye.",
    ("jpg", "blurry"): "Photo ko Document ki tarah bhejiye. iPhone ho to HD photo bhejiye.",
    ("heic", "wont_open"): "iPhone photo ko JPG banakar bhejiye, ya HD photo ki tarah.",
    ("webp", "wont_open"): "Image ka screenshot lekar photo bhejiye.",
    ("png", "other"): "Screenshot ke kaale border crop karke bhejiye.",
}
DEFAULT_ACTION = "PDF bhejiye, aur print se pehle preview dekh lijiye."

REPLIES = [
    ("Locked PDF",
     "Namaste ji, yeh PDF password se lock hai, isliye print nahi ho rahi. "
     "PDF kholkar password daaliye, phir Print > Save as PDF karke nayi file "
     "bhej dijiye. Password chat mein mat bhejiye. Na ho paaye to counter par "
     "madad kar denge."),
    ("Blurry WhatsApp photo",
     "Namaste ji, photo WhatsApp par compress ho gayi hai, print saaf nahi "
     "aayega. Attach > Document se wahi photo dobara bhej dijiye. iPhone ho to "
     "photo bhejte waqt HD select kar lijiye."),
    ("Word file (DOCX)",
     "Namaste ji, Word file yahan khulne par setting hil jaati hai. Please "
     "File > Save as PDF karke PDF bhej dijiye, usme setting same rehti hai."),
    ("iPhone photo (HEIC)",
     "Namaste ji, yeh iPhone ki HEIC photo hai, yahan nahi khul rahi. Isko "
     "JPG banakar bhej dijiye, ya normal photo ki tarah HD mein bhejiye."),
    ("WEBP image",
     "Namaste ji, yeh image WEBP format mein hai, yahan nahi khul rahi. "
     "Iska screenshot lekar photo bhej dijiye."),
    ("Screenshot with dark border",
     "Namaste ji, screenshot mein kaale border aa rahe hain. Photo ko crop "
     "karke dobara bhej dijiye, print saaf aayega."),
]


def check_row(row):
    """Return (clean_row, None) if usable, or (None, reason) if not."""
    if None in row:
        return None, "too many columns (extra comma?)"
    clean = {key: (value or "").strip() for key, value in row.items()}
    for column in ("channel", "file_type", "issue"):
        clean[column] = clean.get(column, "").lower()
        if not clean[column]:
            return None, f"{column} is missing"
    if clean["channel"] not in CHANNELS:
        return None, f"unknown channel '{clean['channel']}'"
    if clean["issue"] not in ISSUES:
        return None, f"unknown issue '{clean['issue']}'"

    text = clean.get("fix_minutes", "")
    if text == "":
        clean["minutes"] = None     # counts for risk, not for the average
        return clean, None
    try:
        minutes = float(text)
    except ValueError:
        return None, f"fix_minutes '{text}' is not a number"
    if not math.isfinite(minutes):
        return None, f"fix_minutes '{text}' is not a number"
    if minutes < 0:
        return None, f"fix_minutes {text} is negative"
    if minutes > MAX_FIX_MINUTES:
        return None, f"fix_minutes {text} is above the {MAX_FIX_MINUTES} minute limit"
    if clean["issue"] == "none" and minutes > 0:
        return None, f"issue is 'none' but fix_minutes is {text}"
    clean["minutes"] = minutes
    return clean, None


def load_rows(path):
    """Read the CSV. Return (good rows, skipped rows as (line, reason))."""
    good, skipped = [], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            clean, reason = check_row(row)
            if reason:
                skipped.append((reader.line_num, reason))
            else:
                clean["line"] = reader.line_num
                good.append(clean)
    return good, skipped


def odd_rows(rows):
    """Rows that are kept, but worth checking with whoever recorded them."""
    return [(r["line"], f"{r['file_type']} sent as whatsapp_photo; WhatsApp normally "
             "makes it JPG, so the channel may be wrong")
            for r in rows
            if r["channel"] == "whatsapp_photo" and r["file_type"] in ODD_AS_PHOTO]


def add_row(path, entry):
    """Add one new file to the CSV. Return None if saved, or the reason if not."""
    now = datetime.now()
    row = {c: " ".join(str(entry.get(c, "")).split()) for c in COLUMNS}
    row["date"], row["time"] = now.strftime("%Y-%m-%d"), now.strftime("%H:%M")
    if row["how_recorded"] not in RECORDED:
        return "how_recorded must be seen or operator_told"
    _, reason = check_row(row)
    if reason:
        return reason
    with open(path, "rb") as f:
        needs_newline = not f.read().endswith(b"\n")
    with open(path, "a", encoding="utf-8", newline="") as f:
        if needs_newline:
            f.write("\n")
        csv.DictWriter(f, COLUMNS, lineterminator="\n").writerow(row)
    return None


def summarise(rows):
    """Count files, problems and minutes for any group of rows."""
    problems = [r for r in rows if r["issue"] != "none"]
    times = [r["minutes"] for r in problems if r["minutes"] is not None]
    return {
        "files": len(rows),
        "problems": problems,
        "rate": len(problems) / len(rows) if rows else 0,
        "total": sum(times),
        "timed": len(times),
        "average": sum(times) / len(times) if times else None,
    }


def risk_level(s):
    if s["files"] < MIN_ROWS:
        return "not enough data"
    slow = s["average"] is not None and s["average"] >= SLOW_FIX_MINUTES
    if s["rate"] >= HIGH_RISK or slow:
        return "HIGH"
    if s["rate"] >= MEDIUM_RISK:
        return "MEDIUM"
    return "LOW"


def group(rows, *columns):
    """Group rows by columns. Most minutes lost comes first."""
    groups = {}
    for r in rows:
        groups.setdefault(tuple(r[c] for c in columns), []).append(r)
    return sorted(groups.items(), key=lambda item: -summarise(item[1])["total"])


def minutes_text(value):
    return "unknown" if value is None else f"{value:.1f} min"


def usual_fix(rows):
    """The most repeated fix, or the fastest one if none was repeated."""
    fixes = Counter(r["how_fixed"] for r in rows if r.get("how_fixed"))
    if not fixes:
        return "none recorded"
    text, count = fixes.most_common(1)[0]
    if count > 1:
        return f"{text} ({count} times)"
    timed = [r for r in rows if r["minutes"] is not None and r.get("how_fixed")]
    if not timed:
        return text
    best = min(timed, key=lambda r: r["minutes"])
    return f"no repeated fix; fastest was: {best['how_fixed']} ({best['minutes']:.1f} min)"


def show_report(rows, skipped):
    print(f"PRINT-SHOP FILE RESCUE: {len(rows)} rows used, {len(skipped)} skipped")

    print("\nMINUTES LOST BY FILE TYPE AND ISSUE")
    problems = [r for r in rows if r["issue"] != "none"]
    for (ftype, issue), items in group(problems, "file_type", "issue"):
        s = summarise(items)
        unknown = s["files"] - s["timed"]
        extra = f", {unknown} with time unknown" if unknown else ""
        print(f"  {ftype + ' / ' + issue:<20}{s['total']:>5.1f} min  ({s['files']} file{'' if s['files'] == 1 else 's'}{extra})")

    print("\nRISK BY FILE TYPE")
    for (ftype,), items in group(rows, "file_type"):
        s = summarise(items)
        print(f"  {ftype:<6}{risk_level(s):<17}{len(s['problems'])} of {s['files']} had a problem, "
              f"avg fix {minutes_text(s['average'])}")

    print("\nBY CHANNEL")
    for channel in CHANNELS:
        s = summarise([r for r in rows if r["channel"] == channel])
        if s["files"]:
            print(f"  {channel:<19}{len(s['problems'])} of {s['files']} had a problem "
                  f"({s['rate']:.0%}), {s['total']:.1f} min lost")

    print("\nHOW THE ROWS WERE RECORDED")
    for how, count in Counter(r.get("how_recorded") or "blank" for r in rows).most_common():
        print(f"  {how:<15}{count} rows")

    print("\nCOUNTED FOR RISK, BUT TIME UNKNOWN")
    blanks = [r for r in problems if r["minutes"] is None]
    for r in blanks:
        print(f"  line {r['line']}: {r['file_type']} / {r['issue']}, fix_minutes is blank")
    if not blanks:
        print("  none")

    print("\nKEPT, BUT WORTH CHECKING")
    for line, reason in odd_rows(rows):
        print(f"  line {line}: {reason}")
    if not odd_rows(rows):
        print("  none")

    print("\nSKIPPED ROWS")
    for line, reason in skipped:
        print(f"  line {line}: {reason}")
    if not skipped:
        print("  none")


def check_type(rows, ftype, channel=None):
    """Everything worth knowing about one file type, as a dictionary."""
    picked = [r for r in rows if r["file_type"] == ftype
              and (channel is None or r["channel"] == channel)]
    s = summarise(picked)
    result = {"risk": risk_level(s), "files": s["files"], "problems": len(s["problems"]),
              "average": s["average"], "timed": s["timed"],
              "issue": None, "issue_count": 0, "fix": None}
    if s["files"] >= MIN_ROWS and s["problems"]:
        issue, count = Counter(r["issue"] for r in s["problems"]).most_common(1)[0]
        result.update(issue=issue, issue_count=count,
                      fix=usual_fix([r for r in s["problems"] if r["issue"] == issue]),
                      action=ACTIONS.get((ftype, issue), DEFAULT_ACTION))
    else:   # no pattern in the data yet, so give the general tip for this type
        result["action"] = next((a for (t, _), a in ACTIONS.items() if t == ftype),
                                DEFAULT_ACTION)
    return result


def show_type(rows, ftype, channel=None):
    c = check_type(rows, ftype, channel)
    print(f"{ftype.upper()} via {channel or 'any channel'}")
    print(f"Risk:        {c['risk']} ({c['problems']} of {c['files']} had a problem)")
    if c["files"] < MIN_ROWS:
        print(f"Only {c['files']} row(s); need at least {MIN_ROWS} to judge.")
        print(f"General tip: {c['action']}")
    elif not c["problems"]:
        print("No problems recorded. Print as usual.")
    else:
        print(f"Avg fix:     {minutes_text(c['average'])} ({c['timed']} timed)")
        print(f"Usual issue: {c['issue']} ({c['issue_count']} of {c['problems']} problems)")
        print(f"Usual fix:   {c['fix']}")
        print(f"Tell them:   {c['action']}")


def show_card(rows):
    print("*PRINT FILE CARD*")
    print("Sabse zyada time lene wale pehle")
    problems = [r for r in rows if r["issue"] != "none"]
    for number, ((ftype, issue), items) in enumerate(group(problems, "file_type", "issue"), 1):
        s = summarise(items)
        print(f"\n*{number}. {ftype.upper()} - {issue.replace('_', ' ')}*")
        print(f"{s['files']} file, {s['total']:.1f} min gaye")
        print(textwrap.fill(ACTIONS.get((ftype, issue), DEFAULT_ACTION), CARD_WIDTH))
    print("\n*Sabse safe:* bina lock ki PDF")


def show_replies():
    for number, (title, message) in enumerate(REPLIES, 1):
        print(f"--- {number}. {title} ---")
        print(message)
        print()


def page_data(rows, skipped):
    """All results the web page shows. Notes from data.csv are left out."""
    problems = [r for r in rows if r["issue"] != "none"]
    types = sorted({r["file_type"] for r in rows} | {t for t, _ in ACTIONS})
    lost = []
    for (ftype, issue), items in group(problems, "file_type", "issue"):
        s = summarise(items)
        lost.append({"type": ftype, "issue": issue, "minutes": s["total"],
                     "files": s["files"], "unknown": s["files"] - s["timed"]})
    channels = []
    for channel in CHANNELS:
        s = summarise([r for r in rows if r["channel"] == channel])
        channels.append({"channel": channel, "files": s["files"],
                         "problems": len(s["problems"]), "minutes": s["total"]})
    return {
        "used": len(rows), "min_rows": MIN_ROWS, "lost": lost, "channels": channels,
        "types": types, "issues": ISSUES, "recorded": RECORDED,
        "counts": Counter(r.get("how_recorded") or "blank" for r in rows),
        "checks": {f"{t}|{c or ''}": check_type(rows, t, c)
                   for t in types for c in [None] + CHANNELS},
        "replies": REPLIES, "odd": odd_rows(rows), "skipped": skipped,
    }


def build_page(live):
    """Put the results into page.html. live=True adds the Record tab."""
    data = page_data(*load_rows(DATA_FILE))
    data["live"] = live
    text = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        return f.read().replace("__DATA__", text)


def write_phone_page():
    os.makedirs(os.path.dirname(PHONE_PAGE), exist_ok=True)
    with open(PHONE_PAGE, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_page(live=False))
    print("Saved docs/index.html. It works offline, so you can send it to a phone.")


def main():
    # Keeps Windows terminals from crashing on characters they cannot show.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    args = [a.lower() for a in sys.argv[1:]]
    if args == ["--replies"]:
        return show_replies()
    if len(args) > 2 or (args and args[0].startswith("-") and args not in (["--card"], ["--page"])):
        sys.exit(__doc__.strip())
    if len(args) == 2 and args[1] not in CHANNELS:
        sys.exit(f"Unknown channel '{args[1]}'. Use one of: {', '.join(CHANNELS)}")

    try:
        rows, skipped = load_rows(DATA_FILE)
    except FileNotFoundError:
        sys.exit("data.csv not found. Keep it in the same folder as tool.py.")

    if not args:
        show_report(rows, skipped)
    elif args == ["--card"]:
        show_card(rows)
    elif args == ["--page"]:
        write_phone_page()
    else:
        show_type(rows, *args)


if __name__ == "__main__":
    main()
