# Cara pakai Reels Digimotion v2

Skill Claude Code untuk membuat video reels (9:16, juga 1:1 dan 16:9) untuk brand apa pun. Anda cukup mengobrol dengan Claude; Claude yang menanyakan kebutuhan, menulis naskah, menyusun animasi, dan merender video.

- **Nama skill:** `skill-reels-digimotion` (dipanggil dengan `/skill-reels-digimotion`)
- **Repo:** https://github.com/digimonsta-ivo/skill-reels-digimotion-v2
- **Versi:** v2

---

## 1. Pasang (sekali per laptop)

### Yang dibutuhkan
| Aplikasi | Untuk apa | Cara pasang (Mac) |
|---|---|---|
| Claude Code | menjalankan skill | aplikasi desktop Claude (tab Code) atau `claude` di Terminal |
| Git | mengunduh dan meng-update skill | sudah ada di Mac; bila belum: `xcode-select --install` |
| Python 3 | menjalankan skrip | sudah ada di Mac |
| Node.js | server preview | `brew install node` |
| ffmpeg | membuat audio dan video | `brew install ffmpeg` |
| Google Chrome | merender animasi | unduh di google.com/chrome (tanpa Chrome, skrip memasang Chromium sendiri) |
| GitHub CLI (opsional) | berbagi adegan baru ke pustaka bersama | `brew install gh` lalu `gh auth login` |

Belum punya Homebrew? Lihat https://brew.sh.

### Pasang skill
**Cara termudah (satu perintah, memasang semua kebutuhan di atas sekaligus):**
```bash
curl -fsSL https://raw.githubusercontent.com/digimonsta-ivo/skill-reels-digimotion-v2/main/install.sh | bash
```
Panduan langkah demi langkah untuk pemula: [PANDUAN_PENGGUNA_BARU.md](PANDUAN_PENGGUNA_BARU.md).

**Cara manual**, jalankan di Terminal:
```bash
git clone https://github.com/digimonsta-ivo/skill-reels-digimotion-v2 ~/.claude/skills/skill-reels-digimotion
```
```bash
python3 ~/.claude/skills/skill-reels-digimotion/scripts/reel.py setup
```
`setup` memasang pustaka Python (suara bawaan, perekam animasi) di folder sendiri, jadi tidak mengganggu Python bawaan. Kalau ada yang kurang, pesan errornya menyebut cara memasangnya.

Tutup lalu buka lagi Claude Code supaya skill terbaca.

---

## 2. Mulai membuat reels

Buka Claude Code di folder kerja Anda, lalu ketik salah satu:
- `/skill-reels-digimotion buatkan reels untuk [brand], tentang [topik]`
- atau cukup: "buatkan reels IG untuk kedai kopi saya tentang menu baru"

Claude otomatis:
1. mengambil adegan terbaru dari GitHub (`update`);
2. **mengajukan pertanyaan** (lihat bagian 3);
3. menulis naskah VO dan meminta persetujuan;
4. menyusun adegan, gambar, suara, dan musik;
5. membuka **preview** di browser;
6. merender MP4 **setelah Anda setuju**.

---

## 3. Pertanyaan yang akan diajukan

Claude bertanya sebelum membuat apa pun, supaya hasil pertama sudah sesuai brand. Pertanyaan pilihan muncul sebagai kotak pilihan; sisanya dijawab di chat. Daftar lengkap ada di `references/intake.md`.

### A. Profil brand (sekali per brand, lalu disimpan)
| # | Pertanyaan | |
|---|---|---|
| A1 | Nama brand dan cara mengucapkannya | wajib |
| A2 | Brand guideline (PDF/Figma) | wajib |
| A3 | Warna utama, sekunder, aksen (kode HEX) dan warna yang dilarang | wajib |
| A4 | File logo: berwarna, putih, gelap (PNG transparan/SVG) + aturan pakai | wajib |
| A5 | Font: bawaan Rethink Sans, satu font lain, atau beda font headline dan isi | wajib |
| A6 | Kepribadian brand dalam 3 kata | wajib |
| A7 | Sapaan: Anda / kamu / kak / tanpa sapaan | wajib |
| A8 | Gaya visual (foto, 3D, flat, maskot) | opsional |
| A9 | Kalimat atau klaim yang dilarang | opsional |
| A10 | Penutup: ajakan (CTA), alamat web, akun sosial | wajib |
| A11 | Simbol logo boleh jadi motif latar yang bergerak samar? | opsional |

### B. Brief konten (setiap reels)
| # | Pertanyaan | |
|---|---|---|
| B1 | Materi sumber (carousel, artikel, data, ide) | wajib |
| B2 | Siapa penontonnya | wajib |
| B3 | Satu hal yang harus diingat penonton | wajib |
| B4 | Tujuan: awareness, edukasi, promo, rekrutmen/event | wajib |
| B5 | Aksi yang diharapkan (follow, klik link, DM, beli) | wajib |
| B6 | Platform dan rasio (9:16 / 1:1 / 16:9) | wajib |
| B7 | Durasi (rekomendasi 60 detik) | opsional |
| B8 | Data/angka dan sumbernya | opsional |
| B8b | Sumber suara (lihat bagian 5) | wajib |
| B9 | Karakter suara: pria/perempuan, nada | wajib bila tidak punya file VO |
| B10–B15 | Bahasa, musik, subtitle, referensi video, tenggat, kredit gambar AI | opsional |

### C. Aset (setiap reels)
| # | Pertanyaan | |
|---|---|---|
| C2 | Punya stok gambar sendiri? (tidak → Claude mencarikan) | wajib |
| C4 | Boleh pakai gambar AI? Batasannya? | wajib |
| C1, C5–C11 | Referensi gaya, orang di visual, screenshot produk, footage, logo partner, musik sendiri, simpan aset, template lama | opsional |

**Agar cepat:** siapkan sebelum mulai: guideline/kode warna, logo (PNG transparan atau SVG), nama font, alamat web dan CTA, materi sumber, serta data promo/angka beserta sumbernya. Untuk brand yang sudah pernah dibuatkan reels, Bagian A tidak ditanyakan lagi.

---

## 4. Pilihan tampilan

| Hal | Pilihan |
|---|---|
| Font | **Bawaan:** Rethink Sans (headline ExtraBold 800, isi Medium 500). **Lainnya:** satu font untuk semua, atau font berbeda untuk headline dan isi (nama Google Font diunduh otomatis, atau file font sendiri beserta lisensinya). Saran: Plus Jakarta Sans + Inter (korporat), Playfair Display + Inter (elegan), Bricolage Grotesque + DM Sans (kreatif), Bebas Neue + Rethink Sans (event/olahraga) |
| Latar | Tidak flat: gradasi warna brand yang bergerak, tekstur halus |
| Motif latar | Kotak membulat berputar (bawaan), atau **simbol logo brand** yang bergerak samar: kawanan melayang, riak, potongan besar, pola, trio, dengan kilau |
| Gambar | Orang/objek tanpa latar (dipotong rapi), dari stok Anda, stok bawaan, atau gambar AI. Pencarian foto dan hapus latar berjalan di laptop Anda sendiri, tanpa browser atau akun. **Opsional:** kunci API gratis Pexels/Pixabay/Unsplash untuk pilihan foto lebih banyak, simpan di `~/.config/reels-digimotion/keys.json` (`{"pexels": "KUNCI"}`) |
| Musik | Musik bawaan bebas royalti ("optimis tapi korporat"), atau musik berlisensi milik Anda |
| Subtitle | Tidak ada; teks di layar berupa judul dan poin singkat |

---

## 5. Suara (VO)

| Pilihan | Cara |
|---|---|
| Suara bawaan | Gratis, langsung jadi. Pria (Ardi) atau perempuan (Gadis) |
| File VO sendiri | Kirim mp3 rekaman talent/tim |
| Generate sendiri | Claude menyiapkan naskah dan pengaturan untuk ElevenLabs / Google AI Studio; Anda kirim mp3-nya |
| Creative Claw | Claude yang membuat (memakai kredit, setelah naskah disetujui) |

Animasi otomatis menempel ke kata yang diucapkan, jadi suara diganti pun tidak perlu menyusun ulang adegan.

---

## 6. Preview, revisi, render

- **Preview** terbuka di browser: tombol putar, penggeser waktu, lompat per adegan, dan garis area aman.
- **Revisi** cukup lewat chat, misalnya: "adegan 3 judulnya ganti", "tempo terlalu cepat", "musiknya lebih tenang", "ganti font headline jadi Poppins", "warna aksen kurang kontras".
- **Render** hanya setelah Anda bilang setuju. Hasil: MP4 1080x1920, 30 fps, siap unggah (kira-kira 2 menit per video).
- Untuk video pendek (10–15 detik) cukup sebutkan durasinya.

---

## 7. Update dan berbagi adegan

- **Update:** Claude menjalankan `update` di awal setiap sesi. Manual: `python3 ~/.claude/skills/skill-reels-digimotion/scripts/reel.py update`.
- **Adegan baru:** bila Claude membuat adegan khusus untuk reels Anda, setelah video disetujui Claude bertanya apakah adegan itu boleh dibagikan ke pustaka bersama. Yang dikirim hanya kode adegan dan contoh umum, **tanpa** gambar atau teks klien. Pemilik repo meninjau, lalu semua pengguna mendapatkannya lewat `update`.

---

## 8. Tips hemat token

- Kirim data lengkap di awal (promo, harga, CTA, foto) supaya tidak bolak-balik.
- Kumpulkan revisi dalam satu pesan.
- Mulai sesi baru untuk tiap video; profil brand tetap tersimpan di `brand.json`.

---

## 9. Kalau ada masalah

| Gejala | Solusi |
|---|---|
| `ffmpeg/node belum terpasang` saat setup | `brew install ffmpeg node`, lalu ulangi `setup` |
| Preview kosong / "REEL is not defined" | minta Claude menjalankan `build` lalu muat ulang preview |
| Teks merah "Ada yang perlu diperbaiki di reel.json" | pesan di layar menyebut isian yang salah; minta Claude memperbaikinya |
| Font tidak berubah | nama Google Font salah eja; Claude kembali ke Rethink Sans dan memberi peringatan |
| `update` gagal: "bukan hasil git clone" | pasang ulang dengan perintah `git clone` di bagian 1 |
| Berbagi adegan gagal | jalankan `gh auth login` sekali |
| Video tanpa foto / masih gambar "CONTOH" | minta Claude: "carikan foto dengan stock lalu removebg"; atau kirim foto sendiri. Pilihan foto sedikit → tambahkan kunci API Pexels (lihat bagian 4) |
