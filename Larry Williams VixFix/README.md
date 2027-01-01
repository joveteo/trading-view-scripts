# Larry Williams VixFix

[Published on TradingView](https://www.tradingview.com/script/TXPkMxfZ-Larry-Williams-VixFix/). An adaptation of the VixFix: how far price is from its recent closing highs and lows, over three lookbacks. Green background marks a potential bottom; red marks a potential top. Darker colour means more lookbacks agree. The method is described in [Williams’ VixFix note](https://www.ireallytrade.com/newsletters/VIXFix.pdf).

The indicator repaints while a bar is open. Act after the bar closes.

## Formulas

| Line | Formula | Signal |
|------|---------|--------|
| Williams’ original | (highest close of 22 bars − low) ÷ highest close × 100 | High values mark bottoms |
| Buy, here | (high − lowest earlier close) ÷ lowest earlier close × 100 | Below zero: the whole bar is under every earlier close |
| Sell, here | (low − highest earlier close) ÷ highest earlier close × 100 | Above zero: the whole bar is over every earlier close |

The sell line is Williams’ formula with the sign turned round and the current close left out. The buy line is its mirror image. Do not compare the readings with other VixFix indicators.

A customisation with wave volume and the VIX is in [Custom VixFix](../custom/Custom%20VixFix/README.md).

## Inputs

| Parameter | Default | Notes |
|-----------|---------|-------|
| Length 1 / 2 / 3 | 22 / 66 / 132 | About one, three, and six months of trading days |

Stocks often use 22/66/132. Shorter lookbacks suit faster markets.

## Citations

| Source | Citation | Role |
|--------|----------|------|
| Williams’ VixFix | Williams, L. [VixFix](https://www.ireallytrade.com/newsletters/VIXFix.pdf). | Original published description of the method |

See [Installation](../README.md#installation) and [License](../README.md#license) in the repository readme. The legal disclaimer is in [DISCLAIMER.md](../DISCLAIMER.md).
