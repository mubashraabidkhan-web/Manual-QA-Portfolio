# Ryanair Website: Manual Test Cases

Manual exploratory testing of ryanair.com: flight search, hotels, car hire and the date picker.
No payments were made.

## Files
- `ryanair_test_cases.xlsx`
  - **Summary**: counts and pass rate
  - **Test Cases**: ID, steps, expected vs actual result, status
  - **Bug Reports**: issues found, severity and status

## Environment
Chrome, Windows, October 2026.

## Key findings
- Intermittent issues (car hire stuck on "Searching", checkout not responding) did not reproduce on retest and are marked *Cannot Reproduce*.
- Layout and navigation issues at higher zoom are marked *Open* and need a recheck at 100% zoom.

## What I learned
Not every odd behaviour is a bug: some of it is expected behaviour (past dates blocked, Pakistan not in Ryanair's network). Good QA means checking the requirement first, then retesting before reporting.
