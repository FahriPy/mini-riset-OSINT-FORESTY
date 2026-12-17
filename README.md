# Mini Riset OSINT - FORESTY 2026

Repo ini berfungsi sebagai komponen pelengkap penugasan Mini Riset Open Recruitment Study Group FORESTY 2026

Skrip ini berisikan simulasi pengecekan kebocoran metadata serta kebocoran history git pada file dummy itu sendiri, lalu memberikan skor risiko dan memetakan siapa saja entitas yang muncul di beberapa file sekaligus

## Isi File
- `setup_dummy.sh` — membuat 9 file dummy lokal (5 PDF, 3 JPG, 1 repo Git) untuk bahan uji, termasuk 2 file kontrol yang sudah dibersihin memakai `mat2`.
- `correlator.py` — ekstrak metadata memakai `exiftool`, cek history `git log`, lalu mengelompokan identitas lintas-file dan menghitung skor risikonya.

## Kebutuhan
Dijalankan di Ubuntu/WSL dengan command berikut ini:
```bash
sudo apt update && sudo apt install libimage-exiftool-perl mat2 git python3 python3-pil python3-fpdf -y
```
