# Hardware SORE

Smart Posture Reminder menggunakan ESP32 untuk membaca MPU6050 melalui I2C dan mengendalikan peringatan motor getar. Data pemantauan tersedia melalui Wi-Fi lokal dan Bluetooth Serial.

## Diagram blok

![Diagram blok SORE](diagram_blok.png)

## Komponen

| Komponen | Fungsi | Status dokumentasi |
|---|---|---|
| ESP32 | Pemrosesan dan komunikasi | Komponen utama |
| MPU6050 | Sensor inersial | Komponen utama |
| Motor getar | Umpan balik fisik | Komponen utama |
| Baterai | Sumber daya | Rancangan; spesifikasi akhir belum dikonfirmasi |
| TP4056 | Pengisian baterai | Rancangan |
| MT3608 | Konverter penaik tegangan | Rancangan |
| Sakelar | Kendali daya | Rancangan |

## Konfigurasi pin

| Sinyal | ESP32 | Keterangan |
|---|---|---|
| SDA | GPIO 21 | MPU6050, I2C 0x68 |
| SCL | GPIO 22 | MPU6050, I2C 0x68 |
| Kendali motor | GPIO 25 | Sinyal kendali driver |

Tabel juga tersedia dalam `konfigurasi_pin.csv`.

## Rancangan awal

![skematik_rancangan_awal](skematik_rancangan_awal.png)

![wokwi_rancangan_awal](wokwi_rancangan_awal.jpeg)

Gambar rancangan awal berasal dari Progress Report PSB II, slide 3. Gambar bukan bukti pengukuran atau skema as-built yang telah diverifikasi. Jangan menggunakan gambar tersebut sebagai petunjuk perakitan langsung. Diagram blok berasal dari draf manuskrip bagian 3.1.

## Pemeriksaan sebelum finalisasi

- Konfirmasi tipe board ESP32, tegangan suplai sensor, dan koneksi ground aktual.
- Konfirmasi jenis motor, driver, proteksi, dan kebutuhan arus. Jangan menyuplai motor langsung dari GPIO.
- Verifikasi jenis baterai, kompatibilitas pengisi daya, proteksi baterai, dan tegangan keluaran konverter sebelum penyambungan.
- Cocokkan skema dengan rangkaian fisik dan firmware terakhir.
- Tambahkan foto rangkaian aktual bila tersedia; foto wearable akan ditempatkan pada folder documentation.

Dasar dokumentasi: BM400 bagian 2.2, Progress Report PSB II slide 3 dan 9, serta draf manuskrip bagian 3.1–3.2. Status: draf dokumentasi teknis, belum merupakan validasi perangkat keras.
