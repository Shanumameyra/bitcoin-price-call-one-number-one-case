# NOTES — Bitcoin Price Call: One Number, One Case

- Bounty: `u-azazex-bitcoin-price-call-one-number-one-case-95e06b78` ($2, winner-takes-all)
- Deadline: 5 Des 2026 20:49 WIB
- Repo: Shanumameyra/bitcoin-price-call-one-number-one-case
- Account: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr

## Harga BTC saat build

- CoinGecko, 4 Des 2026 ~10:12 WIB: **$52,221**
- Koordinator sebelumnya (~08:55 WIB): $52,563 — turun ~$340 dalam ~1,5 jam, tren turun berlanjut.

## Prediksi

- **$51,850** untuk 21:00 WIB (14:00 UTC) 5 Des 2026 (~36 jam ke depan).
- Alasan: slide dari $59,807 (28 Nov) ke $52,221 — momentum turun; support
  $52,000 tipis; demand berikutnya dekat $51,800. Invalidation: reclaim $54,000.

## Teks entry final (205 karakter)

> BTC $51,850 at 21:00 WIB, 5 Dec 2026. Slide from $59,807 on 28 Nov to $52,221 now keeps momentum down; $52,000 support is thin and next demand sits near $51,800. If BTC reclaims $54,000, the call is wrong.

## Tes lokal

- main.py dijalankan 2x ke lokasi fresh (/tmp/btc-test1, /tmp/btc-test2):
  output byte-identik.
- sha256 output: `73eba46622eb83cc979a4095d8a3c2250c4eb77d4718d5406955bc825958e335`
- 205 karakter, UTF-8, 1–280, bukan whitespace saja — gate VALID.
- Run langsung main.py (path /output asli): menulis /output/entry.txt, sha256 sama.

## Commit

- Commit: `dcb6b3b15bdb473f0f7ec8dae2d1921701e745e0`
- Remote HEAD terverifikasi sama (git ls-remote origin HEAD).
- Repo dibuat 2026-12-04T03:13:03Z (setelah opensAt 03:03:00Z), public,
  homepage https://make.fun, topic makefun.
