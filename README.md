# Bai tap thuc hanh Ubuntu, Shell va Python - De 2

Bai thuc hanh mon: Linux va lap trinh ma nguon mo.

## Thong tin sinh vien

- Ho ten: Hang A Vinh
- Ma sinh vien: 2400166
- Lop: K4818 - CNTT1

## Cau truc thu muc

```
vinh_2400166/
|-- dulieu/
|   |-- nhanvien/
|   |-- luong/
|   |-- nhanvien.csv
|   |-- nhanvien1.csv
|   |-- nhanvien_full.csv
|   |-- nhanvien_top.csv
|   `-- luong.csv
`-- Ngonngu/
    |-- python/
    |   `-- songuyento.py
    `-- shell/
        `-- thunhap.sh
```

Ngoai ra repo con co `README.md`, `LICENSE` va `.gitignore`.

## Cau 1 - Cay thu muc

```bash
mkdir -p ~/vinh_2400166/dulieu/nhanvien ~/vinh_2400166/dulieu/luong
mkdir -p ~/vinh_2400166/Ngonngu/shell ~/vinh_2400166/Ngonngu/python
```

## Chuc nang

- Cau 2: tao `dulieu/nhanvien.csv` voi cac truong Ho ten, Phong ban, Luong, Thuong.
  - `dulieu/luong.csv`: lay cot Ho ten va Luong.
  - `dulieu/nhanvien_top.csv`: lay 2 dong dau cua nhanvien.csv.
- Cau 3: noi `dulieu/nhanvien1.csv` vao `dulieu/nhanvien.csv` thanh `dulieu/nhanvien_full.csv`.
- Cau 4: `Ngonngu/shell/thunhap.sh` tinh tong tien Luong + Thuong cho tung nhan vien.
- Cau 5: `Ngonngu/python/songuyento.py` nhap mot so nguyen va kiem tra co phai so nguyen to khong.

## Cach chay

Tu thu muc goc du an:

```bash
bash Ngonngu/shell/thunhap.sh
python3 Ngonngu/python/songuyento.py
```

## Lenh Git da su dung

```bash
git init
git status
git add .
git commit -m "Them bai thuc hanh De 2"
git log --oneline
git push -u origin main
```

## Ket qua chay chuong trinh

```
Nguyen Van A: 9000000 VND
Tran Thi B: 8300000 VND
Le Van C: 12000000 VND
Pham Thi D: 7000000 VND
Do Van E: 10500000 VND
```

```
Nhap mot so nguyen: 17
17 la so nguyen to
```

Repository: https://github.com/hangalenh96-ctrl/vinh_2400166
