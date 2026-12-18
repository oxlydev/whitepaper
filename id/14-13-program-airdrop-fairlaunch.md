# 13 Program Airdrop (Fairlaunch)

## 13.1 Gambaran Umum

**37.000.000 OXLY** (37% supply) dibagikan ke komunitas dalam **3 sesi**, masing-masing dengan kuota maksimal yang dijaga kontrak `OxlyAirdrop`. TGE adalah awal sesi 1: market OXLY/USDT, Oxly Staking, dan Gas Staking dibuka hari itu, dan supply beredar dimulai dari 0 lalu naik bertahap seiring klaim. Program dibuat singkat agar pasar tidak terus-menerus menerima token gratis.

<figure><img src=".gitbook/assets/id-figure-17.svg" alt="Kuota airdrop per sesi, total 37 juta OXLY"><figcaption><p>Kuota airdrop per sesi, total 37 juta OXLY</p></figcaption></figure>

| Sesi | Fokus | Waktu | Perkiraan peserta | Kuota maks. | Porsi supply |
|---|---|---|---:|---:|---:|
| 1 | Komunitas: task di X (Twitter) | 2 bulan sejak TGE; klaim dibuka sejak sesi dimulai | 40.000 | 8 jt | 8% |
| 2 | Produk: memakai fitur baru Oxly, misalnya Perpetual | Belum ditentukan | ±50.000 | 12 jt | 12% |
| 3 | Produk berikutnya | Belum ditentukan | ±100.000 | 17 jt | 17% |
| **Total** |   |   |   | **37 jt** | **37%** |

### Mekanisme Pelaksanaan Sesi (Session Execution Mechanics)

* **Sesi 1:** dimulai saat TGE dan berjalan 2 bulan dengan komponen pada Bab 13.3, rata-rata 200 OXLY per peserta. Setiap hitungan yang lolos bisa langsung diklaim, sehingga peserta bisa segera trading atau men-stake OXLY-nya. Jika kuota 8 jt penuh lebih cepat, sesi 1 langsung berakhir.
* **Sesi 2 dan 3:** menghargai pengguna yang benar-benar mencoba produk baru. Model dan waktunya belum ditentukan; jadwal, syarat, dan kuotanya diumumkan sebelum sesi dimulai. Kuota mengikuti rumus `jumlah peserta × nilai target per peserta ÷ harga pasar OXLY saat sesi dimulai`, dan tidak pernah melewati batas maksimal di tabel; jika harga naik, OXLY yang dibagikan otomatis lebih sedikit.
* **Kemandirian Sesi:** setiap sesi berdiri sendiri. Sisa kuota tidak dibawa ke sesi berikutnya. Tanggal sesi dicatat di kontrak `OxlyAirdrop` oleh owner sebelum sesi dimulai; sesi tidak pernah tumpang tindih.
* **Multiplier Holder:** peserta yang masih memegang atau men-stake airdrop dari sesi sebelumnya mendapat kuota 2× di sesi berikutnya.
* **Penyelesaian Program:** program airdrop selesai setelah sesi 3. Tidak ada alokasi airdrop lanjutan.

## 13.2 Persyaratan Partisipasi (Eligibility Requirements)

Syarat 1 dan 2 adalah **syarat utama**: selama belum lengkap, peserta belum bisa mengirim post, belum mendapat reward Engage, dan link referral belum aktif. Syarat 3 hanya diperlukan sebelum klaim.

1. ****Otorisasi Akun dan Pengikatan Dompet**.** Melakukan pendaftaran melalui autentikasi X OAuth untuk mengikat satu akun X secara eksklusif ke satu alamat dompet (wallet). Usia akun X harus lebih dari 1 tahun.
2. ****Verifikasi Tugas Sosial**.** Mengikuti (follow) akun resmi Oxly di platform X, menghubungkan akun Telegram, serta bergabung ke dalam grup komunitas dan kanal pengumuman resmi Oxly di Telegram.
3. ****Transaksi Sebelum Klaim**.** Mengeksekusi sekurang-kurangnya satu transaksi trading di Oxly sebelum klaim pertama. Reward tetap terkumpul walau transaksi belum dilakukan.

## 13.3 Komponen

* **1 · Social Campaign** — Posting tentang Oxly di X. Engagement dihitung pada hari ke-10, 20, dan 30 setelah post dikirim: **1 OXLY per retweet** dan **4 OXLY per komentator unik**, sama untuk semua akun. Post direview otomatis (aturan + AI); post yang meragukan diputuskan admin, dan sebagian kecil yang lolos dicek ulang admin.
* **2 · Engage** — Berkomentar di **100 post teratas minggu ini**: **0,1 OXLY per post** yang masih di top 100 final saat minggu ditutup. Hanya untuk peserta yang syarat utamanya lengkap.
* **3 · Referral bertingkat** — L1 5 referral → 2% · L2 20 → 4% · L3 50 → 6% · L4 100 → 10% dari perolehan referral. Bonus dibayar dari kuota sesi, tidak memotong reward teman yang diajak.
* **4 · Volume Trading** — Rencana untuk sesi produk (sesi 2 dan 3, belum ditentukan), volume spot di BNB Smart Chain per sesi: 0–1 rb USDT → 200 · 1–10 rb → 800 · >10 rb → 2.400 OXLY. Pair OXLY dihitung 2×.

| | Nama | Rumus |
|---|---|---|
| **RC** | ****Reward Social Campaign****<br>*per hitungan (hari ke-10, 20, 30)* | RC = ΔRetweet × 1 OXLY + ΔKomentator Unik × 4 OXLY |
| **HB** | ****Hak Bonus Referral****<br>*Σ atas seluruh referral valid* | HB = % Level × Σ (Reward Campaign + Reward Volume) |
| **BR** | ****Bonus Referral Baru****<br>*New Referral Bonus* | BR = max(0, HB − Bonus yang Sudah Diterima) |

### Kriteria Validasi dan Pengecualian Perhitungan (Anti-Sybil & Wash-Trading Filters)

* **Pengecualian Interaksi Sosial:** Aktivitas like, quote tweet, interaksi yang berasal dari akun penulis sendiri, serta interaksi dari akun dengan usia registrasi ≤ 1 tahun tidak diperhitungkan dalam kalkulasi poin. Selain itu, kontribusi dari satu akun komentator dibatasi maksimal 3 kali dalam periode 24 jam.
* **Pengecualian Volume Trading:** Transaksi dengan diri sendiri (self-trading), transaksi antar-dompet yang teridentifikasi memiliki keterkaitan (related wallets), serta volume perdagangan dengan tarif biaya 0% (zero-fee volume) dikecualikan dari perhitungan volume yang memenuhi syarat.
* **Batas per Peserta:** per sesi maksimal **2.000 OXLY** dari Social Campaign + Engage, dan **2.000 OXLY** terpisah dari bonus Referral.
* **Penyesuaian Parameter Sesi:** Seluruh ketetapan di atas merupakan parameter dasar awal (baseline parameters) yang dapat disesuaikan pada setiap sesi airdrop dan akan diumumkan secara resmi sebelum sesi terkait mulai berlaku.

## 13.4 Mekanisme dan Aturan Klaim (Claim Mechanics)

| Parameter Aturan | Spesifikasi Teknis & Ketentuan |
|---|---|
| Model Akumulasi | **Kumulatif (Cumulative Claim Model):** Sistem Oxly menerbitkan tanda tangan kriptografis berstandar EIP-712 untuk mengotorisasi total hak kumulatif alamat dompet (wallet); pengguna mengeksekusi klaim atas selisih antara total hak kumulatif tersebut dengan jumlah yang telah diklaim sebelumnya (`Klaim = Total Hak − Sudah Diklaim`). |
| Cakupan & Waktu Klaim | Seluruh komponen reward satu sesi digabungkan dalam satu transaksi klaim. Klaim dibuka **sejak sesi dimulai**: setiap hitungan yang lolos langsung bisa diklaim, dan peserta boleh klaim berkali-kali. |
| Cara Klaim | **Klaim penuh** (100% cair, tanpa vesting linear) atau **Klaim & Stake** (`claimAndStake`), yang langsung memasukkan OXLY ke Oxly Staking dan mulai mendapat APY. |
| Biaya Gas (Gas Fee) | Ditanggung sepenuhnya oleh pengguna dalam denominasi BNB saat mengeksekusi transaksi klaim pada jaringan BNB Smart Chain. |
| Tenggat Waktu Klaim | Berlaku sampai **90 hari setelah sesi berakhir**; seluruh alokasi reward yang tidak diklaim hingga tenggat waktu berakhir **tidak akan pernah di-mint**. |
| Penutupan & Batas Kuota | Apabila kuota sesi penuh, sesi langsung berakhir: pengiriman post ditutup dan sistem mengakhiri sesi di kontrak secara otomatis. Kredit yang tidak muat di sisa kuota atau batas peserta **tidak dibayar sama sekali** (bukan sebagian), dan tidak dialihkan ke sesi berikutnya. Post yang dikirim sebelum sesi berakhir tetap dihitung sampai hari ke-30 selama kuota masih ada. |

## 13.5 Protokol Mitigasi Sybil (Anti-Sybil Safeguards)

Untuk menjaga integritas distribusi dan memastikan bahwa reward hanya tersalurkan kepada peserta organik yang valid, Oxly menerapkan filter verifikasi berlapis:

* **Verifikasi Identitas & Usia Akun:** Pengikatan eksklusif satu akun X per alamat dompet melalui autentikasi OAuth, dengan syarat usia registrasi akun X > 1 tahun.
* **Validasi Aktivitas Riil:** Kewajiban mengeksekusi minimal satu transaksi trading di Oxly sebelum klaim.
* **Moderasi Interaksi Sosial:** Review post otomatis dengan AI dan admin, peninjauan kualitas terhadap komentar yang dipublikasikan serta pembatasan frekuensi maksimal 3 komentar per 24 jam untuk setiap akun.
* **Penyaringan Manipulasi Volume:** Pengecualian otomatis terhadap transaksi self-trading, aktivitas antar-dompet yang teridentifikasi memiliki keterkaitan (related wallets), serta volume perdagangan dengan tarif biaya nol (zero-fee volume).

## 13.6 Mesin Pertumbuhan Berbasis Komunitas (Community-Driven Growth Engine)

Program Fairlaunch dirancang secara strategis sebagai mesin pemasaran dan akuisisi pengguna utama bagi ekosistem Oxly. Alih-alih mengalokasikan anggaran untuk belanja iklan konvensional yang bersifat satu arah, Oxly mendistribusikan nilai secara langsung kepada komunitas dalam bentuk token OXLY sebagai bentuk penghargaan atas jangkauan jaringan dan pertumbuhan organik yang mereka ciptakan sendiri.

<figure><img src=".gitbook/assets/id-figure-18.svg" alt="figure"><figcaption><p></p></figcaption></figure>

### Mekanisme Pertumbuhan Komunitas (Community Growth Flywheel)

| Mekanisme Pertumbuhan | Dampak Strategis terhadap Ekosistem |
|---|---|
| **Social Campaign** | Menjadikan setiap peserta sebagai pembuat konten organik. Karena perolehan reward bergantung pada interaksi (engagement) nyata, peserta terdorong untuk membuat post berkualitas tinggi yang menarik untuk dibagikan. |
| **Weekly Top 100** | Papan peringkat (leaderboard) publik yang diperbarui setiap hari Senin untuk memusatkan perhatian dan visibilitas komunitas pada post dengan performa terbaik. |
| **Mekanisme Engage** | Memusatkan percakapan mengenai Oxly pada periode mingguan dan utas post tertentu—pola interaksi terkonsentrasi yang secara alami memicu algoritma trending topic. |
| **Sistem Referral Bertingkat** | Memberikan insentif berkelanjutan jangka panjang bagi peserta untuk mengajak serta mengedukasi pengguna baru ke dalam ekosistem. |
| **Insentif Volume Trading** | Mengonversi pengguna baru yang masuk melalui komunitas menjadi trader aktif yang berkontribusi langsung pada likuiditas pasar serta pendanaan buyback protokol. |

### Target dan Nilai per Peserta

Pertumbuhan peserta tidak pernah menambah supply: kuota sesi dikunci kontrak, sehingga makin banyak peserta berarti kuota yang sama dibagi ke lebih banyak orang.

| Sesi | Perkiraan peserta | Kuota maks. | Rata-rata per peserta | Nilai pada harga acuan $0,025 |
|---|---:|---:|---:|---:|
| 1 | 40.000 | 8 jt | 200 OXLY | ±$5 |
| 2 | ±50.000 | 12 jt | ±240 OXLY | ±$6 |
| 3 | ±100.000 | 17 jt | ±170 OXLY | ±$4 |

Pembagian tidak rata: peserta yang lebih aktif mendapat lebih banyak. Kuota sesi 2 dan 3 ditetapkan dari harga pasar saat sesi dimulai, sehingga angka di atas hanya ilustrasi.

### Ukuran Sesi 1 dan Kebutuhan Pembeli

Sesi 1 disesuaikan dengan kebutuhan OXLY di bulan pertama. Jika 50% penerima menjual, ±4 jt OXLY masuk ke pasar. Agar terserap, kebutuhan pembeli aktif sejak hari TGE:

| Sumber kebutuhan | Asumsi | OXLY |
|---|---|---:|
| Gas Staking tier 1–2 | 500 trader × 1.500–7.500 | ±1,5–3 jt |
| Biaya launchpad | 5–10 proyek × 50.000 | ±250–500 rb |
| Biaya listing | 5–10 proyek × 50.000 | ±250–500 rb |
| **Total** |   | **±2–4 jt** |

Setengah lainnya dipegang atau di-stake (Klaim & Stake), sehingga supply beredar awal cukup sehat.

## 13.7 Arsitektur Distribusi untuk Mitigasi Tekanan Jual

| Fitur Desain Distribusi | Mekanisme Mitigasi Penjualan Terkonsentrasi |
|---|---|
| **Berbasis Kontribusi (Earned, Not Given)** | Setiap unit OXLY diperoleh melalui partisipasi dan kontribusi nyata, sehingga peserta lebih menghargai kepemilikan asetnya dan cenderung tidak melepas token secara impulsif di sembarang harga. |
| **Pelepasan Bertahap (Phased Release)** | Reward terakumulasi dalam porsi bertahap (siklus hari ke-10/20/30, Engage mingguan, serta perhitungan volume per sesi) sehingga mencegah masuknya supply besar secara mendadak. |
| **Klaim Penuh, Tersebar** | Airdrop cair 100% saat diklaim tanpa vesting linear. Reward muncul per hitungan (hari ke-10/20/30), sehingga klaim tersebar alami selama sesi dan 90 hari setelahnya, tidak menumpuk di satu hari. |
| **Klaim & Stake** | Peserta dapat langsung men-stake airdrop dengan APY hingga 24%, dan holder mendapat multiplier 2× di sesi berikutnya. |
| **Distribusi Terdesentralisasi** | Alokasi token tersebar merata kepada basis holder ritel yang luas, alih-alih terkonsentrasi pada segelintir alamat dompet besar (whale). |
| **Insentif Retensi & Utilitas (Holding Incentives)** | Pemegang token memiliki alasan kuat untuk mempertahankan asetnya guna mengakses imbal hasil staking hingga 24% APY, diskon biaya trading, serta kuota gas OXG. |
| **Program Singkat** | Hanya 3 sesi. Sesi 1 kecil (8 jt), sesi 2 dan 3 diberikan kepada pengguna produk sungguhan, dengan kuota yang turun otomatis jika harga OXLY naik. |
| **Dukungan Buyback Berkelanjutan** | Sebesar 80% dari pendapatan biaya trading spot secara konsisten dialokasikan untuk melakukan pembelian kembali (buyback) OXLY di pasar terbuka. |
