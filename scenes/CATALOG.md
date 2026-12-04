# Katalog adegan

Dibuat otomatis oleh `reel.py catalog` dari `scenes/*/meta.json`. Jangan diedit manual.

Total: **24 adegan**.

| Tipe | Nama | Kapan dipakai | Varian | Tema saran | Asal |
|---|---|---|---|---|---|
| `beforeafter` | Sebelum / sesudah | Dua kolom: masalah (dicoret, redup) lalu solusi (masuk dari kanan, dicentang). | label bebas (Dulu/Sekarang, Tanpa/Dengan) | dark | v1 (baru) |
| `compare` | Dulu vs sekarang (browser vs chat) | Perubahan perilaku: tumpukan jendela browser lalu tanya-jawab dengan daftar centang. | icon/mascot: path gambar atau nama ikon | light | v1 |
| `end` | Penutup | Logo, ajakan, tombol CTA, alamat web, tagline. | dengan/tanpa url | cover | v1 |
| `event` | Undangan acara | Acara/promo bertanggal: label, judul, tanggal besar, jam/tempat, ajakan. | dengan/tanpa note dan cta | dark | v1 (baru) |
| `grid` | Kisi 2x2 | Empat poin setara dengan ikon (fitur, nilai, kegiatan). | - | bright | v1 |
| `hook` | Pembuka foto + judul | Pembuka umum: orang lepasan + judul; opsional kotak pencarian, judul kedua, balon chat, chip. | polos | +search | +swap | +bubble | +chip | dark | v1 |
| `hub` | Inti + sumber yang mengalir | Satu inti (teks/logo) dengan 2-4 sumber yang mengalir ke inti. | 3 atau 4 node | dark | v1 |
| `intro` | Perkenalan brand | Kenalkan brand: ikon/logo besar, nama, lencana keunggulan, 2 sektor. | - | bright | v1 |
| `locate` | Lokasi bertingkat | Alamat/wilayah dari besar ke kecil, pin jatuh di tingkat terakhir, chip "dekat dengan". | 2-4 tingkat; near opsional 0-3 | light | v1 |
| `offer` | Kartu penawaran | Promo/paket: angka besar menghitung naik, masa berlaku, harga, stiker. | - | bright | v1 |
| `phook` | Pembuka dengan chip | Pembuka: orang lepasan di depan bentuk warna + pill + 2-3 chip masalah/nilai. | chipStyle warn (masalah, goyang) | good (nilai positif) | dark | v1 |
| `product` | Produk + fitur + harga | Satu produk lepasan dengan 2-4 keterangan fitur dan label harga. | dengan/tanpa harga | light | v1 (baru) |
| `qhook` | Pembuka foto kartu + notifikasi | Pembuka masalah sehari-hari: foto dalam kartu, notifikasi, meter yang menyusut, chip aktivitas. | - | dark | v1 |
| `quote` | Testimoni | Kutipan pelanggan/tokoh: kalimat muncul per kata, orang lepasan, kartu nama, opsional bintang. | dengan/tanpa judul, bintang | light | v1 (baru) |
| `rank` | Daftar peringkat + brand penonton | Daftar rekomendasi berbintang, brand penonton di baris terakhir dengan tanda tanya. | - | light | v1 |
| `services` | Daftar poin + gambar lepasan | 2-4 layanan/kegiatan + objek atau orang lepasan. | imageFrom right (objek masuk menyamping) | bottom (orang naik dari bawah) | dark | v1 |
| `stat` | Angka besar + cincin | Satu data utama dengan cincin progres, opsional kartu dan sumber. | dengan/tanpa kartu | bright | v1 |
| `statement` | Pernyataan + kata besar | Pesan kunci: judul kecil (baris terakhir bisa dicoret) + 1-3 kata besar + orang lepasan. | dengan/tanpa coretan, landmark | bright | v1 |
| `steps` | Ponsel + langkah | Cara pakai/beli di aplikasi: ponsel, 3 langkah, tanda selesai. | - | light | v1 |
| `team` | Tim / tokoh | 2-3 orang lepasan berdampingan dengan nama dan peran. | 2 atau 3 orang | light | v1 (baru) |
| `timeline` | Linimasa | Sejarah/tonggak brand: 2-4 tahun dengan judul singkat. | 2-4 titik | dark | v1 (baru) |
| `tips` | Kartu tips bernomor | 2-3 langkah/tips dengan ilustrasi atau ikon. | 2 atau 3 kartu | light | v1 |
| `uses` | Tiga kartu foto horizontal | Tiga kegunaan, tiap kartu foto + ikon + label (foto boleh persegi di kartu). | - | light | v1 |
| `why` | Angka pengalaman + alasan | Tahun/jumlah besar, 2 kartu alasan, 2 hasil. | - | light | v1 |

Isian tiap tipe: lihat `fields` dan contoh `sample` di `scenes/<tipe>/meta.json`.
