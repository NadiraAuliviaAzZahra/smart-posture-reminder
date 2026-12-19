# Panduan Web Dashboard

1. Nyalakan perangkat dengan firmware yang sudah dikonfigurasi.
2. Hubungkan ponsel ke Wi-Fi `SORE-Monitor`. Gunakan kata sandi yang ditetapkan pada firmware; ubah placeholder sebelum penggunaan.
3. Buka `http://192.168.4.1` pada browser. Tetap terhubung meskipun jaringan lokal tidak menyediakan internet.
4. Ambil sampel posisi tegak dengan **Simpan Tegak**, kemudian posisi bongkok dengan **Simpan Bongkok**. Ikuti panduan pada folder calibration.
5. Tekan **Mulai Sistem** dan amati status, sudut, baseline, durasi, jumlah peringatan dan status motor.
6. Tekan **Matikan Sistem** untuk menghentikan pemantauan. **Reset Laporan** menghapus rekap; **Reset Training** mengatur ulang kalibrasi. Simpan catatan yang diperlukan sebelum reset.

Firmware meminta status setiap 3 detik. Ini interval polling, bukan hasil pengukuran latensi. Jika koneksi gagal, periksa jaringan Wi-Fi dan alamat IP. Jangan membuka akses server lokal ke internet.
