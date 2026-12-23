#!/bin/bash
# Rebuilds img/ from the lodge's photos on the NAS (read only). Needs macOS sips and ImageMagick (magick).
# Output: resized WebP copies with all metadata (EXIF, GPS) stripped. Run from the guide folder.
set -euo pipefail
# Set PHOTOS_WEB and PHOTOS_AIR to the two source folders (kept off GitHub on purpose).
WEB="${PHOTOS_WEB:?set PHOTOS_WEB to the website photo folder}"
AIR="${PHOTOS_AIR:?set PHOTOS_AIR to the Airbnb photo folder}"
OUT="$(cd "$(dirname "$0")/.." && pwd)/img"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT"

# name | source file | width | quality | extra rotation (degrees clockwise) | crop after resizing (WxH+X+Y)
build() { # $1 name  $2 source  $3 width  $4 quality  $5 rotate  $6 crop
  local src="$2"
  case "$src" in
    *.DNG) sips -Z 2400 -s format jpeg "$src" --out "$TMP/raw.jpg" >/dev/null; src="$TMP/raw.jpg" ;;
  esac
  local crop=(); [ -n "${6:-}" ] && crop=(-crop "$6" +repage)
  magick "$src" -auto-orient -rotate "${5:-0}" -resize "${3}x>" ${crop[@]+"${crop[@]}"} -strip -quality "$4" "$OUT/$1.webp"
}

build hero-1800   "$WEB/IMG_1921_edited.jpg" 1800 72
build hero-900    "$WEB/IMG_1921_edited.jpg" 900  70
build front-door  "$WEB/8BAC7BCD-D82E-4224-BEE4-EEC17D64B4DA_1_201_a_edited.jpg" 1000 74
build garden      "$AIR/IMG_0120.DNG" 1000 72
build entrance    "$AIR/IMG_0143.DNG" 1000 72 0 872x1163+0+100  # keep this crop
build living      "$WEB/IMG_2053.jpeg" 1000 74
build dining      "$WEB/IMG_2143.jpeg" 1000 74
build woodfire    "$WEB/IMG_2141_edited.jpg" 1000 74
build bedroom-1   "$WEB/IMG_1675.jpeg" 1000 74
build bedroom-2   "$WEB/IMG_2046.jpeg" 1000 74
build sunset-peaks "$WEB/IMG_0764.jpeg" 1000 74
build chairlift   "$WEB/C5EA8397-A35E-483C-97FF-69D0F2CF3819.jpeg" 1000 74
build snow-gums   "$WEB/FullSizeRender.jpeg" 1000 74
ls -la "$OUT"
