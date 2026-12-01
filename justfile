run YEAR DAY *FLAGS:
    watchexec -c -r -w ./{{YEAR}} "uv run ./aoc.py --year={{YEAR}} --day={{DAY}} {{FLAGS}}"

run-both YEAR DAY:
    watchexec -c -r -w ./{{YEAR}} "uv run ./aoc.py --year={{YEAR}} --day={{DAY}} -e && uv run ./aoc.py --year={{YEAR}} --day={{DAY}}"
