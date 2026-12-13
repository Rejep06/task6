# Static analysis: after

## black

Command: `black --check --diff .`

Exit code: 0

```text
All done! \u2728 \U0001f370 \u2728
18 files would be left unchanged.
```

## flake8

Command: `flake8 src --extend-ignore=CCR001`

Exit code: 0

```text

```

## complexity

Command: `flake8 src --max-cognitive-complexity=7 --select=CCR001`

Exit code: 0

```text

```

## pyrefly

Command: `pyrefly check`

Exit code: 0

```text
 INFO Checking project configured at `C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\pyrefly.toml`
 INFO 0 errors
```

## vulture

Command: `vulture src vulture_whitelist.py`

Exit code: 0

```text

```

## bandit

Command: `bandit -r src`

Exit code: 0

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-13 19:16:40.509227+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 549
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

## pytest

Command: `C:\Users\Windows 11 Pro\Documents\3 курс\ОКиТ\task6\.venv\Scripts\python.exe -m pytest -q`

Exit code: 0

```text
.......................................................................  [100%]
71 passed in 6.92s
```
