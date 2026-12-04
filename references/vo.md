# VO: sumber dan pengaturan

Sumber VO ditentukan di intake **B8b**. Apa pun sumbernya, hasil akhirnya satu file audio utuh yang dipasang dengan `words file.mp3` (alignment ke `vo.txt`), lalu `build`.

| Sumber | Siapa yang membuat | Biaya | Yang disiapkan skill |
|---|---|---|---|
| **File VO sendiri** (rekaman talent/tim) | User | — | Naskah final untuk dibaca; minta file + naskah persis yang diucapkan |
| **ElevenLabs** | User | Paket berbayar untuk komersial | Naskah siap tempel + pengaturan (tabel di bawah) |
| **Google AI Studio** (TTS Gemini) | User | Cek kuota/syarat akun | Naskah + instruksi gaya + nama voice |
| **Layanan lain** (Murf, Play.ht, Azure, dll.) | User | Sesuai layanan | Naskah + deskripsi suara; user memilih voice di layanan itu |
| **Creative Claw** | Claude (`generate_speech`) | Kredit; cek saldo dan minta persetujuan dulu | Naskah disetujui, lalu generate |
| **Suara bawaan** (default bila tidak ada) | Claude (`draft`, edge-tts) | Gratis | Langsung dibuat |

## Aturan umum
- Naskah selalu disetujui dulu sebelum user/Claude memakai kredit.
- Tampilkan naskah dalam satu blok kode, sama persis dengan `vo.txt`, tanpa catatan di dalamnya; simpan juga sebagai `VO_SCRIPT.txt`.
- Minta satu file utuh (MP3/WAV), bukan per kalimat. Tidak perlu diperlambat: tempo diatur otomatis (`"tempo": "auto"`).
- Bila user mengubah kata saat merekam/generate, minta naskah barunya. `words` di bawah 90% kecocokan = naskah berbeda; bandingkan transkrip dulu.
- Transkrip tidak membuktikan aksen atau intonasi: minta user mendengarkan hasil akhirnya.

## File VO sendiri
- Rekam di ruang senyap, jarak mikrofon tetap, tanpa musik. 44,1/48 kHz, WAV atau MP3 ≥192 kbps.
- Satu take utuh lebih baik; jeda antar kalimat wajar (skill menambah jeda sendiri).
- Pastikan ada izin pemakaian suara talent untuk konten komersial.

## ElevenLabs
| | Pria (contoh: Yudo) | Perempuan (contoh: Aita) |
|---|---|---|
| Voice ID | `gpzZjtWbZNetDrq8CXKD` | `ffTJE9l3Kt2ipEM32UOc` |
| Model | Eleven v4 | Eleven v4 |
| Stability | 0,45 | 0,55 |
| Similarity | 0,75 | 0,75 |
| Tag pembuka (opsional) | `[upbeat, friendly]` | `[confident, friendly]` |

User boleh memilih voice lain sesuai B9. Paket gratis ElevenLabs hanya untuk non-komersial dan wajib atribusi.

## Google AI Studio (TTS Gemini)
1. Buka aistudio.google.com → **Generate speech** (model TTS Gemini terbaru).
2. Mode single speaker; pilih voice sesuai B9 (mis. voice berkarakter tegas untuk pria, cerah untuk perempuan) dan dengarkan pratinjaunya.
3. Isi instruksi gaya di atas naskah, contoh: *"Bacakan dalam bahasa Indonesia yang natural, santai dan hangat seperti kreator media sosial, tempo sedang."* Sesuaikan dengan A6/B9.
4. Tempel naskah, generate, unduh WAV, kirim ke Claude.
- Cek syarat pemakaian komersial di akun user; sampaikan bila belum yakin.

## Creative Claw (Claude yang generate)
- Cek saldo (`get_credits_balance`) dan estimasi biaya dulu; minta persetujuan.
- Panggil `get_model_params` untuk model yang dipakai, lalu `generate_speech` dengan voice pilihan user (cari dengan `search_voices`, bahasa Indonesia).
- Pakai word timings dari hasilnya bila tersedia (`words file.mp3 --timings t.json`).

## Suara bawaan (default)
- `draft` memakai edge-tts: `id-ID-ArdiNeural` (pria) atau `id-ID-GadisNeural` (perempuan), gratis, langsung jadi.
- Kualitas lebih datar/robotik dibanding ElevenLabs atau Gemini, dan lisensi komersialnya tidak jelas. Cukup untuk uji, konten internal, atau draf; untuk konten brand yang dipublikasikan, sarankan salah satu sumber lain sekali saja, lalu ikuti pilihan user.

## Menulis naskah yang mudah diucapkan
- **Alamat web dibaca "dot", bukan "titik".** Di `vo.txt` tulis seperti diucapkan: `www.tokocontoh.id` → "toko contoh dot id", `contoh.com/promo` → "contoh dot com slash promo". Nama domain boleh dipisah per kata agar TTS tidak mengeja hurufnya. "www" tidak perlu diucapkan. Di layar tetap tulis alamat aslinya (`tokocontoh.id`).
- Aturan "dot" hanya untuk alamat website. Angka desimal tetap dibaca "koma" sesuai bahasa Indonesia (mis. "dua koma lima").
- Angka ditulis huruf; nama brand sesuai `brand.json.pronounce`.
- Pilih padanan Indonesia untuk istilah yang sering salah ucap ("data terstruktur"); istilah Inggris boleh tetap di layar.
- Tandai singkatan dan beri ejaan cadangan khusus untuk layanan TTS (mis. GEO → "Ji-i-o"); ejaan cadangan tidak masuk `vo.txt`.
