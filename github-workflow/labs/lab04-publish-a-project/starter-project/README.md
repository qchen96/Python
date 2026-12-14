# Weather Stats (starter project)

A small Python project for Lab 4 of *Git and GitHub for Your Career*: you publish it on GitHub as a portfolio piece.
It summarises a year of daily weather for four cities: mean temperature, the hottest and coldest day, rainy days and
total rain, printed as a table and saved as an HTML report.

Standard library only: Python 3.10 or newer, nothing to install.

| File | What it does |
|---|---|
| `get_data.py` | Creates the data set `data/daily_weather.csv` (a real project would download it) |
| `weather_stats.py` | Reads the data, prints the table, writes `output/report.html` and `output/summary.json` |
| `test_weather_stats.py` | Unit tests: `python -m unittest -v` |
| `requirements.txt` | Empty on purpose: no third-party packages |

```bash
python get_data.py
python weather_stats.py              # or: python weather_stats.py London Mumbai
python -m unittest -v
```

`data/` and `output/` are *generated*: they belong on your computer, not in Git. Lab 4 shows how `.gitignore`
keeps them, and a `.env` file with a secret, out of the repository.

In Lab 4 you replace this README with a portfolio README (see `example-README.md` in the lab folder).

You may reuse this starter project freely: publish it, change it and put it under your own licence. A credit line
(see the example README) is appreciated.
