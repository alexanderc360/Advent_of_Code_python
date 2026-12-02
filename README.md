# Advent of Code

Solutions for Advent of Code

## Example parser

Run setup to create solution templates and fetch the puzzle input and parsed
examples into that day's folder:

```powershell
uv run python setUp.py 2026 1
```

The first parsed example is saved to `example.txt`; all parsed examples and
their answers are saved to `exampleAnswers.txt`. Setup leaves existing solution
files untouched. During December, the year can be omitted (for example,
`uv run python setUp.py 1`).

The shared helpers in `common/aocUtils.py` can be imported from any solution,
for example `from common.aocUtils import sort_dict_by_values`.