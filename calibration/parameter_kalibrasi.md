# Parameter firmware GitHub

Untuk setiap posisi, baseline X dan Y dihitung dari jumlah sudut sampel dibagi jumlah sampel yang berhasil disimpan.

- dPitch = abs(angleY - baselineTegakY)
- dRoll = abs(angleX - baselineTegakX)
- dTegak = max(dPitch, dRoll)
- dBongkok = max(abs(angleY - baselineBongkokY), abs(angleX - baselineBongkokX))

| Parameter | Nilai |
|---|---|
| Ambang deviasi | > 15 derajat |
| Durasi pemicu | >= 3000 ms |
| Pemulihan setelah motor aktif | <= 8 derajat |
| Baseline minimum | Satu sampel berhasil per posisi |

Jarak ke baseline bongkok dihitung untuk monitoring, bukan sebagai pemicu motor pada versi ini. Jika deviasi turun ke <=15 derajat sebelum 3 detik, timer direset. Setelah motor aktif, motor tetap aktif hingga deviasi <=8 derajat atau pemantauan dihentikan/reset (kegagalan sensor juga mematikan motor). Peringatan dihitung sekali per episode. Sudut berasal dari akselerometer, bukan sensor fusion.
