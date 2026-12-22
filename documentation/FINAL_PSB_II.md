# Dokumentasi final PSB II — SORE

Kelompok 11, Teknik Biomedis ITERA. Prototipe pengingat postur berbasis ESP32, MPU6050, dan motor getar.

## Gambar dan diagram

### Flowchart pengujian
![flowchart_pengujian](pengujian/flowchart_pengujian.png)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 20. Gambar diekstrak tanpa pengeditan.

### Pitch rekonstruksi
![pitch_rekonstruksi](pengujian/pitch_rekonstruksi.png)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 25. Gambar diekstrak tanpa pengeditan.

### Roll simulasi
![roll_simulasi](pengujian/roll_simulasi.png)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 26. Gambar diekstrak tanpa pengeditan.

### Galat dataset
![galat_dataset](pengujian/galat_dataset.png)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 27. Gambar diekstrak tanpa pengeditan.

### Wearable 01
![wearable_01](desain/wearable_01.jpeg)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 35. Gambar diekstrak tanpa pengeditan.

### Wearable 02
![wearable_02](desain/wearable_02.jpeg)
Sumber: BM500 Kelompok 11(1).pdf, halaman PDF 35. Gambar diekstrak tanpa pengeditan.

### Flowchart implementasi
![flowchart_implementasi](pengujian/flowchart_implementasi.png)
Sumber: BM400 Kelompok 11(1).pdf, halaman PDF 13. Gambar diekstrak tanpa pengeditan.

### Flowchart algoritma
![flowchart_algoritma](pengujian/flowchart_algoritma.png)
Sumber: BM400 Kelompok 11(1).pdf, halaman PDF 24. Gambar diekstrak tanpa pengeditan.

### Desain 3d awal
![desain_3d_awal](desain/desain_3d_awal.jpeg)
Sumber: KELOMPOK 11_PERANCANGAN AWAL SISTEM(1).pdf, halaman PDF 1. Gambar diekstrak tanpa pengeditan.

### Wokwi awal
![wokwi_awal](desain/wokwi_awal.jpeg)
Sumber: KELOMPOK 11_PERANCANGAN AWAL SISTEM(1).pdf, halaman PDF 2. Gambar diekstrak tanpa pengeditan.

Skematik Wokwi adalah rancangan awal, bukan bukti wiring aktual. Gunakan driver motor sesuai dokumentasi hardware. Diagram algoritma laporan tidak menggantikan kode firmware.

## Hasil dan status validasi

| Parameter | Nilai | Status |
|---|---:|---|
| Daya idle | 1,204 W | Tabel BM500; data mentah tegangan/arus belum tersedia |
| Daya monitoring | 1,460 W | Sama |
| Daya peringatan | 1,880 W | Sama |
| MAE pitch / roll | 0,860° / 0,748° | Rekonstruksi / simulasi |
| RMSE pitch / roll | 0,962° / 0,839° | Lima rata-rata sudut |
| Galat maksimum individual pitch / roll | 1,60° / 1,30° | Memenuhi target 2° secara numerik saja |
| Peringatan / durasi | 74 / 336 detik | Simulasi lima responden |

Data sudut dan responden tersedia di [addendum sebelumnya](../sore_test_addendum/README.md). Data daya disalin dari BM500 Tabel 2.1; status pengukuran belum diverifikasi independen. Rasio daya terhadap 15 W bukan efisiensi energi.

Firmware repositori menggunakan deviasi >15°, durasi 3 detik, dan pemulihan ≤8°; cuplikan dashboard dan simulasi mencantumkan 10°. Versi firmware saat cuplikan diambil belum dipastikan.

Latensi, SUS, akurasi klasifikasi, getaran fisik, ketahanan baterai dan efektivitas klinis belum tervalidasi. Foto pengguna lainnya disediakan terpisah untuk pemeriksaan izin publikasi dan privasi.


## Dokumentasi antarmuka aktual

Ketiga screenshot berikut diberikan oleh tim dan disimpan dalam format WebP asli tanpa perubahan.

### Bluetooth belum training

![bluetooth_belum_training](antarmuka/bluetooth_belum_training.webp)

Terminal Bluetooth sebelum kalibrasi: status BELUM TRAINING, sistem dan motor OFF.

### Dashboard monitoring

![dashboard_monitoring](antarmuka/dashboard_monitoring.webp)

Dashboard monitoring: sudut -16,55°, baseline -34,48°, deviasi 17,93°, sensitivitas 10°, lima peringatan, motor OFF.

### Dashboard kontrol

![dashboard_kontrol](antarmuka/dashboard_kontrol.webp)

Dashboard kontrol: simpan posisi tegak, mulai/matikan sistem, reset laporan dan training.

Cuplikan berasal dari waktu berbeda dan tidak membuktikan sinkronisasi, aktivasi fisik motor atau kesesuaian versi firmware.

## Tim

Kelompok 11 — Perancangan Sistem Biomedis II.

Program Studi Teknik Biomedis, Institut Teknologi Sumatera (ITERA).

| Nama | NIM | Peran |
|---|---|---|
| Muharrahmi | 123430058 | Ketua kelompok |
| Nadira Aulivia Az-Zahra | 123430071 | Anggota |
| Nahdia Shofi Rahayu | 123430100 | Anggota |

Dosen pembimbing: Nurul Maulidiyah, S.Si., M.Sc.

## Status dokumen

| Dokumen | Status |
|---|---|
| BM400 — Implementasi | Selesai |
| BM500 — Pengujian | Selesai |
| Manuskrip jurnal Electrician | Selesai menurut konfirmasi tim; file menyusul |
| Dokumentasi GitHub | Finalisasi |

## Referensi

- BM400 Kelompok 11, Implementasi, 2026.
- BM500 Kelompok 11, Pengujian, 2026.
- Perancangan Awal Sistem Kelompok 11, 2026.
- Figueira et al., Sensors 24(4), 1341, 2024. https://doi.org/10.3390/s24041341
- Lee et al., Sensors 23(15), 6761, 2023. https://doi.org/10.3390/s23156761
