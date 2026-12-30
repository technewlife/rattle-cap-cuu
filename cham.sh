#!/bin/bash
# Chấm bốn bản bằng AnTT. Cách dùng: ./cham.sh /duong-dan/toi/rattle
set -u
rattle=$(cd "${1:?Thiếu đường dẫn tới thư mục rattle}" && pwd) || exit 1
antt="$rattle/antt/target/release/antt"
[ -x "$antt" ] || { echo "Chưa thấy $antt, xem README để dựng AnTT."; exit 1; }
cd "$(dirname "$0")" || exit 1
tam=$(mktemp -d); trap 'rm -rf "$tam"' EXIT
cp -r [1-4]-* "$tam"
for d in [1-4]-*; do
  echo "=== $d"
  sed -i "s#/duong-dan/rattle#$rattle#" "$tam/$d/antt-project.json"
  (cd "$tam/$d" && ANTT_CACHE_DIR="$tam/$d/.cache" "$antt" check .)
  echo "mã thoát: $?"
done
