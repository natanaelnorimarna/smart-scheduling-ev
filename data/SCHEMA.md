# Skema berkas data

## Jadwal skenario

Kedua berkas `jadwal_skenario_*.csv` memiliki satu baris untuk setiap kunjungan kendaraan.

| Kolom | Arti | Satuan |
|---|---|---|
| `kunjungan`, `mobil`, `sesi` | ID kunjungan, ID kendaraan, dan sesi pengisian | – |
| `kelas` | Kelas kendaraan | – |
| `tiba_jam` | Waktu tiba dalam jam desimal | jam |
| `a`, `d` | Slot pertama tersedia dan slot terakhir tersedia | slot |
| `e_kWh` | Kebutuhan energi baterai | kWh |
| `bobot` | Bobot prioritas per kWh energi tertunda | – |
| `charger` | Nomor charger hasil pascaoptimasi | – |
| `S`, `F` | Slot awal dan akhir blok pengisian rapi | slot |
| `mulai_jam`, `selesai_jam` | Awal dan akhir blok pengisian | jam |
| `E_diterima` | Energi yang diterima | kWh |
| `biaya_energi`, `penalti` | Biaya energi sisi jaringan dan biaya tunggu berbobot | Rp |
| `tunda_slot`, `tunda_min`, `tunda_lebih` | Tunda rata-rata tertimbang energi, batas minimumnya, dan selisihnya | slot |

## Sensitivitas Skenario 2

Setiap baris pada `sensitivitas_skenario_2.csv` adalah satu kasus uji. `pmax_dikunci` menyatakan apakah batas daya dipertahankan pada nilai baseline. Nilai kosong pada metrik hasil menunjukkan kasus tidak layak atau tidak menghasilkan solusi yang dapat dilaporkan. Biaya dinyatakan dalam Rp, daya dalam kW, waktu dalam detik, dan tunda dalam slot.

## Variabel keputusan

`variabel_keputusan_skenario_*.csv` memuat satu baris untuk setiap pasangan kunjungan–slot dalam jendela kunjungan, termasuk pasangan bernilai nol.

| Kolom | Arti | Satuan |
|---|---|---|
| `kunjungan`, `mobil`, `kelas`, `sesi` | Identitas kunjungan | – |
| `t`, `pukul` | Slot dan waktu awal slot | slot, jam:menit |
| `p_kW` | Daya pengisian `p_it` | kW |
| `z` | Status terhubung `z_it` | 0 atau 1 |
| `s` | Penanda awal blok terhubung `s_it` | 0 atau 1 |

Baris `z = 1` dan `p_kW = 0` dapat terjadi karena model mengizinkan kendaraan tetap terhubung tanpa menerima daya pada slot tersebut. Jadwal rapi pada berkas jadwal memangkas slot tanpa daya di awal atau akhir blok tanpa mengubah nilai tujuan.
