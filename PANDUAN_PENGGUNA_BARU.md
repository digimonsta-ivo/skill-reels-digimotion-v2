# Panduan pengguna baru: Reels Digimotion

Untuk Anda yang baru pertama kali memakai skill ini, atau memakai laptop baru. Tidak perlu bisa coding: Anda cukup mengobrol dengan Claude, dan Claude yang membuatkan video reels lengkap dengan naskah, suara, animasi, dan musik.

Sekali pasang sekitar 10–15 menit. Setelah itu, setiap reels cukup dimulai dengan satu kalimat.

---

## Yang perlu Anda punya

- **Mac** (skill ini dibuat dan diuji di Mac).
- **Akun Claude berbayar** yang bisa memakai Claude Code (Pro, Max, Team, atau Enterprise).
- **Koneksi internet** dan sekitar **2 GB** ruang kosong.
- **Password Mac Anda** (hanya bila Mac meminta saat memasang aplikasi pendukung).

---

## Langkah 1. Pasang aplikasi Claude

1. Unduh aplikasi Claude untuk Mac di **https://claude.ai/download**, lalu buka.
2. Masuk dengan akun Claude Anda.
3. Buka tab **Code**.

Sudah punya aplikasi Claude? Langsung ke langkah 2.

---

## Langkah 2. Pasang skill (satu perintah)

1. Buka aplikasi **Terminal** (tekan `Cmd + Spasi`, ketik *Terminal*, Enter).
2. Salin perintah di bawah, tempel di Terminal, tekan **Enter**:

```bash
curl -fsSL https://raw.githubusercontent.com/digimonsta-ivo/skill-reels-digimotion-v2/main/install.sh | bash
```

3. Tunggu sampai muncul tulisan **Selesai!** Pemasang akan mengecek dan memasang sendiri yang dibutuhkan:

| Tahap | Yang terjadi | Bila diminta |
|---|---|---|
| 1/5 Git dan Python | dicek | Bila muncul jendela "Command Line Tools", klik **Install**, tunggu selesai, lalu **jalankan perintah tadi sekali lagi** |
| 2/5 Homebrew | pemasang aplikasi untuk Mac | Ketik `y` lalu Enter, kemudian **password Mac** Anda (huruf tidak tampil saat diketik, itu normal) |
| 3/5 Node.js dan ffmpeg | untuk preview dan membuat video | — |
| 4/5 Skill | skill diunduh dari GitHub | — |
| 5/5 Pustaka pendukung | suara bawaan dan perekam animasi | — |

Perintah ini aman dijalankan ulang kapan saja; yang sudah terpasang akan dilewati.

---

## Langkah 3. Cek skill sudah terbaca

1. **Tutup lalu buka lagi** aplikasi Claude.
2. Di tab **Code**, pilih folder kerja (mis. buat folder `Reels` di Documents).
3. Ketik `/skill` di kotak pesan. Bila **skill-reels-digimotion** muncul di daftar, pemasangan berhasil.

---

## Langkah 4. Buat reels pertama

Ketik di kotak pesan, misalnya:

```
/skill-reels-digimotion buatkan reels untuk Kopi Senja tentang menu baru es kopi gula aren
```

Lalu ikuti alurnya:

1. **Claude bertanya dulu.** Sebagian berupa kotak pilihan, sebagian dijawab di chat: profil brand (warna, logo, font, sapaan), isi video (penonton, tujuan, pesan utama, ajakan), suara, dan gambar. Profil brand hanya ditanya sekali; reels berikutnya untuk brand yang sama lebih cepat.
2. **Claude menulis naskah suara** dan meminta persetujuan Anda.
3. **Preview terbuka** di panel browser di dalam aplikasi Claude. Tekan **Putar** untuk menonton; ada penggeser waktu dan tombol lompat per adegan.
4. **Minta revisi lewat chat**, misalnya: "judul adegan 2 lebih singkat", "temponya terlalu cepat", "ganti font headline", "musiknya lebih tenang".
5. Bila sudah cocok, ketik **"render"**. Video MP4 (1080x1920, siap unggah ke Instagram/TikTok/Shorts) tersimpan di folder proyek reels Anda.

### Siapkan ini supaya cepat
- Kode warna brand (HEX) atau file brand guideline
- Logo: PNG transparan atau SVG (versi berwarna dan putih)
- Nama font brand, atau pilih font bawaan (Rethink Sans)
- Alamat web / akun sosial dan kalimat ajakan (mis. "Pesan sekarang di …")
- Materi: carousel, artikel, atau poin-poin isi video
- Data/angka beserta sumbernya
- Foto produk/tim sendiri (bila ada). Tidak punya? Claude mencarikan.

---

## Pilihan yang bisa Anda tentukan

| Hal | Pilihan |
|---|---|
| Font | Bawaan **Rethink Sans**, satu font lain, atau font berbeda untuk judul dan isi |
| Suara | Suara bawaan gratis (pria/perempuan), file rekaman sendiri, atau buat sendiri di ElevenLabs/Google AI Studio |
| Durasi | Rekomendasi 60 detik; bisa 10–90 detik |
| Format | 9:16 (Reels/TikTok), 1:1 (feed), 16:9 (YouTube/LinkedIn) |
| Latar | Gradasi warna brand yang bergerak; motif bisa memakai simbol logo Anda |

---

## Update skill

Claude otomatis mengambil versi dan adegan terbaru setiap kali skill dipakai. Bila ingin update manual, jalankan lagi perintah pemasang di langkah 2.

---

## Kalau ada masalah

| Masalah | Solusi |
|---|---|
| Muncul jendela "Command Line Tools" lalu pemasang berhenti | Klik Install, tunggu selesai, jalankan perintah pemasang sekali lagi |
| `command not found: brew` setelah Homebrew terpasang | Tutup Terminal, buka lagi, jalankan perintah pemasang lagi |
| Skill tidak muncul saat mengetik `/skill` | Tutup aplikasi Claude sepenuhnya (`Cmd + Q`), buka lagi |
| "Folder ... sudah ada tapi bukan hasil pemasang ini" | Ganti nama folder `~/.claude/skills/skill-reels-digimotion` (mis. tambah `_lama`), jalankan pemasang lagi |
| Preview kosong atau tulisan merah | Tulis di chat: "preview-nya kosong / ada tulisan merah", Claude akan memperbaikinya |
| Masalah lain | Salin pesan error ke chat Claude dan minta dibantu |

Panduan lengkap (semua pilihan dan perintah): [CARA_PAKAI.md](CARA_PAKAI.md).
