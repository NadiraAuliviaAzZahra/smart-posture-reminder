# Data SORE

- `pengamatan/`: transkripsi tabel pengamatan dari BM500_Nadira_2.3.2_Lengkap.docx, bukan log mentah atau pengukuran simultan. Identitas pengguna dan versi firmware belum dikonfirmasi.
- `simulasi/responden.csv`: lima baris dari tabel simulasi kalibrasi dan pembacaan sudut pada dokumen yang sama. Bukan data lima peserta aktual. Sensitivitas 10° tidak sama dengan ambang firmware repositori 15°.
- `aktual/` dan `template_kalibrasi.csv`: template kosong untuk pengukuran terverifikasi; kosong bukan nol. Isi hanya dengan bukti pengujian. Untuk kalibrasi sensor, gunakan sudut referensi independen.

Sudut menggunakan derajat, durasi detik kecuali jika satuan asli ditulis pada tabel pengamatan. CSV numerik menggunakan titik desimal. Selisih terhadap baseline bukan galat sensor. Tidak ada data SUS, latensi terverifikasi, atau daya yang ditambahkan. Jangan menggabungkan simulasi dengan data aktual.
