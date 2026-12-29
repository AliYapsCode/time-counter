# Time Counter

A simple countdown timer written in Python. It asks how many seconds to count down from, then prints each number with a one-second pause and shows a message when time is up.

## Requirements

- Python 3

## Run

```bash
python timecounter.py
```

## Usage

```text
Enter the amount of seconds u wanna count to: 3
2
1
0
TIME'S UP!!!
```

## Notes

The countdown uses `time.sleep(1)` between printed numbers, so the total wait is roughly the number of seconds you enter. The script runs once and exits.
