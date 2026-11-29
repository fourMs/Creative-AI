#!/usr/bin/env bash
# Build the book cover and the banner from the cover photograph.
#   ./scripts/make-cover.sh
# Reads book/figures/cover/creative-ai-cover-source.jpg and uio-logo-en-white.svg and writes the
# cover (2:3, with title, author and the UiO emblem), two smaller copies, and the banner used as
# the site logo. Needs ImageMagick, Inkscape and the Liberation Sans fonts.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../book/figures/cover"
SRC=creative-ai-cover-source.jpg
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
# The emblem alone: the logo file holds the seal and the wordmark, and the seal is its left square.
inkscape uio-logo-en-white.svg --export-type=png --export-height=230 --export-filename="$TMP/logo.png" >/dev/null 2>&1
convert "$TMP/logo.png" -gravity west -crop 230x230+0+0 +repage "$TMP/uio.png"

# Cover, 1200 x 1812: the photograph, the white emblem at the top, title and author on black at the bottom.
convert "$SRC" -resize 1200x1812^ -gravity center -extent 1200x1812 \
  "$TMP/uio.png" -gravity northwest -geometry +60+60 -composite \
  -gravity southwest \
  \( -background black -fill white -font Liberation-Sans-Bold -pointsize 118 label:" CREATIVE AI " \) -geometry +60+190 -composite \
  \( -background black -fill white -font Liberation-Sans -pointsize 54 label:" Alexander Refsum Jensenius " \) -geometry +60+110 -composite \
  -strip -quality 88 creative-ai-cover.jpg
convert creative-ai-cover.jpg -resize 600x -quality 86 creative-ai-cover-600.jpg
convert creative-ai-cover.jpg -resize 300x -quality 86 creative-ai-cover-300.jpg

# Banner, 1713 x 702: a strip of the photograph with the title on black across the middle.
convert "$SRC" -resize 1713x702^ -gravity center -extent 1713x702 \
  \( -background black -fill white -font Liberation-Sans-Bold -pointsize 170 label:" CREATIVE AI " \) -gravity center -composite \
  -strip creative-ai-strip.png
convert creative-ai-strip.png -resize 400x -quality 88 creative-ai-strip-400px.jpg
ls -la creative-ai-cover.jpg creative-ai-cover-600.jpg creative-ai-cover-300.jpg creative-ai-strip.png creative-ai-strip-400px.jpg | awk '{print $5, $9}'
