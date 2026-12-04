---
name: skill-reels-digimotion
description: Reels Digimotion - buat video reels / video pendek vertikal (9:16, juga 1:1 atau 16:9) untuk brand apa pun dari carousel, artikel, brief, data, atau ide. Menanyakan profil brand dan brief dulu (warna, logo, font, audiens, tujuan, VO, musik), lalu menyiapkan VO (file sendiri, ElevenLabs/Google AI Studio, Creative Claw, atau suara bawaan), gambar lepasan dari stok (latar dihapus di Pixelcut), 24+ adegan animasi dari pustaka bersama yang otomatis mengikuti brand.json dan bertambah lewat GitHub, backsound bebas royalti, preview untuk revisi, dan render MP4. Gunakan setiap kali user minta reels, video IG/TikTok/Shorts, motion graphic, video promosi pendek, atau "ubah carousel jadi video" untuk brand yang tidak punya skill khusus, juga saat menyebut "digimotion" atau "reels digimotion". Bila brand punya skill khusus sendiri, pakai skill itu.
---

# Reels Digimotion

Hasil akhir: MP4 sesuai platform (default 1080x1920, rekomendasi 60 detik dalam rentang 45-75 detik). Isi video ada di `reel.json` + `vo.txt`; tampilan brand ada di `brand.json`. Animasi, musik, dan efek suara mengikuti kata yang diucapkan, jadi revisi cukup ganti teks lalu `build`.

> Status: v2 (latar dinamis, motif logo bergerak, font headline/isi terpisah). Engine generik sendiri (`engine/`, `scripts/`), pustaka **24 adegan** (`scenes/CATALOG.md`) yang bertambah lewat GitHub.

```
SK=~/.claude/skills/skill-reels-digimotion/scripts/reel.py
python3 $SK setup                      # sekali per komputer
python3 $SK update                     # WAJIB di awal tiap sesi: ambil adegan terbaru dari GitHub
python3 $SK new <folder> --brand <brand.json>
python3 $SK draft | words VO.mp3       # VO bawaan / VO user
python3 $SK stock "kata kunci"         # cari & unduh foto stok -> stock/<kata>/sheet.jpg
python3 $SK removebg IN OUT --kind person|icon   # hapus latar + rapikan + catat sumber
python3 $SK build                      # bundel brand + adegan, retime VO, musik, SFX
python3 $SK sheet | stills 3,12 | launch | render | qa
python3 $SK gallery <folder> --brand <brand.json> [--only a,b]   # lihat adegan dengan warna brand
python3 $SK check <proyek>/scenes/<nama> | promote <nama> [--share --yes] | catalog
```

## Prinsip

1. **Tanya dulu, buat kemudian.** Jangan menulis naskah sebelum profil brand dan brief konten lengkap. Pakai `references/intake.md`; tanyakan hanya yang belum terjawab dari materi atau dari `brand.json` yang sudah ada.
2. **Profil brand disimpan sekali, dipakai berkali-kali.** Jawaban identitas brand disimpan ke `brand.json` di folder brand. Reels berikutnya untuk brand yang sama cukup brief konten.
3. **Guideline brand menang atas referensi.** Bila materi sumber tidak sesuai guideline (warna, logo), pakai isinya, bukan tampilannya, dan beri tahu user.
4. **Preview dulu, render setelah disetujui.**
5. **Fakta harus bisa dicek.** Setiap angka dicocokkan ke sumber asli dan sumbernya tampil di layar.

## Default (berlaku bila user tidak menentukan lain)

| Hal | Default |
|---|---|
| Subtitle | Tidak ada; teks layar berupa judul/poin ringkas |
| VO | Sesuai intake B8b: file VO sendiri, generate sendiri (ElevenLabs/Google AI Studio/lainnya), atau Creative Claw. **Tidak ada → suara bawaan** (edge-tts Ardi/Gadis, gratis). Detail: `references/vo.md` |
| Tempo | `"tempo": "auto"` (tidak tergesa, tidak lambat) |
| Font | **Ditanyakan ke user (intake A5), tidak dipilih otomatis.** Pilihan bawaan: **Rethink Sans family** (Google Fonts, OFL, bebas komersial; variable 400–800, file `engine/assets/RethinkSans.ttf`): **headline ExtraBold 800** (tracking -0,02em), **isi Medium 500**, label/tombol SemiBold 600. Pilihan lain lewat `brand.json` `"font"`: satu font untuk semua, atau **font berbeda untuk headline dan isi** (file brand sendiri atau nama Google Font apa pun, diunduh otomatis saat build). Lihat bagian Font di bawah |
| Latar | **Kaya (gaya SAMA)**: mesh gradient 4-5 cahaya berwarna kontras yang bergerak pelan + motif kotak membulat berputar + tekstur grain halus. Dibuat otomatis dari palet. Atur di `brand.json`: `"background": "rich"` (default) / `"soft"` / `"flat"`, `"motif": false`, `"grain": false`; tema khusus boleh punya `blobs` sendiri |
| Motif latar | `"motif": "squares"` (kotak membulat berputar, default) atau **`"logo"`: elemen/simbol logo brand sendiri** (`logo.mark` atau `motif_image`, PNG transparan/SVG) sebagai siluet sangat tipis (opacity .08 gelap / .055 terang, rata-rata lebih tipis karena kilau), **bergerak dinamis** dan komposisinya bergantian per adegan: kawanan logo melayang dengan parallax, potongan raksasa di sudut, gema/riak yang membesar lalu memudar, pola kecil berulang, trio melayang; semuanya diberi kilau yang menyapu pelan dan muncul halus saat adegan mulai. Simbol putih di dalam kotak berwarna: `"motif_mask": "luminance"`. Tidak diputar kecuali `"motif_spin": true` (banyak guideline melarang logo diputar). Lihat `references/visual.md` |
| Musik | Musik sintetis bawaan, "optimis tapi korporat", bebas royalti |
| Durasi | **Rekomendasi 60 detik** (naskah sekitar 130-140 kata); rentang yang diterima 45-75 detik (110-150 kata) |
| Gambar | **Lepasan**: orang/objek berupa PNG transparan yang berdiri bebas di atas latar tema, tanpa bingkai, kartu foto, atau sudut membulat. Foto dicari dengan `stock "kata kunci"` dan latarnya dihapus dengan `removebg` (keduanya jalan tanpa browser, di laptop mana pun), tanpa bertanya. Adegan berfoto tidak boleh tersisa gambar contoh `sample/` (`references/visual.md`) |
| Sumber foto | **Selalu ditanyakan** (intake C2): "Punya gambar sendiri, atau pakai **stock image**?" Ke user cukup disebut "stock image", **jangan sebut nama penyedia**. Internal: Pexels, Pixabay, Unsplash (otomatis via `stock --source` bila ada kunci API gratis), Shopify Burst, Picjumbo (browser bawaan), Openverse CC0/PDM (tanpa kunci); semuanya tanpa kewajiban atribusi. Magnific/Vecteezy hanya dengan izin user (wajib kredit). Detail: `references/visual.md` |
| Penutup | Logo + CTA + alamat web/akun dari `brand.json` |
| Format | 1080x1920, 30 fps, H.264, bt709, -14 LUFS |

## Alur kerja

### 0. Intake (wajib)
Baca `references/intake.md`.
- Cek apakah folder brand sudah punya `brand.json`. Kalau ada, tampilkan ringkasannya dan tanya "masih berlaku?".
- Kalau belum ada, ajukan **Bagian A (profil brand)**. Minta file guideline/logo/font bila ada; jangan menebak warna dari screenshot kecuali user setuju.
- Ajukan **Bagian B (brief konten)** dan **Bagian C (aset & referensi)** untuk setiap reels. Gambar diambil berurutan: stok milik brand/akun berbayar user (C2) → **stock image** (C2 wajib ditanyakan; jangan sebut nama penyedia ke user) → gambar AI (C4) → ikon/HTML bawaan.
- Pakai AskUserQuestion untuk pertanyaan pilihan (maks. 4 per panggilan), dan pertanyaan terbuka di chat. Jangan mengajukan lebih dari ~8 pertanyaan sekaligus: kelompokkan, isi yang bisa disimpulkan dari materi, lalu minta konfirmasi.
- Tulis `brand.json` (contoh: `assets/brand.example.json`) dan ringkasan brief, minta konfirmasi.

### 1. Pahami materi
Ambil satu pesan utama, 1-2 data, dan satu ajakan. Verifikasi angka (sumber, tahun, basis responden).
- Brand tanpa materi: riset situs resmi dan profil publik (mis. LinkedIn, Glints). Situs lama sering masih berisi teks/angka template (lorem ipsum, "92% growth", "367+ projects"): jangan dipakai, sampaikan ke user.
- Logo hanya berupa ikon: buat lockup sementara (ikon + nama brand dengan Rethink Sans), tandai sebagai sementara di `brand.json.logo.rules`.
- Nama brand yang berbeda antar sumber (mis. "PT Contoh" vs "PT Contoh Jaya"): pakai versi di situs resmi dan sebutkan ke user.

### 2. Naskah VO -> persetujuan
- Naskah lisan sesuai durasi (sekitar 2,3 kata/detik; target 60 detik = 130-140 kata kecuali user memilih lain), kalimat pendek, sapaan sesuai jawaban intake (Anda/kamu/kak).
- Setelah `build`, laporkan total durasi; bila di luar 55-65 detik, sarankan memangkas/menambah kalimat.
- Angka ditulis huruf. Nama brand ditulis sesuai cara ucap di `brand.json` (`pronounce`).
- Alamat website dibaca "dot", bukan "titik" (mis. "toko contoh dot com"); "www" tidak diucapkan. Detail: `references/vo.md`.
- Tandai singkatan/istilah asing yang rawan salah ucap.
- Simpan `VO_SCRIPT.txt`, tampilkan di chat bersama pengaturan untuk sumber VO pilihan user (`references/vo.md`). Suara bawaan langsung dibuat dengan `draft`; Creative Claw hanya setelah naskah dan biaya disetujui.
- Minta persetujuan naskah dan daftar key visual + biayanya.

### 3. Proyek dan adegan (hibrida)
`new <folder> --brand brand.json`, simpan naskah ke `vo.txt`, lalu tulis `reel.json`.
- **Pilih adegan dari pustaka dulu.** Baca `scenes/CATALOG.md` (bukan file JS-nya), lalu `scenes/<tipe>/meta.json` hanya untuk tipe yang dipakai (isian + contoh). Ini yang membuat skill irit token.
- **Variasi:** 6-8 adegan per reels, tidak ada tipe yang sama berturut-turut, tema berganti (dark/light/bright, penutup cover), pakai varian yang tersedia (mis. `services.imageFrom`, `phook.chipStyle`). Hindari urutan adegan yang sama persis dengan reels sebelumnya untuk brand yang sama.
- Tema bawaan dibuat otomatis dari warna brand: `dark`, `light`, `bright`, `cover`, ditambah tema di `brand.json.themes`.
- **Adegan khusus (maks. 1-2 per reels)** hanya bila tidak ada adegan pustaka yang cocok: buat `scenes/<nama>/scene.js` + `scene.css` + `meta.json` di folder proyek, ikuti aturan di `CONTRIBUTING.md` (warna hanya lewat variabel, tanpa gambar klien, contoh `sample` dengan cue `"@detik"`). Jalankan `check` sampai LOLOS.
- Proyek tidak boleh mengedit file engine; `build` selalu menyalin ulang engine dan membundel brand + pustaka.

### 4. Key visual (wajib bila ada adegan berfoto)
Ikuti `references/visual.md`. Ringkasnya, per foto:
1. Stok user (C2 = Ya) → simpan ke `stock/`. Pakai stock image → `stock "kata kunci bahasa Inggris"` (memakai kunci API Pexels/Pixabay/Unsplash bila ada, selain itu Openverse CC0), atau browser bawaan; lihat `stock/<kata>/sheet.jpg` dan pilih nomornya.
2. `removebg stock/<kata>/NN.jpg assets/cut_<nama>.png --kind person|icon` (hapus latar + rapikan + catat sumber).
3. Pasang di `reel.json` (`image`, `imagePos` dari saran `cutout`), cek dengan `stills`.
Jangan lanjut ke preview dengan gambar contoh `sample/`; bila foto tidak didapat, ganti ke adegan tanpa foto dan beri tahu user. Ke user cukup sebut "stock image" (tanpa nama penyedia); sumber tetap tercatat internal di `build/sources.txt`.

### 5-8. VO, build, cek, preview, render
`words`/`draft` -> `build` -> `sheet`/`stills` (cek sendiri: teks menimpa wajah, keluar area aman, kontras, elemen terlambat) -> `launch` + `preview_start` -> tunggu persetujuan -> `render` -> `qa`.

### 9. Pustaka bertambah (setelah reels disetujui)
Untuk tiap adegan khusus yang dipakai di reels yang disetujui:
1. `promote <nama>` → masuk `scenes-local/` (langsung tersedia di semua proyek di komputer ini).
2. Tanyakan ke user satu kali: **"Bagikan adegan <nama> ke pustaka bersama di GitHub?"** Jelaskan yang dikirim: kode adegan + contoh umum, tanpa gambar/teks klien. Jangan kirim tanpa jawaban "ya" dari user.
3. Bila ya: `promote <nama> --share --yes` (butuh `gh auth login`; bila belum, beri tahu user caranya). Laporkan link Pull Request.
4. Pemilik repo meninjau dan merge; semua pengguna mendapatkannya lewat `update` di sesi berikutnya.

Tambahan untuk brand umum:
- Jangan memakai warna di luar palet kecuali netral (putih, hitam, abu). Adegan memakai variabel warna, jadi cukup atur `brand.json.colors`.
- Logo: `logo.light` di latar gelap, `logo.color`/`logo.dark` di latar terang; patuhi `logo.rules`. Tanpa logo → lockup teks sementara dibuat otomatis (Rethink Sans), sebutkan ke user.
- Font (intake A5) **wajib ditanyakan ke user, termasuk untuk tes dan video pendek. Jangan memilih font sendiri**; bila user minta dipilihkan, tampilkan saran kombinasi lalu biarkan user memilih. Tiga pilihan:
  1. **Bawaan**: Rethink Sans family (headline 800, isi 500). Tidak perlu diisi.
  2. **Satu font lain** untuk semua: `"font": "Poppins"` (nama Google Font) atau `"font": {"name": "Brand Sans", "file": "fonts/BrandSans.ttf"}`.
  3. **Kombinasi** headline + isi, masing-masing bebas (file sendiri atau Google Font):
     `"font": {"heading": {"name": "Playfair Display", "weight": 800, "tracking": -0.01}, "body": {"name": "Inter", "weight": 400}}`.
     Per peran: `name`, `file` (TTF/OTF/WOFF2, variable atau satu ketebalan), `files` (`{"500": "a.ttf", "800": "b.ttf"}`), `weight` (default headline 800 / isi 500), `tracking` (headline, em).
  - Peran **headline** dipakai untuk judul, angka besar, tombol, nama di kartu; **isi** untuk teks penjelas/label kecil. Di adegan cukup tulis `font-weight` biasa: 700–900 otomatis jadi font headline, 500 jadi berat isi (diterjemahkan saat build).
  - Google Font diunduh ke `assets/fonts/` saat build (lisensi OFL/Apache, aman komersial). Font berbayar hanya bila user punya file dan lisensinya; bila tidak, sarankan Google Font yang mirip dan beri tahu user. Nama tidak ditemukan → kembali ke Rethink Sans dengan peringatan.
  - Saran kombinasi bila user minta dipilihkan: Rethink Sans 800 + Rethink Sans 500 (bawaan, modern), Plus Jakarta Sans 800 + Inter 400 (korporat), Playfair Display 800 + Inter 400 (elegan/kuliner), Bricolage Grotesque 800 + DM Sans 400 (kreatif), Bebas Neue + Rethink Sans 500 (event/olahraga, judul huruf kapital).
  - Lockup logo sementara memakai font headline.
- Gambar: ikuti `references/visual.md`. Foto (aset brand, stok, atau AI) dihapus latarnya dulu, dirapikan dengan `cutout`, lalu ditaruh lepas di adegan. Foto persegi di dalam bingkai/kartu tidak dipakai, kecuali user memintanya untuk adegan tertentu (mis. screenshot UI asli).
- Pantangan di `brand.json.donts` dicek ulang saat self-check (langkah 6).

## Revisi cepat
| Permintaan | Yang diubah |
|---|---|
| Tempo | `tempo` (0.92-1.10), `gap_sentence`, `gap_scene` -> build |
| Musik/efek | `music.bpm/key`, `music_gain`, `energy` per adegan, `sfx_gain` -> build |
| Teks/urutan/adegan | `reel.json` -> build -> preview |
| Warna/logo/font | `brand.json` -> build -> preview |
| Tampilan adegan pustaka kurang cocok | pakai varian/tipe lain; bila perlu, salin ke `scenes/<nama-baru>/` di proyek dan ubah di sana (jangan edit pustaka) |
| Suara | file VO baru -> words -> build; durasi berubah, render ulang |
