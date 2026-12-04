# Key visual: gambar lepasan

Semua orang, produk, dan objek tampil **lepas** di atas latar tema: PNG transparan, tanpa bingkai, kartu foto, sudut membulat, atau bayangan kotak. Kartu UI (harga, langkah, notifikasi) tetap boleh, karena itu grafis, bukan foto.

## 1. Pilih foto yang mudah dilepas
Sumber berurutan: stok milik brand/akun berbayar user (bila ada, intake C2) → stok gratis bawaan → gambar AI → ikon/HTML bawaan.

### Stok milik user (C2 = Ya)
- **Unggahan di chat:** simpan ke `stock/` dengan nama jelas.
- **Link penyimpanan** (folder server, Google Drive, Dropbox, katalog aset web): buka di browser bawaan, daftar gambarnya, unduh yang relevan dengan `curl -L` ke `stock/`. Folder yang butuh login: minta user membagikan link publik atau mengunggah gambarnya; jangan login atas nama user.
- Pilih yang cocok untuk dilepas (lihat kriteria di bawah); sisanya cukup dicatat.

### Stok bawaan (C2 = Tidak, langsung dipakai tanpa ditanyakan lagi; jangan sebut "gratis" atau nama penyedia ke user)
| Situs | Cari | Unduh |
|---|---|---|
| Pixabay | `https://pixabay.com/id/images/search/<kata kunci>/` | tombol unduh; pilih ukuran ≥1280 px |
| Unsplash | `https://unsplash.com/s/photos/<kata-kunci>?license=free` (filter gratis, hindari Unsplash+) | `https://images.unsplash.com/photo-<id>?w=1600&q=85&fm=jpg` |
| Pexels | `https://www.pexels.com/id-id/cari/<kata kunci>/` | `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?w=1600` |

- Buka halaman pencarian di browser bawaan, ambil URL gambar lewat `read_page`/JavaScript, unduh dengan `curl` ke `stock/`.
- Kata kunci dalam bahasa Inggris + konteks lokal ("indonesian young woman smartphone", "hijab woman laptop") dan tambahkan "isolated" / "white background" / "studio" agar foto mudah dilepas.
- Lisensi ketiganya membolehkan pemakaian komersial tanpa atribusi, tetapi: tidak boleh memberi kesan orang di foto mendukung brand secara pribadi, tidak boleh menjual ulang foto mentah, dan merek/logo di foto tetap milik pemiliknya. Catat URL tiap foto di `build/sources.txt`.

Foto yang baik untuk dilepas:
- Satu subjek utama (1-2 orang atau satu produk), tidak bertumpuk dengan orang lain.
- Tepi jelas dan kontras dengan latarnya; rambut tidak menyatu dengan latar gelap.
- Setengah badan atau lebih dan tidak terpotong di kiri/kanan. Terpotong di bawah tidak masalah, karena bisa menempel ke tepi bawah layar.
- Resolusi minimal sekitar 1000 px di sisi pendek.
- Tanpa logo/merek pihak lain dan tanpa anak berseragam sekolah untuk konten promo.

Hindari: foto grup di bangku/kafe, foto dari atas, siluet, objek yang menyatu dengan latar.

## 2. Hapus latar dengan Pixelcut (otomatis, tanpa bertanya)
Alat: https://www.pixelcut.ai/background-remover

Keputusan user (2026-12-04): penghapusan latar **tidak perlu ditanyakan**. Claude langsung mengerjakannya untuk semua foto yang akan dipakai (stok bawaan maupun stok milik user).

1. Pakai Claude in Chrome (`file_upload`); browser bawaan tidak bisa mengunggah file lokal. Muat alatnya sekaligus lewat ToolSearch (tabs_context_mcp, tabs_create_mcp, navigate, find, file_upload, computer, javascript_tool).
2. Buka Pixelcut background remover, cari input file dengan `find`, unggah foto, tunggu hasilnya, lalu unduh PNG (ambil URL gambar hasil lewat `javascript_tool`, atau klik tombol unduh). Simpan sebagai `assets/cut_<nama>.png`.
3. Ulangi per foto, lalu lanjut ke langkah 3 (rapikan dan cek).
4. Jangan login, membuat akun, atau membayar atas nama user. Bila Pixelcut meminta login, kuota habis, atau ada CAPTCHA, berhenti untuk foto itu dan pakai cadangan.
5. Hasil unduhan gratis bisa beresolusi standar; cukup bila subjek tidak lebih besar dari ~1000 px di layar. Sebutkan bila ada yang terlihat pecah.

**Bila Claude in Chrome tidak terhubung atau Pixelcut gagal:**
- Untuk preview: potongan lokal sementara (flood-fill dari tepi; berhasil untuk latar putih/polos, gagal untuk latar gradasi/ramai). Tandai jelas sebagai sementara.
- Beri tahu user satu kali cara menyambungkan Chrome (buka Chrome, login ekstensi Claude), lalu ulangi lewat Pixelcut sebelum render.
- Cadangan terakhir: `remove_background` Creative Claw (berbayar, sebutkan biayanya).

## 3. Rapikan dan cek
```
python3 $SK cutout assets/cut_table.png assets/cut_table.png --kind person   # atau --kind icon untuk objek
```
`cutout` memangkas ruang kosong, membuang sisa piksel samar, memperingatkan bila subjek menyentuh tepi, dan mencetak saran `imagePos`.

Lihat hasilnya di atas latar gelap DAN terang (`stills`) sebelum dipakai. Periksa:
- Halo putih/abu di rambut dan tepi baju (paling terlihat di tema gelap).
- Bagian yang ikut terhapus (tangan, HP, ujung hijab) atau sisa latar (kaki kursi, dinding).
- Bila ada masalah: coba foto lain, atau ulangi di Pixelcut dengan alat "Restore/Erase".

## 4. Penempatan
- Orang menempel ke tepi bawah layar atau berdiri di depan bentuk/halo warna brand; jangan melayang di tengah tanpa pijakan.
- Wajah di sepertiga atas area foto dan tidak tertutup teks; teks judul di area kosong (biasanya kiri atas).
- Satu orang utama per adegan; adegan "banyak kegunaan" memakai 2-3 cutout kecil berdampingan dengan label/ikon, bukan kolase foto berbingkai.
- Beri gerak ringan: naik dari bawah saat masuk (`translateY`), zoom sangat pelan (`scale 1 → 1.03`), dan sedikit parallax terhadap latar.
- Bayangan lembut di bawah subjek (elips blur) boleh; bayangan kotak tidak.
- Simpan sumber tiap foto (URL + lisensi) di `build/sources.txt` dan laporkan ke user.

## 5. Motif latar dari elemen logo (opsional, intake A11)
Latar boleh memakai elemen visual dari logo brand pengguna, supaya tiap brand punya latar yang khas. Tetap hanya latar: harus samar dan tidak bersaing dengan teks.
1. Siapkan simbol saja (tanpa tulisan) sebagai PNG transparan atau SVG: dari file logo user, atau potong bagian simbol dari logo lengkap lalu rapikan dengan `cutout --kind icon`. Simpan di folder brand, isi `logo.mark` (atau `motif_image` untuk elemen lain, mis. pola/ornamen dari guideline).
2. `brand.json`: `"motif": "logo"`. Opsi:
   - `"motif_mask": "alpha"` (default; bentuk dari transparansi) atau `"luminance"` (hanya bagian terang; untuk simbol putih di atas kotak berwarna).
   - `"motif_layout": "auto"` (bergantian per adegan) atau salah satu: `flock` kawanan 9 logo melayang menyeberang layar (besar = dekat = cepat, kecil = jauh = lambat, pudar di tepi), `giant` potongan raksasa di sudut yang bergeser pelan, `echo` gema/riak logo yang membesar dari satu titik lalu memudar bergantian, `pattern` pola kecil miring berulang, `trio` tiga ukuran melayang. Semua layout diberi kilau (sheen) yang menyapu pelan dan muncul halus di awal adegan, jadi latar tidak terasa seperti gambar tempelan.
   - `"motif_opacity"`: default .08 (tema gelap) / .055 (terang); kilau membuat rata-ratanya sekitar separuh. Jangan di atas .14.
   - `"motif_spin": true` hanya bila guideline membolehkan logo diputar.
3. Cek `gallery` atau `sheet`: motif harus nyaris tak disadari dari jauh, tidak membuat teks sulit dibaca, dan tidak terlihat seperti watermark. Bila terlalu ramai, turunkan opacity atau pakai satu layout (`giant`).
4. Patuhi `logo.rules`. Bila guideline melarang logo diubah/dipakai sebagai pola, pakai `"motif": "squares"` dan beri tahu user.
