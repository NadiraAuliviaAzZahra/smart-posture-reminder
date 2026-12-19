# SORE — Addendum data pengujian

Sumber: SORE_Data_Pengujian.xlsx. Paket ini melengkapi, bukan menggantikan, [data sebelumnya](../data/README.md). BM400, BM500 dan manuskrip masih dalam penyempurnaan.

## Isi dan status

- `pitch.csv` dan `pitch_ulangan.csv`: rekonstruksi lima sudut dan lima ulangan per sudut; bukan log mentah.
- `roll.csv` dan `roll_ulangan.csv`: simulasi, bukan eksperimen aktual.
- `responden.csv`: pelengkap [simulasi lama](../data/simulasi/responden.csv), dengan status motor simulasi dan durasi menit/detik. ID sintetis SIM-01 sampai SIM-05 mengikuti urutan baris sumber, bukan identitas peserta. Jangan menggabungkan kedua tabel sebagai sepuluh peserta.
- `screenshot.csv`: transkripsi tambahan, belum diverifikasi ulang; bandingkan dengan [transkripsi lama](../data/pengamatan/screenshot.csv). Sudut terminal lama −11,33° dan tambahan −11,41° tidak direkonsiliasi tanpa bukti asli. Waktu/sesi tidak dipastikan sama; jangan menganggap jumlah peringatan dan durasi berasal dari pengamatan simultan.
- `fungsional.csv`: pelengkap [pengamatan fungsi lama](../data/pengamatan/fungsi.csv), bukan pengujian fisik baru.

## Evaluasi galat

Galat = pembacaan − referensi; MAE = rata-rata galat absolut; RMSE = akar rata-rata kuadrat galat; SD dihitung dari galat bertanda (populasi: pembagi n; sampel: n−1). Evaluasi utama menggunakan lima rata-rata sudut, pembanding menggunakan 25 pembacaan. Semua metrik dalam derajat.

| Dataset | n | MAE | RMSE | SD populasi | SD sampel | Maksimum absolut |
|---|---:|---:|---:|---:|---:|---:|
| pitch | 5 | 0.8600 | 0.9623 | 0.4317 | 0.4827 | 1.50 |
| roll | 5 | 0.7480 | 0.8390 | 0.3800 | 0.4249 | 1.20 |
| pitch_ulangan | 25 | 0.8600 | 0.9644 | 0.4363 | 0.4453 | 1.60 |
| roll_ulangan | 25 | 0.7480 | 0.8412 | 0.3848 | 0.3928 | 1.30 |

Target maksimum 2° terpenuhi secara numerik pada dataset ini saja, bukan bukti akurasi sensor fisik. Simulasi lima responden mencatat 74 peringatan dan 336 detik; status motor OFF/ON adalah simulasi. Sensitivitas 10° pada data tidak mewakili ambang firmware repositori 15°. Versi firmware saat screenshot belum diketahui. Akurasi klasifikasi, latensi, getaran fisik, SUS dan daya belum terverifikasi. Validasi dengan pengukuran independen dan log asli sebelum publikasi.
