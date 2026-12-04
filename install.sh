#!/bin/bash
# Pemasang Reels Digimotion (Mac). Jalankan di Terminal:
#   curl -fsSL https://raw.githubusercontent.com/digimonsta-ivo/skill-reels-digimotion-v2/main/install.sh | bash
# Aman dijalankan ulang: yang sudah terpasang dilewati, skill yang sudah ada di-update.
set -e
REPO="https://github.com/digimonsta-ivo/skill-reels-digimotion-v2"
DIR="${REELS_DIGIMOTION_DIR:-$HOME/.claude/skills/skill-reels-digimotion}"
ok()   { printf "  \033[32m✓\033[0m %s\n" "$1"; }
info() { printf "\n\033[1m%s\033[0m\n" "$1"; }
fail() { printf "\n\033[31m%s\033[0m\n" "$1"; exit 1; }
ask()  { local a; read -r -p "$1 [y/N] " a < /dev/tty || true; [[ "$a" =~ ^[YyJj] ]]; }

info "Reels Digimotion v2 - pemasangan"
[[ "$(uname)" == "Darwin" ]] || echo "  Catatan: skrip ini dibuat untuk Mac. Di Linux, pasang git, python3, node, ffmpeg dengan package manager lalu lanjutkan."

info "1/5 Git dan Python"
if ! command -v git >/dev/null || ! command -v python3 >/dev/null; then
  echo "  Git/Python belum ada. Jendela pemasangan Apple Command Line Tools akan muncul."
  xcode-select --install 2>/dev/null || true
  fail "Selesaikan pemasangan di jendela yang muncul, lalu jalankan perintah pemasang ini sekali lagi."
fi
ok "git $(git --version | awk '{print $3}'), $(python3 --version)"

info "2/5 Homebrew (pemasang aplikasi)"
if ! command -v brew >/dev/null; then
  for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do [[ -x "$b" ]] && eval "$("$b" shellenv)"; done
fi
if ! command -v brew >/dev/null; then
  if ! command -v node >/dev/null || ! command -v ffmpeg >/dev/null; then
    echo "  Homebrew dibutuhkan untuk memasang Node.js dan ffmpeg."
    if ask "  Pasang Homebrew sekarang? (akan meminta password Mac Anda)"; then
      /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)" < /dev/tty
      for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do [[ -x "$b" ]] && eval "$("$b" shellenv)"; done
    else
      fail "Pasang Homebrew dari https://brew.sh, lalu jalankan pemasang ini lagi."
    fi
  fi
fi
command -v brew >/dev/null && ok "Homebrew siap"

info "3/5 Node.js dan ffmpeg"
for p in node ffmpeg; do
  if command -v "$p" >/dev/null; then ok "$p sudah ada"; else echo "  memasang $p ..."; brew install "$p"; ok "$p terpasang"; fi
done

info "4/5 Skill"
if [[ -d "$DIR/.git" ]]; then
  git -C "$DIR" pull --ff-only -q && ok "skill di-update: $DIR"
elif [[ -e "$DIR" ]]; then
  fail "Folder $DIR sudah ada tapi bukan hasil pemasang ini. Ganti namanya dulu (mis. tambahkan _lama), lalu jalankan lagi."
else
  mkdir -p "$(dirname "$DIR")"
  git clone -q "$REPO" "$DIR" && ok "skill terpasang: $DIR"
fi

info "5/5 Pustaka pendukung (suara bawaan, perekam animasi)"
python3 "$DIR/scripts/reel.py" setup

[[ -d "/Applications/Google Chrome.app" ]] || echo "  Catatan: Google Chrome tidak ditemukan; perekam memakai Chromium bawaan yang baru dipasang."

info "Selesai!"
cat <<'EOF'
  Langkah berikutnya:
  1. Tutup lalu buka lagi aplikasi Claude (atau `claude` di Terminal).
  2. Buka tab Code, pilih folder kerja Anda.
  3. Ketik:  /skill-reels-digimotion buatkan reels untuk [brand Anda] tentang [topik]
  Panduan: https://github.com/digimonsta-ivo/skill-reels-digimotion-v2/blob/main/PANDUAN_PENGGUNA_BARU.md
EOF
