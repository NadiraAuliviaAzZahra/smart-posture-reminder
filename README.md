# SORE — Smart Posture Reminder

Proyek **SORE (Smart Posture Reminder)** dikembangkan untuk memantau perubahan kemiringan tubuh bagian atas dan memberikan peringatan getar berdasarkan sudut postur. Perangkat menggunakan **ESP32**, **MPU6050**, motor getar melalui driver, serta dashboard lokal yang dapat diakses melalui Wi-Fi dan kontrol Bluetooth Serial.

> **Status PSB II — 22 Desember 2026:** BM400, BM500 dan manuskrip jurnal selesai. SORE berada pada tahap prototipe.

## Tim

Kelompok 11 — Perancangan Sistem Biomedis II.

Program Studi Teknik Biomedis, Institut Teknologi Sumatera (ITERA).

| Nama | NIM | Peran |
|---|---|---|
| Muharrahmi | 123430058 | Ketua kelompok |
| Nadira Aulivia Az-Zahra | 123430071 | Anggota |
| Nahdia Shofi Rahayu | 123430100 | Anggota |

Dosen pembimbing: Nurul Maulidiyah, S.Si., M.Sc.

## Dokumentasi akhir PSB II — 22 Desember 2026

Lihat [dokumentasi final, gambar asli dan ringkasan pengujian](documentation/FINAL_PSB_II.md), [data daya BM500](data/pengamatan/daya_bm500.csv), serta [addendum pengujian](sore_test_addendum/README.md). BM400 dan BM500 selesai sebagai dokumen laporan terpisah; status validasi fisik tetap terbatas.

## Tampilan perangkat keras (hardware)

### Foto perangkat keras aktual

| Komponen elektronik | Integrasi rangkaian 1 | Integrasi rangkaian 2 |
|:---:|:---:|:---:|
| <img src="hardware/komponen_hardware.webp" width="260" alt="ESP32, MPU6050 dan modul motor getar"> | <img src="hardware/integrasi_hardware_01.webp" width="260" alt="Integrasi rangkaian"> | <img src="hardware/integrasi_hardware_02.webp" width="260" alt="Rangkaian breadboard"> |

Dokumentasi komponen dan integrasi rangkaian ESP32, MPU6050, modul motor getar, kabel jumper, dan breadboard.

### Prototipe wearable SORE

<p align="center">
  <img src="hardware/prototipe_wearable_clean.png" width="350" alt="Visualisasi wearable SORE">
</p>
<p align="center"><em>Visualisasi prototipe wearable SORE, tampak belakang.</em></p>

Visualisasi produk disunting menggunakan AI berdasarkan foto asli; bukan bukti pengujian fungsional. [Lihat foto prototipe aktual](hardware/prototipe_wearable.webp).

### Desain wearable SORE

| Tampilan desain 1 | Tampilan desain 2 |
|:---:|:---:|
| <img src="documentation/desain/wearable_01.jpeg" width="300" alt="Desain wearable 1"> | <img src="documentation/desain/wearable_02.jpeg" width="300" alt="Desain wearable 2"> |

Gambar desain wearable dari BM500, bukan foto rangkaian fisik terverifikasi.

### Diagram blok dan rancangan rangkaian

<img src="hardware/diagram_blok.png" width="650" alt="Diagram blok SORE">

<img src="documentation/desain/wokwi_awal.jpeg" width="350" alt="Rancangan awal Wokwi">

ESP32 membaca MPU6050 melalui I2C, mengolah orientasi, mengendalikan motor getar melalui driver, serta menyediakan komunikasi Wi-Fi dan Bluetooth. Skematik Wokwi merupakan rancangan awal, bukan skema as-built. Lihat [dokumentasi hardware](hardware/README.md) dan [desain 3D awal](documentation/desain/desain_3d_awal.jpeg).

## Antarmuka pemantauan dan kontrol

| Wi-Fi Web Dashboard | Serial Bluetooth Terminal |
|:---:|:---:|
| <img src="documentation/antarmuka/dashboard_monitoring.webp" width="280" alt="Dashboard Wi-Fi"> | <img src="documentation/antarmuka/bluetooth_belum_training.webp" width="280" alt="Terminal Bluetooth"> |

| Aspek | Wi-Fi Web Dashboard | Bluetooth Serial |
|---|---|---|
| Akses | Browser, jaringan SORE-Monitor, 192.168.4.1 | Aplikasi terminal SPP, SORE-Bluetooth |
| Tampilan | Kartu status dan tombol visual | Log teks dan perintah karakter |
| Pemantauan | Sudut, baseline, status, durasi dan peringatan | Sudut, baseline, jarak, durasi, peringatan dan status |
| Kalibrasi | Tombol simpan posisi tegak; firmware repositori juga menyediakan simpan bongkok | T untuk tegak, B untuk bongkok |
| Kontrol | Tombol mulai, berhenti dan reset | S, O, R, L, D |
| Kegunaan | Pemantauan visual sehari-hari | Kalibrasi manual dan pemeriksaan log teknis |

### Kontrol melalui Wi-Fi

<img src="documentation/antarmuka/dashboard_kontrol.webp" width="300" alt="Kontrol dashboard">

### Kalibrasi melalui UI Bluetooth

1. Hubungkan aplikasi Serial Bluetooth Terminal ke SORE-Bluetooth.
2. Pasang perangkat secara stabil, posisikan tubuh tegak, lalu kirim `T` untuk menyimpan baseline tegak. Ulangi pada posisi stabil bila diperlukan.
3. Posisikan tubuh membungkuk secara nyaman, lalu kirim `B` untuk menyimpan baseline bongkok.
4. Kirim `D` untuk memeriksa data baseline, kemudian `S` untuk memulai pemantauan.
5. Gunakan `O` untuk menghentikan sistem, `R` untuk mengulang training, dan `L` untuk mereset laporan.

Screenshot terminal menunjukkan kondisi BELUM TRAINING sebelum kalibrasi. Screenshot dashboard menunjukkan sensitivitas 10°, berbeda dari firmware repositori (15°). Cuplikan berasal dari sesi yang belum dipastikan sama dan bukan uji perbandingan latensi atau keberhasilan kalibrasi fisik.

## Fitur firmware dalam repositori

Deskripsi berikut mengacu pada kode dalam repositori saat ini, bukan klaim bahwa seluruh fitur telah tervalidasi pada prototipe.

- Menghitung estimasi sudut pitch (Y) dan roll (X) dari data **akselerometer** MPU6050.
- Menyimpan baseline posisi **tegak** dan **bongkok** melalui proses training manual.
- Mendeteksi postur menyimpang ketika **salah satu** deviasi pitch atau roll terhadap baseline tegak **lebih dari 15°** selama **3 detik terus-menerus**.
- Mengaktifkan motor getar setelah waktu tersebut, lalu mematikannya setelah deviasi kembali **≤ 8°** (histeresis).
- Menampilkan dashboard Wi-Fi dengan status, sudut, baseline, jumlah peringatan sejak reset, dan durasi postur menyimpang.
- Menyediakan kontrol via Bluetooth Serial dan Serial Monitor; mematikan motor saat pembacaan MPU6050 gagal berulang kali.

**Catatan:** Register giroskop juga dibaca tetapi *belum* digunakan untuk sensor fusion/filter komplementer. Perhitungan sudut saat ini berbasis akselerometer; estimasi sudut dapat dipengaruhi gerakan dinamis.

## Komponen dan koneksi

| Perangkat | Koneksi |
|---|---|
| MPU6050 VCC | ESP32 3V3 (sesuai modul yang digunakan) |
| MPU6050 GND | ESP32 GND |
| MPU6050 SDA | ESP32 GPIO 21 |
| MPU6050 SCL | ESP32 GPIO 22 |
| Input driver motor getar | ESP32 GPIO 25 |
| Catu daya motor | Menyesuaikan driver dan spesifikasi motor |

**Jangan sambungkan motor getar DC secara langsung ke GPIO ESP32.** Gunakan modul driver/transistor dan proteksi yang sesuai. Periksa skema pada `hardware/README.md`.

## Kompilasi dan penggunaan

1. Gunakan **ESP32 klasik yang mendukung Bluetooth Classic/SPP**, misalnya varian ESP32-WROOM-32, bukan ESP32-C3/S3 yang tidak mendukung `BluetoothSerial` Classic SPP dengan cara yang sama.
2. Instal **Arduino IDE** dan board support **esp32 by Espressif Systems**.
3. Buka `firmware/SORE_Smart_Posture_Reminder/SORE_Smart_Posture_Reminder.ino`.
4. **Ganti** nilai `apPassword = "GANTI_PASSWORD_AP_2026"` dengan sandi Wi-Fi lokal minimal 8 karakter milik kelompok sebelum upload. Jangan mengunggah sandi pribadi yang digunakan pada jaringan lain.
5. Pilih board dan port ESP32 yang benar. Jalankan **Verify** lalu **Upload** di Arduino IDE.
6. Buka Serial Monitor pada baud **115200**. Hubungkan HP ke Wi-Fi **SORE-Monitor** menggunakan sandi yang sudah diganti.
7. Buka **http://192.168.4.1** di browser.
8. Pada posisi tegak, tekan **Simpan Tegak**; pada posisi condong yang dipilih, tekan **Simpan Bongkok**; kemudian tekan **Mulai Sistem**.
9. Uji sudut terhadap alat referensi dan dokumentasikan hasilnya; jangan memakai contoh visual atau grafik simulasi sebagai data aktual.

### Kontrol Serial / Bluetooth

| Perintah | Fungsi |
|---|---|
| `T` | Simpan baseline tegak |
| `B` | Simpan baseline bongkok |
| `S` | Mulai pemantauan |
| `O` | Matikan pemantauan |
| `R` | Reset training |
| `L` | Reset laporan sejak perangkat menyala |
| `D` | Tampilkan status |

Bluetooth Classic dipublikasikan dengan nama **SORE-Bluetooth**. Dashboard diperbarui sekitar tiap 3 detik; interval tampilan ini **bukan** waktu respons motor.

## Rencana kalibrasi dan evaluasi

- Referensi yang **direncanakan**: digital inclinometer.
- Titik pengukuran: punggung bagian atas/torakal; orientasi pemasangan harus dibuat konsisten.
- Sudut referensi: **0°, 10°, 20°, 30°, 40°**.
- Pengulangan: **5 kali per sudut, per sumbu** (total direncanakan 50 pengukuran untuk pitch dan roll).
- Metrik: galat absolut, MAE, RMSE, standar deviasi error, uji respons getar, dan uji stabilitas.
- Target rancangan: galat maksimum ≤ 2°, standar deviasi error < 0,5°, pengembalian ke nol ±1°, respons motor ≤ 500 ms setelah syarat 3 detik terpenuhi, dan operasi tanpa gangguan selama 8 jam.

Target tersebut **belum dibuktikan** oleh kode atau dokumentasi ini. Lihat `calibration/prosedur_kalibrasi.md` dan `analysis/README.md` untuk prosedur dan analisis.

## Ringkasan simulasi kalibrasi dan lima responden

Data berikut merupakan **simulasi**, bukan pengukuran aktual lima orang. Baseline tegak dan bongkok merupakan contoh referensi kalibrasi pengguna, bukan hasil validasi akurasi sensor. Sensitivitas simulasi 10° berbeda dari firmware repositori (15°).

| ID simulasi | Baseline tegak (°) | Baseline bongkok (°) | Sampel tegak | Peringatan | Durasi (s) |
|---|---:|---:|---:|---:|---:|
| A | -14.59 | -13.62 | 4 | 18 | 84 |
| I | -16.25 | -14.80 | 5 | 12 | 54 |
| M | -12.80 | -11.25 | 4 | 15 | 66 |
| R | -18.40 | -16.75 | 6 | 9 | 36 |
| F | -15.70 | -14.20 | 3 | 20 | 96 |
| **Total** | — | — | — | **74** | **336** |

Sumber: [dataset simulasi](data/simulasi/responden.csv), [addendum pengujian](sore_test_addendum/responden.csv), dan [prosedur kalibrasi](calibration/prosedur_kalibrasi.md). Data aktual perlu dicatat terpisah pada [template kalibrasi](data/template_kalibrasi.csv). Jumlah peringatan dan durasi simulasi tidak membuktikan kinerja perangkat.

## Struktur repositori

```text
smart-posture-reminder/
├── README.md
├── hardware/
├── firmware/
│   └── SORE_Smart_Posture_Reminder/
│       └── SORE_Smart_Posture_Reminder.ino
├── calibration/
├── data/
│   └── template_kalibrasi.csv
├── analysis/
│   └── analisis_kalibrasi.py
├── dashboard/
├── documentation/
├── sore_test_addendum/
└── manuscript/
```

## Dokumentasi dan batasan validasi

**Tersedia:** firmware, dokumentasi hardware, prosedur kalibrasi, panduan dashboard, visual desain, transkripsi pengamatan, data simulasi terpisah, template pengukuran kosong dan skrip analisis. Tiga screenshot antarmuka terbaru disertakan; foto pengguna lainnya tetap terpisah untuk pemeriksaan izin publikasi. Belum ada data pengukuran aktual terverifikasi dalam paket ini. SORE adalah prototipe edukasi, bukan alat diagnosis medis.

## Dokumen dan publikasi

| Dokumen | Status |
|---|---|
| BM400 — Implementasi | Selesai |
| BM500 — Pengujian | Selesai |
| Manuskrip jurnal Electrician | Selesai |
| Dokumentasi GitHub | Tersedia |

Dokumen akhir dikumpulkan melalui mekanisme pengumpulan PSB II. Logbook bertanda tangan tidak dipublikasikan di repositori.


Target jurnal: [Electrician: Jurnal Rekayasa dan Teknologi Elektro](https://electrician.unila.ac.id/index.php/ojs/).  
Seluruh klaim hasil harus didasarkan pada pengujian yang benar-benar telah dilaksanakan.
