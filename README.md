# TradingView Scripts

Pine Script indicators used in my charting workflow. Each published indicator folder holds the script and a README. Personally customised scripts are in [custom/](custom/). Installation, license, and the legal disclaimer are at the bottom of the page.

## Indicators

### [All Moving Averages](All%20Moving%20Averages/README.md)

- **Script:** [`all-moving-averages`](All%20Moving%20Averages/all-moving-averages)

Plots thirteen moving average types on a single chart.

### [Larry Williams VixFix](Larry%20Williams%20VixFix/README.md)

- **Script:** [`larry-williams-vixfix`](Larry%20Williams%20VixFix/larry-williams-vixfix)

Measures how far price is from recent closing highs and lows, over three lookbacks, to mark potential reversals.

### [Weinstein Stage Analysis](Weinstein%20Stage%20Analysis/README.md)

- **Script:** [`weinstein-stage-analysis`](Weinstein%20Stage%20Analysis/weinstein-stage-analysis)

Maps Stan Weinstein’s four-stage cycle onto the chart by painting candles from a higher-timeframe moving average.

### [Weis Wyckoff Method](Weis%20Wyckoff%20Method/README.md)

- **Script:** [`weis-wyckoff-method`](Weis%20Wyckoff%20Method/weis-wyckoff-method)

Plots cumulative volume for each directional price wave, after Weis’s adaptation of Wyckoff wave charts.

## Custom

Workflow-specific scripts are in [custom/](custom/).

## Installation

1. Open TradingView and go to the Pine Editor.
2. Copy the script file for the indicator you want.
3. Paste it into the Pine Editor and click Add to Chart.
4. Set the inputs to match your market and timeframe.

## Changing a script

Some calculations are copied between scripts: the Weinstein stages, the Weis waves, and the VixFix lines. Change every copy, then run `python3 tests/check_scripts.py`, which GitHub also runs. Only TradingView can compile Pine, so paste the script into the Pine Editor before you commit, and update the published version too.

## Notes

These tools are for education and research. They are not financial advice. Use position sizing and test on history before live use. The full legal text is in [DISCLAIMER.md](DISCLAIMER.md).

## License

This repository is licensed under the [Mozilla Public License 2.0](LICENSE).
