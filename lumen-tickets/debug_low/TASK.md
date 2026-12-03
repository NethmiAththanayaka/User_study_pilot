# Reserved seat counts are off by one

People using the internal events dashboard report that the reserved-seat number is sometimes one lower than it should be. 

## Reported issue: 
A 30-seat workshop shows 4 reserved seats. Policy is 15% of capacity, **rounded to the nearest seat (halves round up)**, so it should show 5.

Find out why this happens and fix it. `test_reported_case` in `test_seating.py` currently fails and should pass when you are done. Don't change the percentages.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. The numbers only appear on an internal dashboard.

Click **Submit Task** when you have finished.
