# crypto-portfolio-tracker

[![CI](https://github.com/bynextex/crypto-portfolio-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/crypto-portfolio-tracker/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Command-line tool for tracking personal crypto holdings with live price calculations. Uses the Python standard library with zero mandatory third-party runtime dependencies.

Kripto para portfoyunuzu canli piyasa fiyatlari ve kar/zarar hesaplamalariyla takip eden komut satiri (CLI) araci. Python standart kutuphanesiyle calisir, calisma aninda harici bagimlilik gerektirmez.

## Capabilities / Ozellikler

### English
- Store crypto holdings with weighted-average purchase prices
- Fetch live spot prices via public market APIs
- Compute total valuation, unrealized P/L in USD and percent, and portfolio weightings
- Offline mode for fast local calculation without external network calls
- Export calculated portfolio metrics to CSV files

### Turkce
- Agirlikli ortalama alis maliyetiyle portfoy varliklarini yerel olarak saklama
- Ucretsiz halka acik API uzerinden anlik spot fiyat verisi cekme
- Toplam portfoy degeri, gerceklesmemis kar/zarar ($ ve %) ve varlik agirliklarini hesaplama
- Dis ag baglantisi olmadan yerel veriyle calismak icin cevrimdisi (`--offline`) mod
- Hesaplanan portfoy tablosunu CSV formatinda disa aktarma (`export` komutu)

## Usage / Kullanim

### Add Position / Varlik Ekleme
```bash
python -m portfolio.cli add btc 0.25 58000
python -m portfolio.cli add sui 500 2.15
```

### Display Portfolio / Portfoyu Goruntuleme
```bash
python -m portfolio.cli list
```

For offline summary using entry prices / Cevrimdisi ozet:
```bash
python -m portfolio.cli list --offline
```

### Export to CSV / CSV Formatinda Cikti Alma
```bash
python -m portfolio.cli export portfolio_export.csv
```

### Remove Position / Varlik Silme
```bash
python -m portfolio.cli remove sui
```

## Running Unit Tests / Testleri Calistirma

```bash
python -m unittest discover tests
```

## License / Lisans

MIT License. See LICENSE for details.

Author: bynextex (https://github.com/bynextex) | X: https://x.com/kuntekul
