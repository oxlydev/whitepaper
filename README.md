# Oxly Whitepaper

**Place Your Order. Keep Your Keys.**

Oxly is a non-custodial, on-chain order book exchange on BNB Smart Chain, Ethereum, and Solana.

| Language | GitBook source | PDF |
|---|---|---|
| English (authoritative) | [`en/`](en/README.md) | [oxly-whitepaper-en.pdf](pdf/oxly-whitepaper-en.pdf) |
| Bahasa Indonesia | [`id/`](id/README.md) | [oxly-whitepaper-id.pdf](pdf/oxly-whitepaper-id.pdf) |

## GitBook

Each language folder is a self-contained GitBook space with its own `.gitbook.yaml`, `README.md`, and `SUMMARY.md`.
To publish, create one GitBook space per language, enable **Git Sync** with this repository, and set the
**project directory** to `en` or `id`.

## Building the figures and PDFs

```bash
python3 scripts/tokenomic_model.py .            # tokenomic tables (printed) + figures 07–09, 12, 14–17, 21–22 (id, en)
python3.9 scripts/build_pdf.py id               # GitBook markdown → build/oxly-whitepaper-id.html (Paged.js)
node scripts/render_pdf.mjs build/oxly-whitepaper-id.html pdf/oxly-whitepaper-id.pdf   # headless Chromium
```

Needs matplotlib, python-markdown and Playwright's Chromium (`~/.cache/ms-playwright`, or `CHROME=<path>`).

## Disclaimer

This whitepaper is for informational purposes only. It is not an offer, solicitation, or recommendation in respect of
any asset, nor investment, legal, tax, or financial advice. See Section 17 of the whitepaper.
