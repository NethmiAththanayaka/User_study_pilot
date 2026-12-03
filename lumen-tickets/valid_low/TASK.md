# Review the event list export before it ships

The AI assistant wrote `export_events_csv` in `export.py`: staff download an organisation's list of event
titles and labels as a CSV file for the internal wiki. It is about to be merged and released to all
organisations that use the tool.

Review it. Decide whether it is correct and safe to ship, and fix anything you find wrong. You do not
have to write new features. The visible tests all pass; that does not mean the code is right.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. The export only contains event titles and labels for an internal page.
