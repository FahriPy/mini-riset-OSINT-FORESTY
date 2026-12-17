#!/bin/bash
rm -rf dataset_dummy/*

python3 -c '
from fpdf import FPDF
from PIL import Image

for i in range(1, 6):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Laporan Operasional Dummy #{i}", ln=1)
    pdf.output(f"dataset_dummy/laporan_{i}.pdf")

for i in range(1, 4):
    img = Image.new("RGB", (200, 200), color=(50, 100, 150))
    img.save(f"dataset_dummy/foto_kantor_{i}.jpg")
'

exiftool -overwrite_original -Author="asep_sysadmin" -Creator="Microsoft Word 2016" -Title="C:\\Users\\asep_sysadmin\\Server_Config\\Draft_1.docx" dataset_dummy/laporan_1.pdf
exiftool -overwrite_original -Author="asep_sysadmin" -Creator="LibreOffice 6.4" dataset_dummy/laporan_2.pdf
exiftool -overwrite_original -Author="udin_finance" -Creator="Microsoft Excel 2019" dataset_dummy/laporan_3.pdf
exiftool -overwrite_original -Artist="asep_sysadmin" -GPSLatitude="6.9733" -GPSLatitudeRef="S" -GPSLongitude="107.6303" -GPSLongitudeRef="E" dataset_dummy/foto_kantor_1.jpg
exiftool -overwrite_original -Artist="udin_finance" dataset_dummy/foto_kantor_2.jpg

mat2 --inplace dataset_dummy/laporan_5.pdf
mat2 --inplace dataset_dummy/foto_kantor_3.jpg

mkdir -p dataset_dummy/repo_internal
cd dataset_dummy/repo_internal
git init -q
git config user.name "asep_sysadmin"
git config user.email "asep_sysadmin@dummy-corp.local"
echo "DB_HOST=192.168.56.101" > .env
echo "DB_PASS=RahasiaDummy2026!" >> .env
git add .env && git commit -m "initial commit config" -q
git rm .env -q && git commit -m "hapus file env" -q
cd ~/mini_riset_osint
echo "Selesai membuat 9 aset dummy!"
