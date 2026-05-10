import subprocess
from datetime import datetime

def _applescript_str(s):
    """Escape a Python string for use inside an AppleScript double-quoted string."""
    return s.replace("\\", "\\\\").replace('"', '\\"')

def generate_expense_template(trip: str, days: int):
    """Create a Math Notes expense template in Notes.app.

    Args:
        trip: trip identifier in the form NAME_YYYYMMDD (e.g. "Chicago_20260507")
        days: number of days to generate
    """
    name_part, date_part = trip.rsplit("_", 1)
    trip_name = name_part.replace("_", " ")
    start_date = datetime.strptime(date_part, "%Y%m%d")

    # Use letters to represent days (A, B, C...) to keep Math Notes happy
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    note_lines = [f"<h1>{trip_name} Expenses — {start_date.strftime('%b %d, %Y')}</h1>"]
    all_variables = []

    for i in range(days):
        letter = alphabet[i]
        note_lines.append(f"<b>Day {i+1}</b>")

        breakfast = f"Day{letter}Breakfast"
        taxiA    = f"Day{letter}TaxiA"
        lunch    = f"Day{letter}Lunch"
        snack    = f"Day{letter}Snack"
        taxiB    = f"Day{letter}TaxiB"
        dinner   = f"Day{letter}Dinner"
        hotel    = f"Day{letter}Hotel"

        all_variables.extend([breakfast, taxiA, lunch, snack, taxiB, dinner, hotel])

        note_lines.append(f"{breakfast} = ")
        note_lines.append(f"{taxiA} = ")
        note_lines.append(f"{lunch} = ")
        note_lines.append(f"{snack} = ")
        note_lines.append(f"{taxiB} = ")
        note_lines.append(f"{dinner} = ")
        note_lines.append(f"{hotel} = ")
        note_lines.append("")

    note_lines.append("<b>Grand Total</b>")
    note_lines.append(" + ".join(all_variables) + " =")

    body_html = "<br>".join(note_lines)
    note_name = f"{trip_name} - {days} Days ({start_date.strftime('%Y-%m-%d')})"

    script = f'''
tell application "Notes"
    make new note with properties {{body:"{_applescript_str(body_html)}"}}
end tell
'''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Failed to create note: {result.stderr.strip()}")
    print(f"Created note: '{note_name}'")

# Example: Generate a template for a 3-day trip
generate_expense_template("Netherlands_20260519", days=4)