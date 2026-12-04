# skill-reels-digimotion

Skill Claude Code untuk membuat video reels 9:16 (juga 1:1/16:9) bagi brand apa pun: intake brand, naskah VO, gambar lepasan, animasi yang menempel ke kata VO, musik, preview, lalu render MP4.

- **24 adegan siap pakai** (lihat `scenes/CATALOG.md`) yang otomatis mengikuti warna, font, dan logo dari `brand.json`.
![24 adegan](docs/gallery.png)

- **Pustaka bersama:** adegan baru dari pengguna masuk lewat Pull Request; semua pengguna mendapatkannya lewat `reel.py update`.

## Pasang
```bash
git clone https://github.com/digimonsta-ivo/skill-reels-digimotion ~/.claude/skills/skill-reels-digimotion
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
