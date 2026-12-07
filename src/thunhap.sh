#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
DATA="$DIR/../data/nhanvien.csv"
RESULT="$DIR/../result/ketqua_thunhap.txt"
if [ ! -f "$DATA" ]; then
  echo "Khong tim thay file: $DATA"
  exit 1
fi
awk -F',' 'NR > 1 { printf "%s: %d VND\n", $1, ($3 + $4) }' "$DATA" | tee "$RESULT"
