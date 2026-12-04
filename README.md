# skill-reels-digimotion v2

Skill Claude Code untuk membuat video reels 9:16 (juga 1:1/16:9) bagi brand apa pun: intake brand, naskah VO, gambar lepasan, animasi yang menempel ke kata VO, musik, preview, lalu render MP4.

- **24 adegan siap pakai** (lihat `scenes/CATALOG.md`) yang otomatis mengikuti warna, font, dan logo dari `brand.json`.
![24 adegan](docs/gallery.png)

- **Pustaka bersama:** adegan baru dari pengguna masuk lewat Pull Request; semua pengguna mendapatkannya lewat `reel.py update`.

**Pengguna baru / laptop baru: mulai dari [PANDUAN_PENGGUNA_BARU.md](PANDUAN_PENGGUNA_BARU.md)** (pasang dengan satu perintah, lalu reels pertama). Referensi lengkap: [CARA_PAKAI.md](CARA_PAKAI.md).

## Yang baru di v2
- **Latar tidak flat**: mesh gradient berwarna yang bergerak, motif kotak berputar, tekstur grain halus (`background`, `motif`, `grain`).
- **Motif dari logo brand** yang bergerak dinamis: kawanan melayang (parallax), gema/riak, potongan raksasa, pola, trio, plus kilau yang menyapu pelan (`"motif": "logo"`, `logo.mark`).
- **Font**: Rethink Sans family sebagai bawaan (headline 800, isi 500), atau font berbeda untuk headline dan isi dari file sendiri / Google Font yang diunduh otomatis.
- **Suara bawaan** bisa dipilih: `"voice": "ardi"` atau `"gadis"`.
- **Video pendek**: `"outro"` mengatur lama musik penutup (mis. reels 10-15 detik).

![Motif logo](docs/motif-logo.png)

## Pasang
Satu perintah di Terminal (Mac) — mengecek/memasang Git, Homebrew, Node.js, ffmpeg, skill, dan pustaka pendukung:
```bash
curl -fsSL https://raw.githubusercontent.com/digimonsta-ivo/skill-reels-digimotion-v2/main/install.sh | bash
```
Atau manual:
```bash
git clone https://github.com/digimonsta-ivo/skill-reels-digimotion-v2 ~/.claude/skills/skill-reels-digimotion
python3 ~/.claude/skills/skill-reels-digimotion/scripts/reel.py setup
```
Butuh: Python 3, Node.js, ffmpeg, Google Chrome (atau Chromium dari Playwright). Untuk berbagi adegan: GitHub CLI (`gh auth login`).

## Perintah inti
```bash
SK=~/.claude/skills/skill-reels-digimotion/scripts/reel.py
python3 $SK update                                  # ambil adegan terbaru
python3 $SK new proyek_saya --brand brand.json      # proyek baru
python3 $SK gallery /tmp/galeri --brand brand.json  # lihat semua adegan dengan brand Anda
python3 $SK draft && python3 $SK build && python3 $SK launch
python3 $SK render && python3 $SK qa
python3 $SK promote nama_adegan [--share --yes]     # sumbang adegan baru
```
Lihat `CONTRIBUTING.md` untuk aturan adegan.
