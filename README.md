# crypto-portfolio-tracker

Command-line tool for tracking personal crypto holdings with live price calculations.

Uses the Python standard library with no mandatory third-party runtime dependencies.

## Capabilities

- Store crypto holdings with weighted-average purchase prices
- Fetch live spot prices via public market APIs
- Compute total valuation, unrealized P/L in USD and percent, and portfolio weightings
- Offline mode for fast local calculation without external network calls

## Usage

### Add Position
```bash
python -m portfolio.cli add btc 0.25 58000
python -m portfolio.cli add sui 500 2.15
```

### Display Portfolio
```bash
python -m portfolio.cli list
```

For offline summary using entry prices:
```bash
python -m portfolio.cli list --offline
```

### Remove Position
```bash
python -m portfolio.cli remove sui
```

## Running Unit Tests

```bash
python -m unittest discover tests
```

## License

MIT License. See LICENSE for details.

Author: bynextex (https://github.com/bynextex) | X: https://x.com/kuntekul
