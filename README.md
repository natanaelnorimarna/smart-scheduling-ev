# Smart Scheduling Pengisian Daya Taksi Listrik

Repositori pendamping capstone MAT2331 Pemrograman Riset Operasi. Repositori ini menyediakan lampiran untuk laporan *Penjadwalan Pengisian Daya Taksi Listrik dengan Prioritas Kelas Kendaraan Menggunakan Mixed-Integer Linear Programming*.

Model menyusun jadwal pengisian daya untuk armada taksi listrik pada satu pool dengan pendekatan Mixed-Integer Linear Programming (MILP). Prioritas kelas kendaraan dimasukkan sebagai bobot per kWh energi yang tertunda pada komponen biaya tunggu.

## Isi repositori

Berkas di repositori | Keterangan |
|---|---|
| `notebooks/Notebook_Smart_Scheduling_EV_Revisi.ipynb` | Kode Python. |
| `data/jadwal_skenario_1.csv` | Data serta jadwal lengkap setiap kunjungan pada Skenario 1. |
| `data/jadwal_skenario_2.csv` | Data serta jadwal lengkap setiap kunjungan pada Skenario 2. |
| `data/sensitivitas_skenario_2.csv` | Hasil uji sensitivitas, termasuk baseline. |
| `raw_outputs/` | Log mentah HiGHS dan ringkasan keluaran. |
| `data/variabel_keputusan_skenario_1.csv` | Nilai `p_it`, `z_it`, dan `s_it` untuk seluruh pasangan kunjungan–slot Skenario 1, termasuk baris nol. |
| `data/variabel_keputusan_skenario_2.csv` | Nilai `p_it`, `z_it`, dan `s_it` untuk seluruh pasangan kunjungan–slot Skenario 2, termasuk baris nol. |

Selain CSV agar tabel dapat dibaca langsung di GitHub, `outputs/Hasil_Skenario1_Skenario2.xlsx` memuat workbook lengkap hasil ekspor notebook.

## Struktur

```text
notebooks/     notebook sumber
data/          tabel CSV dan penjelasan kolom
raw_outputs/   log solver dan ringkasan keluaran
outputs/       workbook Excel lengkap
scripts/       skrip pembentukan ulang artefak GitHub
```

## Reproduksi

Gunakan Python 3.10 atau lebih baru.

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
jupyter notebook notebooks/Notebook_Smart_Scheduling_EV_Revisi.ipynb
```

Jalankan sel notebook dari awal hingga akhir. Notebook menulis workbook, grafik, cache, log HiGHS, dan ringkasan keluaran ke direktori `hasil_notebook/`. Nilai hasil yang diarsipkan di repositori berasal dari satu kali jalan notebook yang sama. Untuk membangun ulang CSV dan menyalin keluaran ke struktur repositori ini setelah notebook dijalankan, gunakan:

```bash
python scripts/prepare_github_artifacts.py
```

Catatan: bagian verifikasi model berindeks untuk Skenario 2 memiliki batas waktu 255 detik dan secara bawaan tidak dijalankan ulang (`JALANKAN_BERINDEKS_S2 = False`); notebook memuat cache hasilnya.

## Membaca data

Definisi kolom dan satuan tersedia di [data/SCHEMA.md](data/SCHEMA.md). Waktu pada kolom `pukul` adalah awal slot 30 menit. Pada tabel variabel keputusan, pukul `00.00`–`02.30` berarti hari berikutnya dalam horizon 03.00–03.00.

`Pmax` adalah konstruksi model yang dihitung dari data kunjungan, bukan batas kontrak daya aktual. Asumsi rinci, formulasi, dan interpretasi hasil dibahas dalam laporan.

## Dependensi

Lihat [requirements.txt](requirements.txt). Solver utama adalah HiGHS melalui `scipy.optimize.milp`; CBC dan SCIP melalui OR-Tools dipakai hanya untuk verifikasi pembanding.
