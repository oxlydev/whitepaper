# G Lampiran: Estimasi Model Harga OXLY

{% hint style="warning" %}
**Estimasi, bukan jaminan.** Lampiran ini memperkirakan bagaimana adopsi, volume trading, staking, dan arus pembeli baru dapat memengaruhi harga OXLY, mulai dari harga acuan perencanaan $0,025. Semua angka adalah **estimasi** yang sepenuhnya bergantung pada asumsi di bawah. Harga sebenarnya ditentukan pasar dan bisa jauh lebih rendah maupun lebih tinggi, termasuk turun di bawah harga awal. Estimasi ini bukan prediksi, target, janji imbal hasil, atau ajakan membeli. Baca Bab 17 (Risiko & Disclaimer).
{% endhint %}

## G-1. Rumus Estimasi

| | Nama | Rumus |
|---|---|---|
| **P** | ****Harga Bulan Berikutnya****<br>*ε = 0,5 · perubahan −40%…+60%/bulan* | P<sub>t+1</sub> = P<sub>t</sub> × [1 + ε × (Permintaan − Penjualan) ÷ (Free Float)] |
| **D** | ****Permintaan (OXLY)****<br>*Demand* | Buyback + Pembeli Baru + Listing & Launchpad + Stake Baru |
| **S** | ****Penjualan (OXLY)****<br>*Supply ke pasar* | Airdrop × % Dijual + Operational + Gas Subsidy + 30% Contributors + 50% Foundation + 30% Reward Staking + 50% Biaya Listing & Launchpad (porsi operasional) |

*Harga acuan $0,025 (bukan harga yang ditetapkan: proyek tidak menjual OXLY). Seluruh komponen permintaan dan penjualan dihitung dalam satuan OXLY per bulan.*

## G-2. Pembeli Baru dan Market Cap

Pembeli yang membelanjakan **I dolar** membeli I ÷ P OXLY. Dari rumus di atas:

| | Nama | Rumus |
|---|---|---|
| **ΔP** | ****Kenaikan Harga****<br>*Price Impact* | ΔP ÷ P = ε × I ÷ (P × Free Float) |
| **ΔMC** | ****Kenaikan Market Cap****<br>*Market Cap Impact* | ΔMcap = ε × I × Beredar ÷ (Free Float) |

| Kondisi | Beredar ÷ FreeFloat | Estimasi market cap bertambah per $1 pembelian |
|---|---:|---:|
| 80% beredar bebas | 1,25 | $0,63 |
| 50% beredar bebas | 2,0 | $1,00 |
| 25% beredar bebas | 4,0 | $2,00 |
| 10% beredar bebas | 10,0 | $5,00 |

Makin banyak OXLY tertahan di staking, Gas Staking, dan listing, makin kecil free float dan makin besar dampak setiap dolar pembelian. Arah sebaliknya juga berlaku: setiap dolar penjualan menurunkan market cap dengan pengali yang sama.

## G-3. Asumsi Skenario (Nilai di Bulan 24)

| Asumsi | Low | Base | High |
|---|---:|---:|---:|
| Volume spot harian | $50 rb → $500 rb | $200 rb → $3 jt | $500 rb → $10 jt |
| Pembeli baru per bulan · rata-rata beli | 50 → 500 · $100 | 200 → 3.000 · $200 | 500 → 10.000 · $300 |
| Gas Staking (Tier 1/2/3/4/5) | 300/50/10/2/0 | 1.000/200/40/10/1 | 2.000/400/60/15/2 |
| Porsi beredar di Oxly Staking | 15% | 25% | 30% |
| Listing · launchpad per bulan | 2 · 1 | 5 · 2 | 15 · 5 |
| Gas Subsidy per bulan | 50 rb | 150 rb | 300 rb |
| Airdrop diklaim · langsung dijual | 70% · 60% | 80% · 45% | 90% · 30% |
| Rata-rata diskon fee | 10% | 15% | 20% |

## G-4. Hasil Estimasi

<figure><img src=".gitbook/assets/id-figure-21.svg" alt="Estimasi harga OXLY per skenario, dimulai dari harga acuan $0,025 (skala logaritmik)."><figcaption><p>Estimasi harga OXLY per skenario, dimulai dari harga acuan $0,025 (skala logaritmik).</p></figcaption></figure>

<figure><img src=".gitbook/assets/id-figure-22.svg" alt="Estimasi market cap beredar per skenario (skala logaritmik)."><figcaption><p>Estimasi market cap beredar per skenario (skala logaritmik).</p></figcaption></figure>

| Skenario | Bulan | Estimasi harga | Beredar | Free float | Volume harian | Estimasi market cap | Mcap per $1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Low | 6 | $0,0219 | 7,0 jt | 5,3 jt | $0,15 jt | $0,15 jt | $0,66 |
| Low | 12 | $0,0252 | 18,4 jt | 14,2 jt | $0,27 jt | $0,46 jt | $0,65 |
| Low | 24 | $0,0338 | 38,6 jt | 29,7 jt | $0,50 jt | $1,3 jt | $0,65 |
| Base | 6 | $0,0927 | 8,5 jt | 3,9 jt | $0,81 jt | $0,78 jt | $1,09 |
| Base | 12 | $0,1865 | 22,0 jt | 11,1 jt | $1,54 jt | $4,1 jt | $0,99 |
| Base | 24 | $0,3412 | 46,1 jt | 23,4 jt | $3,00 jt | $15,8 jt | $0,98 |
| High | 6 | $0,2621 | 10,2 jt | 2,1 jt | $2,57 jt | $2,7 jt | $2,47 |
| High | 12 | $1,0591 | 26,0 jt | 6,8 jt | $5,04 jt | $27,6 jt | $1,91 |
| High | 24 | $2,6609 | 54,7 jt | 14,2 jt | $10,00 jt | $145,5 jt | $1,93 |

* **Low:** harga sempat turun ke ±$0,0187 karena penjualan airdrop sesi 1 lebih besar dari permintaan, lalu pulih perlahan. Volume dan adopsi adalah syarat utama.
* **Base:** ±13,6× dari harga acuan dalam 24 bulan, market cap ±$15,8 jt dengan volume $3 jt per hari.
* **High:** naik tajam karena staking dan Gas Staking menahan sebagian besar supply (free float ±26%).

## G-5. Keterbatasan Estimasi

1. Elastisitas ε adalah asumsi: ε = 0,25 kira-kira separuh kenaikan, ε = 1,0 kira-kira dua kali lipat.
2. Porsi airdrop yang langsung dijual sangat menentukan arah harga di 6 bulan pertama.
3. Kondisi pasar kripto umum (bear market) tidak dimodelkan.
4. Skenario High bergantung pada market maker Tier 5 dan ribuan staker.
5. Sesi airdrop 2 dan 3 diasumsikan setiap 6 bulan dengan kuota maksimal; jika lebih lambat atau kuotanya lebih kecil (harga lebih tinggi), supply lebih kecil.
