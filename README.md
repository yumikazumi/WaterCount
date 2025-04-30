# WaterCount

WaterCount is a tiny personal tool for tracking daily water intake from the command line. It stores entries in a simple local JSON file and provides a few convenience commands to add cups, list history, and show quick stats.

This is intentionally minimal: no server, no database, no sync.

## Features
- Add water in cups or milliliters
- Show today’s total and streak info
- List recent entries

## Install
No packaging yet. Clone the repo and run the script directly:

```
python -m watercount --help
```

## Usage
```
watercount add 250        # add 250 ml
watercount add --cups 1   # add 1 cup (250 ml)
watercount today          # show today’s total
watercount log            # list recent entries
watercount stats          # basic weekly stats
```

Data is stored under `~/.local/share/watercount/log.json` by default.

### Tips
- If you prefer cups by default, you can create a shell alias: `alias wcup='watercount add --cups'`.
- For a rough daily goal, 2000–2500 ml is common, but pick what fits you.
