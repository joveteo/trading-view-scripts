# All Moving Averages

[Published on TradingView](https://www.tradingview.com/script/SywW5NLn-All-Moving-Averages/). Plots thirteen moving average types on one chart so they can be compared without stacking separate indicators. Longer lengths have darker tones. SMA and VWMA share their colours, and EMA and HMA share some, so change a colour in the settings before you show those together. The script can overlay price or sit in a separate pane.

## Moving averages

| Abbreviation | Name | Behaviour |
|--------------|------|-----------|
| SMA | Simple Moving Average | Equal-weighted mean of closes |
| EMA | Exponential Moving Average | More weight on recent prices |
| WMA | Weighted Moving Average | Linear weights, newest highest |
| HMA | Hull Moving Average | Lower lag while staying smooth |
| VWMA | Volume Weighted Moving Average | Weights by volume |
| RMA | Relative Moving Average (Wilder) | Wilder’s smoothing, as in RSI |
| DEMA | Double Exponential Moving Average | Two EMAs to cut lag |
| TEMA | Triple Exponential Moving Average | Three EMAs, still less lag |
| KAMA | Kaufman Adaptive Moving Average | Speeds up or slows with volatility |
| ALMA | Arnaud Legoux Moving Average | Offset Gaussian weights |
| LSMA | Least Squares Moving Average | Linear regression line |
| TMA | Triangular Moving Average | SMA of an SMA, each over half the length |
| ZLEMA | Zero Lag Exponential Moving Average | Attempts to offset EMA lag |

See [Installation](../README.md#installation) and [License](../README.md#license) in the repository readme. The legal disclaimer is in [DISCLAIMER.md](../DISCLAIMER.md).
