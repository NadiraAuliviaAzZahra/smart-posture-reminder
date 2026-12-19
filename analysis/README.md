# Analisis SORE

Python 3, pustaka standar saja. Jalankan dari root repositori:

```bash
python analysis/analisis_simulasi.py
python analysis/analisis_kalibrasi.py data/template_kalibrasi.csv
```

Program simulasi hanya membaca data berlabel simulasi. Program kalibrasi asli dipertahankan dan menghitung MAE, RMSE, SD galat, serta galat maksimum per sumbu menggunakan referensi independen. Perintah kedua akan menolak template kosong sampai diisi hasil aktual. Target pada program asli bukan bukti ketercapaian. Tidak ada analisis inferensial atau klaim efektivitas klinis.
