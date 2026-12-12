#!/usr/bin/env bash
# Sort DJI images into one folder per flight date.
# Usage: ./organize_images.sh <input_folder> <output_folder>
# Filenames look like DJI_20240612_001.JPG  -> output/2024-06-12/
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <input_folder> <output_folder>" >&2
  exit 1
fi
in_dir="$1"
out_dir="$2"
count=0

for f in "$in_dir"/DJI_*.JPG; do
  [ -e "$f" ] || { echo "No DJI_*.JPG files in $in_dir"; exit 0; }
  name=$(basename "$f")
  d=$(echo "$name" | cut -d_ -f2)                 # 20240612
  date_dir="${d:0:4}-${d:4:2}-${d:6:2}"           # 2024-06-12
  mkdir -p "$out_dir/$date_dir"
  mv "$f" "$out_dir/$date_dir/"
  count=$((count + 1))
done
echo "Moved $count images into $out_dir"
