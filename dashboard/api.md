# Antarmuka HTTP lokal

Base URL: `http://192.168.4.1`. Rute berikut terdaftar pada firmware tahap 2.

| Rute | Fungsi |
|---|---|
| `/` | HTML dashboard |
| `/status` | JSON status |
| `/train-tegak` | Simpan sampel tegak |
| `/train-bongkok` | Simpan sampel bongkok |
| `/start` | Aktifkan sistem |
| `/off` | Nonaktifkan sistem |
| `/reset-report` | Reset laporan |
| `/reset-training` | Reset kalibrasi |

Dashboard memakai GET melalui fetch. Field JSON: `postureStatus`, `dailyWarningCount`, `totalBadMinutes`, `jumlahTegak`, `jumlahBongkok`, `angleY`, `angleX`, `baselineTegakX`, `baselineTegakY`, `baselineBongkokY`, `jarakPitch`, `jarakRoll`, `jarakKeTegak`, `jarakKeBongkok`, `currentBendDuration`, `vibrationStatus`, `systemActive`, `statusColor`, `statusBg`, `statusIcon`. Sudut dalam derajat, durasi episode dalam detik, total durasi dalam menit. Sebagian nilai numerik dikirim sebagai string. Dokumentasi berdasarkan pembacaan kode, bukan uji endpoint langsung.
