#!/usr/bin/env bash
# Creates a fake drone-survey folder to practise on. Safe to re-run.
set -euo pipefail
rm -rf practice
mkdir -p practice/raw
for day in 2024-06-12 2024-07-03 2024-08-21; do
  for i in $(seq -w 1 6); do
    f="practice/raw/DJI_${day//-/}_00${i}.JPG"
    head -c 2048 /dev/urandom > "$f"      # stand-in for an image
  done
done
echo "flight notes: wind 2 m/s, 60 m altitude" > practice/raw/.flightlog
{
  echo "sample_id,plot,date,soc_percent,clay_percent"
  n=1
  for plot in P1 P2 P3 P4; do
    for rep in 1 2 3; do
      soc=$(awk -v s=$n 'BEGIN{srand(s); printf "%.2f", 1.5+rand()*2}')
      clay=$(awk -v s=$((n+100)) 'BEGIN{srand(s); printf "%.1f", 15+rand()*20}')
      echo "S$(printf %02d $n),$plot,2024-06-12,$soc,$clay"
      n=$((n+1))
    done
  done
} > practice/soil_samples.csv
echo "Created $(ls practice/raw | wc -l) images and practice/soil_samples.csv"
