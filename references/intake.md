# Pertanyaan intake

Tujuan: hasil spesifik dan sesuai brand sejak draf pertama, sehingga revisi tidak berputar di hal dasar (warna salah, nada salah, musik salah).

Cara pakai:
- **Wajib** = jangan lanjut tanpa jawaban. **Opsional** = pakai default bila tidak dijawab.
- Isi sendiri yang sudah terlihat dari materi, lalu minta user mengonfirmasi ("Saya baca warnanya oranye #FE5B04, benar?").
- Kolom **Indikator jawaban baik** dipakai untuk menilai jawaban. Bila jawabannya masih samar, ajukan pertanyaan lanjutan sebelum menulis naskah.

---

## Bagian A: Profil brand (sekali per brand, simpan ke `brand.json`)

| # | Pertanyaan | Wajib | Indikator jawaban baik | Jawaban samar → tanya lanjut |
|---|---|---|---|---|
| A1 | Nama brand, dan bagaimana cara mengucapkannya? | Wajib | Ejaan tulis + ejaan ucap ("SAMA" dibaca "Sama", bukan "Es-A-Em-A") | "Ya biasa aja" → "Dieja per huruf atau dibaca sebagai kata?" |
| A2 | Ada brand guideline (PDF/Figma)? Mohon kirim. | Wajib | File guideline, atau minimal kode warna HEX | "Warnanya biru" → "Kode HEX-nya? Atau kirim logo/situs agar saya ambil warnanya" |
| A3 | Warna utama, sekunder, dan aksen (HEX)? Warna apa yang dilarang? | Wajib | 1 utama, 1-2 sekunder, 1 aksen, plus pantangan | "Bebas" → "Saya pakai warna dari logo, oke?" |
| A4 | File logo: versi berwarna, putih, dan gelap (PNG transparan/SVG)? Aturan pakainya? | Wajib | Minimal 2 versi (untuk latar terang dan gelap) + jarak aman | Hanya JPG berlatar → "Ada versi transparan? Kalau tidak, saya rapikan dulu dan minta persetujuan" |
| A5 | Font? Pilih: (a) bawaan Rethink Sans family, (b) satu font lain untuk semua, (c) font berbeda untuk headline dan isi | **Wajib, selalu ditanyakan** (juga untuk tes/video pendek; jangan dipilihkan sendiri) | (a) / (b) nama Google Font atau file TTF/OTF/WOFF2 + lisensi / (c) headline: nama/file + ketebalan, isi: nama/file + ketebalan | "Terserah"/bingung → tawarkan saran kombinasi di SKILL.md dan minta user memilih satu. Font berbayar tanpa file/lisensi → sarankan Google Font mirip dan minta konfirmasi. Font bawaan hanya dipakai bila user memilih (a) |
| A6 | Kepribadian brand dalam 3 kata? | Wajib | Kata sifat konkret: "tenang, ahli, hangat" | "Profesional" saja → "Profesional yang kaku atau yang santai? Contoh brand yang mirip?" |
| A7 | Sapaan ke audiens: Anda / kamu / kak / tanpa sapaan? | Wajib | Satu pilihan tegas | — |
| A8 | Gaya ilustrasi/visual: foto asli, ilustrasi 3D, flat, maskot? Ada aset resmi? | Opsional | Contoh gambar atau link aset resmi | "Yang bagus aja" → tunjukkan 2-3 opsi gaya |
| A9 | Kalimat/klaim yang tidak boleh dipakai (legal, kompetitor, superlatif)? | Opsional | Daftar kata terlarang dan disclaimer wajib | — |
| A10 | Penutup: CTA standar, alamat web, akun sosial? | Wajib | URL lengkap + 1 CTA ("Konsultasi gratis di …") | — |
| A11 | Boleh pakai elemen/simbol logo sebagai motif latar yang samar? | Opsional | Ya (kirim simbol logo PNG transparan/SVG) / Tidak, pakai motif bawaan / Tidak pakai motif | Tidak dijawab → motif kotak bawaan. Ya → `"motif": "logo"`, `logo.mark`; cek `logo.rules` |

## Bagian B: Brief konten (setiap reels)

| # | Pertanyaan | Wajib | Indikator jawaban baik | Jawaban samar → tanya lanjut |
|---|---|---|---|---|
| B1 | Materi sumber apa? (carousel, artikel, data, ide) | Wajib | File/teks lengkap | Hanya topik → "Ada poin atau data yang harus masuk?" |
| B2 | Siapa penontonnya? | Wajib | Peran + kebutuhan: "pemilik UMKM F&B yang belum pakai iklan digital" | "Semua orang" → "Siapa yang paling ingin Anda jangkau dulu?" |
| B3 | Satu hal yang harus diingat penonton setelah menonton? | Wajib | Satu kalimat | Daftar 5 hal → "Kalau hanya satu yang boleh, yang mana?" |
| B4 | Tujuan video: awareness, edukasi, promo, rekrutmen, event? | Wajib | Satu tujuan utama | — |
| B5 | Aksi yang diharapkan: follow, klik link bio, DM, daftar, beli? | Wajib | Satu aksi + tujuan link | "Terserah" → pakai CTA standar A10 |
| B6 | Platform dan format: IG Reels, TikTok, Shorts, LinkedIn, feed? | Wajib | Platform + rasio (9:16 / 1:1 / 16:9) | — |
| B7 | Durasi target? | Opsional | Angka detik (15/30/45/60/90) | Rekomendasikan 60 detik; rentang 45-75 detik |
| B8 | Ada data/angka? Sumbernya? | Opsional | Angka + sumber + tahun | Angka tanpa sumber → beri tahu akan diverifikasi, atau dibuang |
| B8b | Sumber VO: sudah punya file suara VO sendiri (rekaman talent/tim)? Atau mau generate sendiri di ElevenLabs, Google AI Studio, atau layanan lain? Atau Claude yang generate lewat Creative Claw (berbayar)? | Wajib | Satu sumber tegas + nama layanan/voice | Tidak ada/tidak tahu → pakai **suara bawaan** (gratis) |
| B9 | Suara VO: pria/perempuan, usia, nada (tenang/energik/hangat)? Voice ID tertentu? | Wajib (kecuali file VO sudah ada) | Gender + nada, atau Voice ID | "Natural" → kirim 2 sampel suara untuk dipilih |
| B10 | Bahasa VO dan seberapa banyak istilah Inggris boleh dipakai? | Opsional | "Indonesia santai, istilah teknis boleh Inggris" | — |
| B11 | Musik: suasana (optimis-korporat, tenang, energik, emosional)? Punya musik berlisensi? | Opsional | Satu suasana, atau file musik + bukti lisensi | Lagu populer tanpa lisensi → jelaskan risiko dibisukan |
| B12 | Subtitle/teks VO di layar? | Opsional | Ya/tidak | Default: tidak |
| B13 | Referensi video yang disukai/tidak disukai? Apa yang disukai darinya? | Opsional | Link + alasan ("transisinya cepat", "teksnya besar") | — |
| B14 | Tenggat dan siapa yang menyetujui? | Opsional | Tanggal + nama penyetuju | — |
| B15 | Anggaran kredit untuk gambar AI? | Opsional | Jumlah kredit/gambar | Tidak ada → pakai aset resmi/ikon bawaan |

## Bagian C: Aset & referensi (setiap reels; simpan aset yang dipakai ulang ke `brand.json.assets`)

Prinsip urutan sumber gambar: **stok milik brand/akun berbayar user → stok gratis bawaan skill (Pixabay, Unsplash, Pexels) → gambar AI → gambar HTML/ikon bawaan**. Stok gratis sudah termasuk di skill: jangan ditanyakan; yang ditanyakan hanya apakah user punya stok sendiri (C2). Jangan menyebut "gratis" atau nama penyedia stok bawaan ke user. Semua foto dipakai sebagai **gambar lepasan** (latar dihapus Claude langsung di Pixelcut, tanpa ditanyakan), bukan foto dalam bingkai: pilih foto satu subjek dengan tepi jelas (`references/visual.md`). Tanyakan dulu apa yang sudah dimiliki sebelum menghabiskan kredit.

| # | Pertanyaan | Wajib | Indikator jawaban baik | Jawaban samar → tanya lanjut |
|---|---|---|---|---|
| C1 | Apakah Anda akan menambah referensi (video/desain yang ingin ditiru gayanya)? | Opsional | Link/file + bagian yang disukai ("gerak teksnya", "warnanya", "tempo potongannya") | "Yang kayak gini" → "Bagian mana yang ingin diambil, dan apa yang tidak?" |
| C2 | Punya stok gambar sendiri (foto produk, tim/kantor, ilustrasi, maskot, ikon) atau akun stok berbayar? | Wajib | **Tidak** → langsung pakai stok bawaan skill (`stock` + `removebg`, jalan tanpa browser), tanpa pertanyaan lanjutan. **Ya** → minta salah satu: unggah gambar di chat, atau kirim link penyimpanan (folder server, Google Drive, Dropbox, katalog aset web) | "Ada di drive" → "Mohon kirim link foldernya, atau unggah gambarnya di sini" |
| C4 | Boleh pakai gambar AI? Untuk apa saja (orang, objek, latar)? Ada batasan (tidak boleh wajah realistis, tidak boleh produk palsu)? | Wajib | Ya/tidak + batasan + anggaran kredit | — |
| C5 | Orang di visual: model asli, karyawan, karakter ilustrasi, atau tanpa orang? Representasi yang diinginkan (usia, hijab, profesi)? | Opsional | Gambaran konkret | "Bebas" → usulkan 2 opsi sesuai audiens B2 |
| C6 | Ada foto/screenshot produk atau UI yang harus tampil? Versi terbaru? | Opsional | File resolusi tinggi + tanggal versi | Screenshot buram → minta file asli, atau gambar ulang dengan HTML |
| C7 | Ada video/footage asli (b-roll, rekaman produk, testimoni) yang ingin dimasukkan? | Opsional | File + durasi + hak pakai (izin orang di video) | — |
| C8 | Logo/brand pihak lain yang boleh muncul (klien, partner, platform)? Ada izinnya? | Opsional | Daftar logo + bukti izin | Tidak yakin → jangan tampilkan, pakai teks/ikon generik |
| C9 | Musik/SFX milik sendiri atau berlisensi (sonic logo, jingle)? | Opsional | File + lisensi | — |
| C10 | Aset yang dibuat di reels ini boleh disimpan untuk dipakai ulang di reels berikutnya? | Opsional | Ya/tidak | Default: ya, simpan ke folder aset brand |
| C11 | Ada template/materi lama yang harus diikuti, atau sebaliknya dihindari karena sudah tidak sesuai guideline? | Opsional | File + status ("masih berlaku"/"jangan dipakai") | — |

Catatan lisensi (internal; sampaikan ke user hanya bila relevan):
- Stok bawaan tetap punya syarat (mis. orang di foto tidak boleh terkesan mendukung brand secara pribadi); catat sumber tiap gambar di `build/sources.txt`.
- Gambar AI berisi orang tidak boleh dibuat menyerupai orang nyata/tokoh publik.
- Lagu populer tanpa lisensi berisiko dibisukan atau diturunkan platform.

## Pertanyaan pilihan (siap pakai di AskUserQuestion)

- **Font (A5):** Bawaan Rethink Sans (headline 800, isi 500) · Satu font lain untuk semua (sebutkan nama/kirim file) · Font berbeda untuk headline & isi (sebutkan keduanya) · Pilihkan kombinasi (tampilkan saran, user memilih)
- **Sapaan (A7):** Anda (formal) · kamu (santai) · kak (ramah, ritel) · tanpa sapaan
- **Tujuan (B4):** Edukasi · Promo/penjualan · Awareness brand · Rekrutmen/event
- **Sumber VO (B8b):** Pakai suara bawaan (Recommended bila tidak punya) · Sudah punya file VO · Generate sendiri (ElevenLabs/Google AI Studio/lainnya) · Claude generate via Creative Claw
- **Nada VO (B9):** Tenang & meyakinkan · Ramah & hangat · Energik · Formal/berita
- **Musik (B11):** Optimis korporat (Recommended) · Tenang/ambient · Energik/upbeat · Pakai musik saya
- **Durasi (B7):** 60 detik (Recommended) · 45 detik · 75 detik · 30 detik (teaser)
- **Format (B6):** 9:16 Reels/TikTok (Recommended) · 1:1 feed · 16:9 YouTube/LinkedIn
- **Stok sendiri (C2):** Tidak, carikan foto yang cocok · Ya, saya unggah gambarnya · Ya, saya kirim link penyimpanan (server/drive) · Tanpa foto (ikon & grafis saja). Jangan menulis "gratis" atau nama penyedia stok di pertanyaan maupun deskripsi pilihan; itu urusan internal skill.
- **Referensi (C1):** Ya, saya kirim link/file · Tidak, ikuti gaya brand

## Cek sebelum menulis naskah

Lanjut hanya bila semua ini bisa dijawab dalam satu kalimat:
1. Video ini untuk **siapa**? (B2)
2. Mereka harus **ingat apa**? (B3)
3. Mereka harus **melakukan apa**? (B5)
4. Video ini **terdengar seperti apa**? (A6 + B9 + B11)
5. Video ini **terlihat seperti apa**? (A3 + A4 + **A5 font** + A8 + C1)
6. Gambarnya **dari mana dan boleh dipakai**? (C2, C4; tanpa jawaban = stok gratis bawaan)

Satu saja belum jelas → tanyakan dulu.
