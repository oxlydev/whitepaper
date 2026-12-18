# 9 Tokenomics

## 9.1 Alokasi

<figure><img src=".gitbook/assets/id-figure-07.svg" alt="Alokasi supply maksimal 100.000.000 OXLY: komunitas 72%, tim 28%"><figcaption><p>Alokasi supply maksimal 100.000.000 OXLY: komunitas 72%, tim 28%</p></figcaption></figure>

| Alokasi | Porsi | OXLY | Kelompok |
|---|---:|---:|---|
| Airdrop Program | 37% | 37 jt | Komunitas |
| Staking Reward | 20% | 20 jt | Komunitas |
| Gas Subsidy | 15% | 15 jt | Komunitas |
| Core Contributors | 12% | 12 jt | Tim |
| Operational Cost | 10% | 10 jt | Tim |
| Foundation | 6% | 6 jt | Tim |
| **Total** | **100%** | **100 jt** | **Komunitas 72% · Tim 28%** |

Setiap alokasi memiliki kuota dan minter sendiri di kontrak token. Tidak ada alokasi likuiditas, presale, maupun cadangan yang bisa dijual proyek: OXLY pertama yang beredar sepenuhnya berasal dari klaim airdrop komunitas.

| Alokasi | Kegunaan | Mekanisme rilis |
|---|---|---|
| Airdrop Program | Distribusi ke komunitas dalam 3 sesi (Bab 13) | Di-mint saat peserta mengklaim |
| Staking Reward | Reward Oxly Staking (Bab 10) | Di-mint saat reward diklaim, maks. 4 jt per tahun |
| Gas Subsidy | Gas relay agar trading dengan OXG tanpa gas di BNB Smart Chain (Bab 6) | Di-mint sesuai pemakaian, maks. 360 rb per 30 hari |
| Core Contributors | Tim inti yang membangun Oxly | *Cliff* 12 bulan, lalu 16 tranche per kuartal |
| Operational Cost | Biaya rutin bulanan tim maintenance dan server | Linear per detik selama 5 tahun sejak TGE |
| Foundation | Audit & bug bounty, legal, marketing & kemitraan; dilaporkan publik tiap kuartal | *Cliff* 6 bulan, lalu linear 48 bulan |

## 9.2 Tata Kelola dan Aturan Mint (Minting Governance)

Pada saat deployment, supply beredar OXLY bernilai nol. Kontrak token menyimpan kuota dan penghitung mint (`minted`) untuk setiap alokasi; setiap permintaan mint ditolak (revert) apabila `minted + jumlah > kuota`.

* **Otorisasi Minter Terdaftar:** Hanya minter yang terdaftar yang dapat mint, dan masing-masing hanya dari alokasinya sendiri.
* **Penguncian Permanen Alokasi Berjadwal:** Minter Core Contributors, Operational Cost, Foundation (kontrak vesting) dan Airdrop Program (kontrak `OxlyAirdrop`) dikunci permanen dan tidak dapat diubah oleh siapa pun, termasuk owner.
* **Kontrol Multisig pada Pos Dinamis:** Minter Staking Reward dan Gas Subsidy dikelola multisig owner, tetapi tetap terikat mutlak pada kuota masing-masing.
* **Sifat Deflasi Permanen:** OXLY yang telah di-burn dihapus permanen dan tidak pernah kembali ke kuota mana pun. Supply maksimal efektif hanya dapat turun, tidak pernah naik.

## 9.3 Jadwal Vesting

Semua waktu dihitung dari TGE (bulan 0), yaitu awal airdrop sesi 1, saat market OXLY, Oxly Staking, dan Gas Staking dibuka. Tanggal TGE diset sekali oleh owner di kontrak dan diumumkan lebih dulu.

| Alokasi | Penerima | Cliff | Pola | Selesai |
|---|---|---|---|---|
| Core Contributors | Multisig tim | 12 bulan | 16 tranche × 750 rb OXLY tiap 3 bulan (bulan 12–57) | Bulan 57 |
| Foundation | Multisig foundation | 6 bulan | Linear per detik 48 bulan (125 rb OXLY/bulan) | Bulan 54 |
| Operational Cost | Dompet operasional | — | Linear per detik 60 bulan (±167 rb OXLY/bulan) | Bulan 60 |
| Airdrop Program | Peserta yang memenuhi syarat | — | 3 sesi; klaim penuh tanpa vesting, atau Klaim & Stake | Saat sesi 3 selesai |

Seluruh jadwal unlock dan alamat wallet tim ditampilkan di halaman publik platform, sehingga siapa saja dapat memeriksanya.

## 9.4 Emisi Terjadwal per Tahun

<figure><img src=".gitbook/assets/id-figure-08.svg" alt="Emisi maksimal alokasi berjadwal (juta OXLY). Airdrop sesi 2 dan 3 (maks. 29 jt) tidak terjadwal; masing-masing hanya menambah paling banyak sebesar kuotanya saat diumumkan dan dijalankan."><figcaption><p>Emisi maksimal alokasi berjadwal (juta OXLY). Airdrop sesi 2 dan 3 (maks. 29 jt) tidak terjadwal; masing-masing hanya menambah paling banyak sebesar kuotanya saat diumumkan dan dijalankan.</p></figcaption></figure>

| Aliran berbasis klaim (tambahan) | Batas atas |
|---|---|
| Reward staking | ≤ 4 jt per tahun, penuh hanya jika total stake > 16,7 jt |
| Gas Subsidy | ≤ 360 rb per 30 hari (±4,4 jt per tahun) |
| Airdrop sesi 2 dan 3 | Maks. 12 jt dan 17 jt, saat sesi diumumkan dan dijalankan |

Reward airdrop yang tidak diklaim serta kuota emisi staking yang tidak terpakai **tidak pernah di-mint**. Dengan demikian, emisi bersih aktual selalu sama atau lebih rendah dari batas di atas, dan terus tereduksi oleh burn.

## 9.5 Tahapan Supply Beredar (Circulating Supply Schedule)

| Linimasa | Peristiwa dan proyeksi supply beredar |
|---|---|
| **TGE (bulan 0)** | Airdrop sesi 1 (task X) dimulai dan market OXLY dibuka. Supply beredar 0, bertambah bertahap seiring klaim (maks. 8 jt). Pelepasan linear Operational Cost dimulai (±5.500 OXLY per hari). |
| **Bulan 2** | Sesi 1 berakhir (lebih cepat jika kuota 8 jt penuh). |
| **Bulan 5** | Masa klaim sesi 1 berakhir; beredar ≈ 8,8 jt OXLY. |
| **Bulan 6** | Pelepasan linear Foundation dimulai. |
| **Bulan 12** | Tranche pertama Core Contributors. |
| **Belum ditentukan** | Airdrop sesi 2 (maks. 12 jt) dan sesi 3 (maks. 17 jt), lalu program airdrop selesai. |
| **Bulan 54 · 57 · 60** | Foundation (6 jt), Core Contributors (12 jt), dan Operational Cost (10 jt) selesai. |

## 9.6 Peluncuran yang Adil (Fair Launch) dan Penemuan Harga (Price Discovery)

OXLY diluncurkan tanpa presale, tanpa pre-mint untuk likuiditas, dan tanpa harga yang ditetapkan atau dijaga tim. Proyek tidak pernah menjual OXLY dan tidak menyediakan USDT. OXLY pertama yang beredar berasal dari klaim airdrop komunitas, sedangkan sisi belinya datang dari pengguna yang membutuhkan OXLY untuk Gas Staking, staking, listing, dan launchpad. Harga terbentuk sepenuhnya dari transaksi antar-pengguna di order book Oxly.

Untuk perencanaan, whitepaper ini memakai **harga acuan $0,025**: pada harga itu, airdrop rata-rata 200 OXLY bernilai sekitar $5, ambang di mana penerima mulai menjual. Angka ini hanya asumsi perencanaan, bukan harga yang ditetapkan.
