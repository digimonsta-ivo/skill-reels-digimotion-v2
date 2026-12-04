# Key visual: gambar lepasan

Semua orang, produk, dan objek tampil **lepas** di atas latar tema: PNG transparan, tanpa bingkai, kartu foto, sudut membulat, atau bayangan kotak. Kartu UI (harga, langkah, notifikasi) tetap boleh, karena itu grafis, bukan foto.

## 1. Pilih foto yang mudah dilepas
Sumber berurutan: stok milik brand/akun berbayar user (intake C2) → stok gratis dari penyedia pilihan user (intake C3) → gambar AI (C4) → ikon/HTML bawaan.

### Stok milik user (C2 = Ya)
- **Unggahan di chat:** simpan ke `stock/` dengan nama jelas.
- **Link penyimpanan** (folder server, Google Drive, Dropbox, katalog aset web): buka di browser bawaan, daftar gambarnya, unduh yang relevan dengan `curl -L` ke `stock/`. Folder yang butuh login: minta user membagikan link publik atau mengunggah gambarnya; jangan login atas nama user.
- Pilih yang cocok untuk dilepas (lihat kriteria di bawah); sisanya cukup dicatat.

### Stock image (C2 = "Pakai stock image"; internal: jangan sebut nama penyedia ke user, cukup "stock image")
| Penyedia | Situs | Lisensi gratis | Cara skill mengambil |
|---|---|---|---|
| Pixabay | https://pixabay.com/id/ | Pixabay License: komersial, tanpa atribusi | `stock --source pixabay` (kunci API gratis) · browser bawaan · user unggah |
| Pexels | https://www.pexels.com/id-id/ | Pexels License: komersial, tanpa atribusi | `stock --source pexels` (kunci API gratis) · browser bawaan · user unggah |
| Unsplash | https://unsplash.com/id | Unsplash License (hindari foto Unsplash+) | `stock --source unsplash` (kunci API gratis) · browser bawaan · user unggah |
| Magnific | https://www.magnific.com/idn/foto | Gratis wajib atribusi; konten Premium berbayar (jangan dipakai) | browser bawaan · user unggah |
| Picjumbo | https://picjumbo.com | Gratis komersial (hindari koleksi Premium) | browser bawaan · user unggah |
| Vecteezy | https://www.vecteezy.com | Free License wajib atribusi; Pro berbayar (jangan dipakai) | browser bawaan · user unggah |
| Shopify Burst | https://www.shopify.com/stock-photos | Gratis komersial, tanpa atribusi | browser bawaan · user unggah |
| Openverse (cadangan) | https://openverse.org | hanya CC0 / domain publik (tanpa atribusi) | `stock --source openverse` (tanpa kunci) |

**Prioritas penyedia (tanpa kewajiban atribusi, jadi sumber tidak perlu disebut):** Pexels, Pixabay, Unsplash, Shopify Burst, Picjumbo, Openverse CC0/PDM. **Magnific dan Vecteezy** (gratis wajib atribusi) hanya bila yang lain tidak ada yang cocok, dan setelah user setuju mencantumkan kredit.

**Cara mengambil:**
1. **Lewat API (Pixabay, Pexels, Unsplash), jalan di laptop mana pun tanpa browser:**
   ```
   python3 $SK stock "indonesian young woman smartphone" --source pexels,pixabay,unsplash --n 12
   ```
   Perlu kunci API gratis di `~/.config/reels-digimotion/keys.json` (`{"pexels": "...", "pixabay": "...", "unsplash": "..."}`) atau env `PEXELS_API_KEY`, `PIXABAY_API_KEY`, `UNSPLASH_ACCESS_KEY`. Belum ada kunci → lanjut cara 2/4 tanpa bertanya. Hanya bila hasilnya kurang, tawarkan ke user membuat kunci API gratis (Pexels: pexels.com/api, Pixabay: pixabay.com/api/docs, Unsplash: unsplash.com/developers) untuk pilihan foto lebih banyak.
2. **Lewat browser bawaan** (aplikasi desktop, bila alat `mcp__Claude_Browser__*` ada): buka halaman pencarian penyedia (Pixabay `https://pixabay.com/id/images/search/<kata kunci>/`, Pexels `https://www.pexels.com/id-id/cari/<kata kunci>/`, Unsplash `https://unsplash.com/id/s/foto/<kata-kunci>?license=free`, Magnific `https://www.magnific.com/idn/foto`, Picjumbo `https://picjumbo.com/?s=<kata+kunci>`, Vecteezy `https://www.vecteezy.com/free-photos/<kata-kunci>`, Burst `https://www.shopify.com/stock-photos/photos/search?q=<kata+kunci>`), pilih foto **gratis** (bukan Premium/Pro/Unsplash+), ambil URL unduhannya lewat `read_page`/JavaScript, unduh dengan `curl -L` ke `stock/<kata>/`. Jangan login, membuat akun, atau melewati CAPTCHA; bila diminta, pakai cara 3.
3. **User mengunduh sendiri** (hanya bila cara 1, 2, 4 tidak menghasilkan foto yang cocok): beri 2-3 link pencarian + kriteria foto (di bawah), minta fotonya diunggah di chat atau ditaruh di folder `stock/` proyek.
4. **Tanpa kunci/browser:** `stock "kata kunci"` (otomatis memakai Openverse CC0/domain publik bila belum ada kunci API).

- `stock` menghasilkan `stock/<kata>/01.jpg..` + `sheet.jpg` bernomor (lisensi + ukuran) + `candidates.json`. **Lihat `sheet.jpg`** (Read), pilih nomor yang memenuhi kriteria. Tidak ada yang cocok → ganti kata kunci.
- Kata kunci dalam bahasa Inggris + konteks lokal ("indonesian young woman smartphone", "hijab woman laptop") dan tambahkan "isolated" / "white background" / "studio" agar foto mudah dilepas.
- Atribusi: pakai hanya foto yang tidak mewajibkan atribusi (daftar prioritas di atas), supaya sumber tidak perlu disebut. Ke user cukup laporkan "stock image". Sumber tetap dicatat internal di `build/sources.txt` untuk jejak lisensi. Semua penyedia: jangan memberi kesan orang di foto mendukung brand, jangan menjual ulang foto mentah, merek/logo di foto tetap milik pemiliknya. Sumber foto tercatat di `build/sources.txt` saat `removebg` (foto dari browser/unggahan: tulis sumbernya manual di file itu).

**Wajib:** adegan yang punya isian `image` (hook, phook, statement, product, services, quote, team, dst.) memakai foto asli yang sudah dilepas, bukan `sample/` (gambar contoh abu-abu bertulisan CONTOH). `build` memberi PERINGATAN bila masih ada `sample/`. Bila foto benar-benar tidak didapat, pilih adegan tanpa foto (grid, hub, stat, steps, timeline, offer, locate, tips) dan beri tahu user.

Foto yang baik untuk dilepas:
- Satu subjek utama (1-2 orang atau satu produk), tidak bertumpuk dengan orang lain.
- Tepi jelas dan kontras dengan latarnya; rambut tidak menyatu dengan latar gelap.
- Setengah badan atau lebih dan tidak terpotong di kiri/kanan. Terpotong di bawah tidak masalah, karena bisa menempel ke tepi bawah layar.
- Resolusi minimal sekitar 1000 px di sisi pendek.
- Tanpa logo/merek pihak lain dan tanpa anak berseragam sekolah untuk konten promo.

Hindari: foto grup di bangku/kafe, foto dari atas, siluet, objek yang menyatu dengan latar.

## 2. Hapus latar (otomatis, tanpa bertanya)
Keputusan user (2026-12-04): penghapusan latar **tidak perlu ditanyakan**. Claude langsung mengerjakannya untuk semua foto yang akan dipakai (stok bawaan maupun stok milik user).

**Jalur utama, selalu bisa dipakai (di komputer sendiri, tanpa browser/akun):**
```
python3 $SK removebg stock/<kata-kunci>/03.jpg assets/cut_tokoh.png --kind person   # objek/produk: --kind icon
```
- Memakai rembg (model isnet; diunduh sekali ~170 MB ke `~/.u2net`), lalu otomatis menjalankan `cutout` (pangkas, buang sisa piksel, saran `imagePos`) dan mencatat sumber ke `build/sources.txt`.
- Sekitar 10-60 detik per foto di CPU. Cocok untuk latar polos sampai sedang; rambut halus di latar ramai bisa kurang rapi.

**Jalur kualitas lebih tinggi (opsional) bila Claude in Chrome terhubung:** Pixelcut (https://www.pixelcut.ai/background-remover). Muat alat Chrome sekaligus lewat ToolSearch (tabs_context_mcp, tabs_create_mcp, navigate, find, file_upload, computer, javascript_tool); unggah foto dengan `file_upload`, unduh PNG hasil ke `assets/cut_<nama>.png`, lalu `cutout`. Jangan login, membuat akun, atau membayar atas nama user; bila diminta login/kuota habis/CAPTCHA, kembali ke `removebg`.

**Cadangan terakhir:** `remove_background` Creative Claw (berbayar, sebutkan biayanya).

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
