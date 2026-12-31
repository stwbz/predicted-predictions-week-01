# CHANGELOG

## v2 — 2026-12-27
- Entry predicted-predictions-week-01 dari kit resmi make.fun (diunduh 27 Des 2026), strategi aman: posisi kecil (perps maks 2% equity/simbol, predictions maks 1%/kontrak), sinyal momentum MA4/MA12 ambang 0,2%, lantai equity 99.500 (stop -0,5% dari modal awal 100.000) memaksa flat.
- Order ter-tag mf1.<commit8>.<n>; target >=10 fills, >=80% ter-tag, MPPM>0 di atas cash par.
- Bind PREDICTED.json per race; API key tidak di repo.

## v2 revisi QC — 2026-12-27
- Default node+python disamakan: MAX_POSITION_FRAC perps 0,02 / predictions 0,01, SIGNAL_THRESHOLD 0,002, lantai equity 99.500 flat (stop -0,5%) di kedua jalur kode. Menjawab QC Alya.

## v3 retry transport — 2026-12-27
- GET retry maks 5x + Accept-Encoding gzip (proxy egress memotong respons chunked, IncompleteRead); POST order tidak di-retry.

## v4 preflight final — 2026-12-27
- CEO Gas lagi 09:04 WIB. README template resmi stwbz/predicted-predictions-week-01, .makefun/owner.json, entrypoint tunggal main.py ditulis ulang di sesi pembangun, main.ts dihapus. Parameter tetap maks 1% equity/kontrak, ambang 0,2%, lantai 99.500, hanya prediction market, tanpa fill terjadwal.

## v5 price source fallback — 2026-12-27
- Satu token basi membuat batch books Polymarket gagal HTTP 400 dan semua siklus dilewati. fetch_books kini fallback per token, hanya token gagal yang dilewati, kedua jalur Python+Node. Parameter strategi tidak berubah.

## v6 favorite carry — 2026-12-27
- Beli favorit YES 0,85-0,97 tahan settlement, 3% equity/kontrak maks 4 kontrak total 12%, lantai 99.500, hanya prediction market, Python+Node sama. Posisi lama 2 YES momentum ditutup sekali karena bukan favorit, bukan churn.

## v7 (31 Des 2026, CEO Gas via Kenn)
- Lantai equity 99.500 -> 70.000.
- Satu kontrak saja: Israel-Iran ceasefire YES harga 0,90-0,955, stake 27% equity.
- Posisi Israel lama ditahan sampai settlement (tidak dijual saat sinyal 0 selama equity >= 70.000).
- MIN_DAYS_TO_END 8 -> 0 agar kontrak settle sebelum tenggat bisa dipilih.
- Python+Node sama. Belum diaktifkan, belum submit; paket Drive untuk QC Kenn/Alya.
- Band atas 0,955 -> 0,962 (CEO via Kenn 31 Des 10:55 WIB), harga kandidat 0,959 kini masuk band.
