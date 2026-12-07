#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
CSV="$DIR/../../dulieu/nhanvien.csv"
if [ ! -f "$CSV" ]; then
  echo "Khong tim thay file: $CSV"
  exit 1
fi
awk -F',' 'NR > 1 { printf "%s: %d VND\n", $1, ($3 + $4) }' "$CSV"
