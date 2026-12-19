# Prosedur kalibrasi pengguna

1. Pasang SORE dengan orientasi sensor yang tetap dan nyalakan perangkat.
2. Hubungkan Wi-Fi SORE-Monitor dan buka http://192.168.4.1, atau hubungkan Bluetooth SORE-Bluetooth. Serial Monitor juga dapat digunakan.
3. Reset training (R) bila memulai kalibrasi baru; tindakan ini menghapus referensi sebelumnya.
4. Pertahankan posisi tegak yang nyaman. Gunakan perintah T atau fungsi simpan tegak pada dashboard. Setiap perintah yang berhasil menambah satu sampel pitch dan roll; ulangi bila perlu dalam posisi stabil.
5. Pertahankan posisi membungkuk yang nyaman, tanpa memaksakan tubuh. Gunakan B atau fungsi simpan bongkok. Ulangi bila perlu.
6. Periksa status dan baseline melalui dashboard atau D. Kedua posisi harus tersimpan sebelum sistem dapat dimulai.
7. Gunakan S atau fungsi mulai sistem. Uji perubahan postur secara perlahan dan kembali ke posisi tegak.
8. Gunakan O untuk menghentikan pemantauan. Kalibrasi ulang setelah orientasi pemasangan berubah atau perangkat dinyalakan ulang (baseline disimpan dalam variabel RAM pada firmware ini).

Jumlah pengulangan kalibrasi pengguna tidak ditetapkan oleh firmware; catat jumlah sampel aktual. Kalibrasi ulang menghentikan pemantauan. Jangan menyamakan kalibrasi pengguna dengan validasi akurasi sensor.

| Perintah | Fungsi |
|---|---|
| T | Simpan tegak |
| B | Simpan bongkok |
| S | Mulai sistem |
| O | Matikan sistem |
| R | Reset training |
| L | Reset laporan |
| D | Tampilkan data |
