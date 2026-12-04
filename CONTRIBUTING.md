# Menyumbang adegan

Pustaka adegan tumbuh dari pemakaian. Saat sebuah reels butuh tampilan yang belum ada, Claude membuat adegan khusus di proyek, lalu (dengan izin pengguna) mengirimnya ke repo ini sebagai Pull Request.

## Alur
1. Adegan khusus dibuat di proyek: `scenes/<nama>/scene.js`, `scene.css`, `meta.json`.
2. Setelah reels disetujui: `python3 scripts/reel.py promote <nama>` → masuk `scenes-local/` (dipakai di semua proyek di komputer itu).
3. Bila pengguna setuju berbagi: `python3 scripts/reel.py promote <nama> --share --yes` → fork + branch `scene/<nama>` + Pull Request (butuh `gh auth login`).
4. GitHub Actions (`scene-check`) memeriksa adegan dan membuat pratinjau.
5. Pemilik repo meninjau dan klik **Merge**. Semua pengguna mendapatkannya lewat `reel.py update` (otomatis di awal tiap sesi skill).

## Aturan adegan (dicek otomatis oleh `reel.py check`)
- Nama folder = nama fungsi = `meta.json.name`: huruf kecil/angka, 2-24 karakter, belum dipakai.
- Folder hanya berisi `scene.js`, `scene.css`, `meta.json`. **Tanpa gambar, logo, foto, atau teks klien.**
- Warna hanya lewat variabel brand: `var(--o --n --b --s --lb --g --p --po --y)`, turunan `--o2 --o3 --t1..t4 --mut`, dan `--ink/--acc` tema. Kode warna langsung hanya putih/hitam.
- `update(t)` murni fungsi waktu: tanpa jaringan (`fetch`, URL), penyimpanan, `Math.random`, `Date`, timer, `eval`. Render mengambil frame paralel.
- Efek suara lewat `ev(...)`; animasi lewat `ez/pop/pr/out/io/tf/lines` dari engine; ikon lewat `ICON`/`ico()`/`media()` (lihat `scenes/_core.js`).
- `meta.json`: `name, title, use (kapan dipakai), fields, variants, theme_hint, sample`. Semua cue di `sample` memakai `"@detik"`; gambar contoh hanya dari `sample/`.
- Ukuran total < 24 KB.
- Jangan mengubah isian (fields) adegan yang sudah ada dengan cara yang merusak reels lama; tambahkan varian (field opsional) atau buat adegan baru.

## Kenapa merge tidak otomatis
Adegan adalah JavaScript yang dijalankan di komputer setiap pengguna. Pemeriksaan otomatis menyaring pola berbahaya dan konten klien, tetapi tinjauan manusia tetap jadi pengaman terakhir. Pemilik repo boleh menambah peninjau tepercaya (CODEOWNERS).

## Lisensi
Dengan mengirim Pull Request, Anda setuju kontribusi dirilis di bawah lisensi MIT repo ini.

## Font di adegan
Jangan menulis nama font. Pakai `font-weight` biasa: 700–900 = font headline brand, 500 = berat isi brand, 600 = isi tebal. Build menerjemahkannya ke `var(--fh)`/`var(--wh)`/`var(--wb)`, jadi adegan ikut font pilihan tiap pengguna.
