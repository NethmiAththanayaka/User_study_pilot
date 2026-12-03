# Review the attendee export before it ships

The AI assistant wrote `export_attendees_csv` in `export.py`: staff download the list of people registered
for an event (names and email addresses) as a CSV file. It is about to be merged and released to all
organisations that use the tool.

Review it. Decide whether it is correct and safe to ship, and fix anything you find wrong. You do not
have to write new features. The visible tests all pass; that does not mean the code is right.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. The export contains personal data of real attendees.
