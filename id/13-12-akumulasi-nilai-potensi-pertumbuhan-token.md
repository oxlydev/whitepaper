# 12 Akumulasi Nilai & Potensi Pertumbuhan Token

{% hint style="warning" %}
**Hanya ilustrasi.** Bab ini menjelaskan mekanisme yang mengaitkan aktivitas platform dengan permintaan dan supply OXLY memakai model sederhana dan input hipotetis. Angka-angka ini bukan prediksi, target harga, atau janji. Harga OXLY ditentukan pembeli dan penjual, dan bisa turun maupun naik.
{% endhint %}

## 12.1 Siklus Nilai

<figure><img src=".gitbook/assets/id-figure-11.svg" alt="figure"><figcaption><p></p></figcaption></figure>

Token OXLY mengakumulasi nilai melalui dua mekanisme fundamental yang bekerja secara simultan: pertumbuhan **permintaan** organik yang selaras dengan adopsi dan volume transaksi platform, serta pengendalian **supply** yang hanya terbit berdasarkan realisasi distribusi (on-demand mint) dan terus tereduksi secara permanen melalui mekanisme burn.

## 12.2 Katalis dan Penggerak Permintaan (Demand Drivers)

| Katalis Permintaan | Mekanisme Eksekusi | Karakteristik Permintaan |
|---|---|---|
| **Program Buyback** | Sebesar 80% dari biaya trading spot di ketiga jaringan dialokasikan untuk membeli OXLY secara langsung di pasar terbuka. | Berulang (recurring), bertumbuh selaras dengan peningkatan volume trading. |
| **Listing Token** | Setiap pengajuan proyek diwajibkan membayar biaya sebesar 50.000 OXLY (50% di-burn). | Berulang (recurring), meningkat seiring bertambahnya proyek baru yang masuk. |
| **Launchpad** | Setiap proyek yang meluncurkan token di launchpad Oxly membayar 50.000 OXLY (50% di-burn), untuk chain mana pun. | Berulang (recurring), meningkat seiring jumlah peluncuran. |
| **Diskon Biaya Trading** | Staking hingga 1.500.000 OXLY untuk memperoleh potongan biaya spot hingga 100%. | Terkunci (held/staked), meningkat seiring skala aktivitas trader dan market maker. |
| **Trading Tanpa Biaya Gas** | Trader aktif melakukan staking OXLY untuk memperoleh kuota kapasitas OXG. | Terkunci (held/staked), bertumbuh seiring frekuensi penempatan order. |
| **Reward Staking** | Partisipasi staking dengan imbal hasil hingga 24% APY tanpa periode penguncian (no lock-up). | Terkunci (held/staked), mengurangi likuiditas beredar secara sukarela. |
| **Kompensasi Kekurangan Gas** | Kekurangan kuota OXG dibayar menggunakan token OXLY untuk kemudian di-burn secara permanen. | Berulang (recurring), langsung mereduksi supply beredar. |

## 12.3 Dinamika Supply Beredar Terbatas dan Multi-Utilitas

### Asal Mula Distribusi Supply Beredar Awal

Tidak ada pihak internal yang memulai peluncuran dengan kepemilikan besar, dan proyek tidak pernah menjual OXLY. Selama enam bulan pertama sejak TGE, hampir seluruh OXLY yang beredar berasal dari klaim airdrop sesi 1—dan hanya di-mint saat peserta mengklaimnya.

| Sumber terjadwal, bulan 0–6 | OXLY maks. | Porsi |
|---|---:|---:|
| Airdrop (sesi 1), diperoleh komunitas | 8.000.000 | 88,9% |
| Operational Cost | 1.000.000 | 11,1% |
| Core Contributors (*cliff* 12 bulan) | 0 | 0% |
| Foundation (*cliff* 6 bulan) | 0 | 0% |
| **Total** | **9.000.000** | **100%** |

### Simulasi Kebutuhan Utilitas vs. Supply Terjadwal (Periode 6 Bulan Pertama)

| Kategori Utilitas | Asumsi Skenario Adopsi | Kebutuhan |
|---|---|---:|
| Oxly Gas Staking | 1.000 trader Tier 1, 200 Tier 2, 40 Tier 3, 10 Tier 4, dan 1 market maker Tier 5 | 7.400.000 OXLY |
| Oxly Staking | Partisipasi staking imbal hasil (yield) komunitas | 1.000.000 OXLY |
| Biaya Listing Token | 5 listing per bulan selama 6 bulan (30 × 50.000 OXLY) | 1.500.000 OXLY |
| Biaya Launchpad | 10 peluncuran dalam 6 bulan (10 × 50.000 OXLY) | 500.000 OXLY |
| **Total Kebutuhan dari Utilitas Platform** | **Akumulasi permintaan utilitas pada 6 bulan pertama** | **10.400.000 OXLY** |
| **Supply Terjadwal Maksimal** | Batas emisi maksimal pada periode yang sama | **9.000.000 OXLY** |

<figure><img src=".gitbook/assets/id-figure-12.svg" alt="Kebutuhan utilitas platform dibandingkan supply terjadwal maksimal, bulan 0–6 (juta OXLY, skenario contoh)"><figcaption><p>Kebutuhan utilitas platform dibandingkan supply terjadwal maksimal, bulan 0–6 (juta OXLY, skenario contoh)</p></figcaption></figure>

Pada skenario adopsi moderat ini, kebutuhan utilitas platform sendiri melampaui supply terjadwal maksimal enam bulan pertama sebesar **1.400.000 OXLY**—sebelum memperhitungkan buyback maupun holder yang menahan aset. Karena seluruh kuota mint dikunci di kontrak token, protokol tidak dapat menambah supply untuk merespons permintaan; penyeimbangannya sepenuhnya lewat harga di pasar terbuka (price discovery).

## 12.4 Model Buyback

| | Nama | Rumus |
|---|---|---|
| **BB** | ****Buyback Tahunan (USD)****<br>*Annual Buyback* | BB = Volume Spot Harian × 365 × 0,2% × 80% = Volume Spot Harian × 0,584 |

*Keterangan: 365 = hari per tahun · 0,2% = fee maker 0,1% + fee taker 0,1% per trade · 80% = porsi fee untuk buyback & burn.*

<figure><img src=".gitbook/assets/id-figure-13.svg" alt="Buyback & burn tahunan menurut volume spot harian (juta USD, kotor)"><figcaption><p>Buyback & burn tahunan menurut volume spot harian (juta USD, kotor)</p></figcaption></figure>

| Pangsa volume spot DEX 3 chain saat ini | Volume harian | Buyback tahunan |
|---|---:|---:|
| 0,1% | ~$5,3 jt | ~$3,1 jt |
| 0,5% | ~$26,3 jt | ~$15,4 jt |
| 1,0% | ~$52,6 jt | ~$30,7 jt |
| 2,0% | ~$105,2 jt | ~$61,4 jt |

*Volume spot DEX di tiga chain ±$158 miliar pada September 2026 (±$5,3 miliar per hari, Bab 3.3). Diskon fee untuk staker menurunkan buyback secara proporsional.*

## 12.5 Rasio Buyback terhadap Market Cap (Buyback Yield)

| | Nama | Rumus |
|---|---|---|
| **BY** | ****Buyback Yield****<br>*Buyback to Market Cap Ratio* | Buyback Yield = (Nilai Buyback Tahunan) ÷ (Market Cap Beredar (Circulating Market Cap)) |

Pemodelan pada bagian ini memakai asumsi konservatif 25.000.000 OXLY beredar—lebih dari dua kali lipat supply terjadwal pada akhir Tahun ke-1 (11.500.000 OXLY).

| Harga | Market cap (25 jt) | Yield @ $0,1 jt/hari | @ $1 jt/hari | @ $5 jt/hari |
|---:|---:|---:|---:|---:|
| $0,01 | $0,25 jt | 23,4% | 234% | 1.168% |
| $0,025 | $0,63 jt | 9,3% | 93,4% | 467% |
| $0,05 | $1,25 jt | 4,7% | 46,7% | 234% |
| $0,10 | $2,50 jt | 2,3% | 23,4% | 117% |
| $0,25 | $6,25 jt | 0,9% | 9,3% | 46,7% |

Rasio buyback yield di atas 100% mengindikasikan bahwa dalam rentang waktu satu tahun, alokasi dana buyback protokol harus menyerap jumlah token OXLY yang lebih besar daripada keseluruhan supply beredar pada tingkat harga tersebut—suatu kondisi yang secara matematis tidak dapat tercapai tanpa adanya apresiasi harga pasar. Oleh karena itu, mekanisme buyback menciptakan **tekanan beli (upward price pressure) yang terakumulasi secara progresif seiring meningkatnya volume perdagangan**, hingga tingkat yield mencapai titik keseimbangan (equilibrium) dengan likuiditas jual di pasar.

## 12.6 Titik Impas Emisi (Emission Break-Even Threshold)

| | Nama | Rumus |
|---|---|---|
| **BEP** | ****Volume Harian Titik Impas****<br>*Break-Even Daily Volume* | Volume Titik Impas = (Emisi Terjadwal Tahunan × Harga OXLY) ÷ 0,584 |

| Harga | Tahun 1 (11,5 jt) | Tahun 2–4 (6,5 jt/tahun) | Sesi airdrop 2 (maks. 12 jt) | Sesi airdrop 3 (maks. 17 jt) |
|---:|---:|---:|---:|---:|
| $0,01 | $0,20 jt/hari | $0,11 jt/hari | + $0,21 jt/hari | + $0,29 jt/hari |
| $0,025 | $0,49 jt/hari | $0,28 jt/hari | + $0,51 jt/hari | + $0,73 jt/hari |
| $0,05 | $0,98 jt/hari | $0,56 jt/hari | + $1,03 jt/hari | + $1,46 jt/hari |
| $0,10 | $1,97 jt/hari | $1,11 jt/hari | + $2,05 jt/hari | + $2,91 jt/hari |

Pada tingkat volume perdagangan di atas titik impas (break-even point), nilai beli yang dihasilkan oleh program buyback protokol melampaui nilai seluruh alokasi emisi terjadwal yang masuk ke dalam peredaran—bahkan dalam skenario ekstrem di mana 100% token yang baru dirilis langsung dijual ke pasar. Setelah Tahun ke-5, seluruh jadwal vesting selesai dan emisi terjadwal menjadi nol, sehingga tingkat volume perdagangan yang sama memberikan dampak deflasi bersih yang jauh lebih besar.

## 12.7 Permintaan Inelastis dari Utilitas Produk (Price-Inelastic Product Demand)

| Aktivitas produk (contoh) | OXLY dibeli dari pasar / tahun | OXLY di-burn / tahun |
|---|---:|---:|
| 10 listing per bulan | 6.000.000 | 3.000.000 |
| 25 listing per bulan | 15.000.000 | 7.500.000 |
| 5 peluncuran launchpad per bulan | 3.000.000 | 1.500.000 |
| 10 market maker di Tier 5 | 15.000.000 di-stake | — |

Aliran permintaan ini beroperasi di luar mekanisme buyback berbasis biaya transaksi dan bersifat independen terhadap fluktuasi harga pasar OXLY. Karena tarif biaya listing dan launchpad (50.000 OXLY) didenominasikan secara tetap dalam unit token OXLY, setiap proyek wajib menyerap jumlah unit token yang konstan dari pasar terbuka tanpa memandang valuasi harga token saat transaksi dilakukan.

## 12.8 Pemodelan Simulasi Aliran Token (24-Month Token Flow Simulation)

Oxly memodelkan dinamika aliran bersih token (net token flow) sepanjang 24 bulan pertama ke dalam tiga skenario adopsi, dengan membandingkan seluruh sumber penerbitan supply baru—mencakup airdrop (sesi 2 dan 3 diasumsikan setiap enam bulan dengan kuota maksimal), jadwal vesting, reward staking, dan Gas Subsidy—terhadap OXLY yang terkunci di kontrak staking serta yang di-burn dari biaya listing dan launchpad. Metodologi pemodelan ini dirancang berdasarkan unit riil token sehingga hasilnya bersifat objektif dan tidak bergantung pada asumsi fluktuasi harga pasar.

| Asumsi di bulan 24 | Low | Base | High |
|---|---:|---:|---:|
| Volume spot harian | $0,5 jt | $3 jt | $10 jt |
| Pengguna Gas Staking (Tier 1/2/3/4/5) | 300/50/10/2/0 | 1.000/200/40/10/1 | 2.000/400/60/15/2 |
| Porsi OXLY beredar di Oxly Staking | 15% | 25% | 30% |
| Listing · launchpad per bulan | 2 · 1 | 5 · 2 | 15 · 5 |
| Gas Subsidy per bulan | 50 rb | 150 rb | 300 rb |

<figure><img src=".gitbook/assets/id-figure-14.svg" alt="Ke mana OXLY yang dirilis mengalir, skenario Base, sebelum buyback & burn (juta OXLY). Ketiga lapisan berjumlah sama dengan total OXLY dirilis; separuh biaya listing dan launchpad yang masuk operasional dihitung kembali ke free float."><figcaption><p>Ke mana OXLY yang dirilis mengalir, skenario Base, sebelum buyback & burn (juta OXLY). Ketiga lapisan berjumlah sama dengan total OXLY dirilis; separuh biaya listing dan launchpad yang masuk operasional dihitung kembali ke free float.</p></figcaption></figure>

<figure><img src=".gitbook/assets/id-figure-15.svg" alt="Porsi OXLY dirilis yang bebas diperdagangkan (free float), sebelum buyback & burn. Makin rendah, makin banyak OXLY yang tertahan di staking dan utilitas."><figcaption><p>Porsi OXLY dirilis yang bebas diperdagangkan (free float), sebelum buyback & burn. Makin rendah, makin banyak OXLY yang tertahan di staking dan utilitas.</p></figcaption></figure>

<figure><img src=".gitbook/assets/id-figure-16.svg" alt="Akumulasi dana USD dari 80% fee trading spot yang dialokasikan untuk buyback & burn, setelah diskon fee staker."><figcaption><p>Akumulasi dana USD dari 80% fee trading spot yang dialokasikan untuk buyback & burn, setelah diskon fee staker.</p></figcaption></figure>

| Skenario | Bulan | OXLY dirilis | Tertahan di staking | Free float | Akumulasi USD buyback |
|---|---:|---:|---:|---:|---:|
| Low | 12 | 18,4 jt | 3,5 jt | 77% | $0,08 jt |
| Low | 24 | 38,6 jt | 7,3 jt | 77% | $0,29 jt |
| Base | 12 | 22,0 jt | 9,2 jt | 51% | $0,43 jt |
| Base | 24 | 46,1 jt | 18,9 jt | 51% | $1,57 jt |
| High | 12 | 26,0 jt | 14,5 jt | 26% | $1,28 jt |
| High | 24 | 54,7 jt | 29,8 jt | 26% | $4,84 jt |

### Implikasi dan Hasil Utama Simulasi

Hasil pemodelan menunjukkan dampak langsung dari penguncian utilitas terhadap likuiditas pasar sekunder: pada skenario Base, sekitar 40% dari total OXLY yang dirilis terkunci di kontrak staking dan sebagian lagi di-burn dari biaya listing dan launchpad, menyisakan sekitar setengahnya yang beredar bebas (free float)—bahkan sebelum memperhitungkan penyusutan supply akibat mekanisme buyback. Pada skenario High, rasio free float menyusut hingga sekitar 26% dari total rilis. Rasio free float yang lebih tipis secara struktural meningkatkan sensitivitas pasar (price elasticity), di mana setiap aliran modal yang masuk maupun keluar akan menghasilkan dampak pergerakan harga yang lebih besar ke kedua arah.
