# crypto-portfolio-tracker

[![CI](https://github.com/bynextex/crypto-portfolio-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/crypto-portfolio-tracker/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Command-line tool for tracking personal crypto holdings with live price calculations. Uses the Python standard library with zero mandatory third-party runtime dependencies.

Kripto para portföyünüzü canlı piyasa fiyatları ve kar/zarar hesaplamalarıyla takip eden komut satırı (CLI) aracı. Python standart kütüphanesiyle çalışır, çalışma anında harici bağımlılık gerektirmez.

## Capabilities / Özellikler

### English
- Store crypto holdings with weighted-average purchase prices
- Fetch live spot prices via public market APIs
- Compute total valuation, unrealized P/L in USD and percent, and portfolio weightings
- Offline mode for fast local calculation without external network calls
- Export calculated portfolio metrics to CSV files

### Türkçe
- Ağırlıklı ortalama alış maliyetiyle portföy varlıklarını yerel olarak saklama
- Ücretsiz halka açık API üzerinden anlık spot fiyat verisi çekme
- Toplam portföy değeri, gerçekleşmemiş kar/zarar ($ ve %) ve varlık ağırlıklarını hesaplama
- Dış ağ bağlantısı olmadan yerel veriyle çalışmak için çevrimdışı (`--offline`) mod
- Hesaplanan portföy tablosunu CSV formatında dışa aktarma (`export` komutu)

## Usage / Kullanım

### Add Position / Varlik Ekleme
```bash
python -m portfolio.cli add btc 0.25 58000
python -m portfolio.cli add sui 500 2.15
```

### Display Portfolio / Portföyü Görüntüleme
```bash
python -m portfolio.cli list
```

For offline summary using entry prices / Çevrimdışı özet:
```bash
python -m portfolio.cli list --offline
```

### Export to CSV / CSV Formatında Çıktı Alma
```bash
python -m portfolio.cli export portfolio_export.csv
```

### Remove Position / Varlık Silme
```bash
python -m portfolio.cli remove sui
```

## Running Unit Tests / Testleri Çalıştırma

```bash
python -m unittest discover tests
```

## License / Lisans

MIT License. See LICENSE for details.

Author: bynextex (https://github.com/bynextex) | X: https://x.com/kuntekul
