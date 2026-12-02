import argparse
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def create_day(year: int, day: int) -> None:
    from aocd.models import Puzzle

    puzzle = Puzzle(year=year, day=day)
    input_data = puzzle.input_data
    examples = puzzle.examples

    directory = ROOT / str(year) / f"day_{day}"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "input.txt").write_text(input_data + "\n", encoding="utf-8")

    report = [
        f"--- Day {day}: {puzzle.title} ---".center(80),
        puzzle.url.center(80),
    ]
    for index, example in enumerate(examples, start=1):
        report.extend(
            [
                f" Example data {index}/{len(examples)} ".center(80, "-"),
                example.input_data.rstrip("\r\n"),
                "-" * 80,
                f"answer_a: {example.answer_a if example.answer_a is not None else '-'}",
                f"answer_b: {example.answer_b if example.answer_b is not None else '-'}",
                "-" * 80,
                "",
                "",
            ]
        )
    if not examples:
        report.append(f"No examples found for {year}/{day:02d}.")

    (directory / "exampleAnswers.txt").write_text("\n".join(report), encoding="utf-8")
    first_example = examples[0].input_data if examples else ""
    (directory / "example.txt").write_text(
        first_example.rstrip("\r\n") + "\n" if examples else "",
        encoding="utf-8",
    )

    part1 = f"""# Part 1
from pathlib import Path

from aocd import _impartial_submit

workingData = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").splitlines()
# workingData = Path(__file__).with_name("example.txt").read_text(encoding="utf-8").splitlines()


# Solve the puzzle here.

# _impartial_submit(answer, day={day}, year={year})
"""

    part2 = f"""# Part 2
from pathlib import Path

from aocd import _impartial_submit

workingData = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").splitlines()
# workingData = Path(__file__).with_name("example.txt").read_text(encoding="utf-8").splitlines()


# Solve the puzzle here.

# _impartial_submit(answer, day={day}, year={year})
"""

    for part, template in ((1, part1), (2, part2)):
        solution = directory / f"day{day}_{part}.py"
        if not solution.exists():
            solution.write_text(template, encoding="utf-8")

    print(f"Generated template and puzzle data for day {day} of {year}.")


def main() -> None:
    today = datetime.date.today()
    parser = argparse.ArgumentParser(
        description="Create Advent of Code solution files and fetch puzzle data."
    )
    parser.add_argument(
        "year_or_day",
        nargs="?",
        type=int,
        help="year when followed by a day, or day during December",
    )
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        help="puzzle day (defaults to today's day during December)",
    )
    args = parser.parse_args()

    if args.year_or_day is None and args.day is None:
        if today.month != 12:
            parser.error("provide both year and day outside December")
        year, day = today.year, today.day
    elif args.year_or_day is not None and args.day is None:
        if today.month != 12:
            parser.error("provide both year and day outside December")
        year, day = today.year, args.year_or_day
    elif args.year_or_day is not None and args.day is not None:
        year, day = args.year_or_day, args.day
    else:
        parser.error("provide both year and day, or just day during December")

    if not 2015 <= year <= today.year:
        parser.error(f"year must be between 2015 and {today.year}")
    if not 1 <= day <= 25:
        parser.error("day must be between 1 and 25")

    create_day(year, day)


if __name__ == "__main__":
    main()
