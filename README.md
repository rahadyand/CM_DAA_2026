# CM DAA 2026

Repositori laporan, kode program, dan bukti eksekusi tugas CM mata kuliah **Desain & Analisis Algoritma** semester 3, meliputi implementasi Interpolation Search (Soal 1b) dan perbandingan algoritma penyelesaian 0/1 Knapsack (Soal 4).

| Identitas | Keterangan |
| --- | --- |
| Nama | Rahadyan Hafiz Arkana |
| NIM | L0125130 |
| Semester | 3 |
| Mata kuliah | Desain & Analisis Algoritma |

## Struktur repositori

| Berkas/direktori | Keterangan |
| --- | --- |
| [CM_DAA_L0125130_Rahadyan_Hafiz_Arkana.pdf](CM_DAA_L0125130_Rahadyan_Hafiz_Arkana.pdf) | Laporan tugas CM dalam format PDF |
| [CM_DAA_L0125130_Rahadyan_Hafiz_Arkana.docx](CM_DAA_L0125130_Rahadyan_Hafiz_Arkana.docx) | Dokumen laporan dalam format Word |
| [soal1b_interpolation.py](soal1b_interpolation.py) | Implementasi dan pengujian Interpolation Search |
| [soal4_backtracking.py](soal4_backtracking.py) | Penyelesaian 0/1 Knapsack dengan Backtracking serta pembandingan Greedy dan Dynamic Programming |
| [Dataset/dataset_10.csv](Dataset/dataset_10.csv) | Dataset simulasi 10 paket bantuan |
| [team_source/](team_source/) | Solver Greedy, Dynamic Programming, dan modul verifikasi dari final project |
| [hasil_eksekusi_soal1b.txt](hasil_eksekusi_soal1b.txt) | Bukti hasil pengujian Soal 1b |
| [hasil_eksekusi_soal4.txt](hasil_eksekusi_soal4.txt) | Bukti hasil eksekusi Soal 4 |

## Cara menjalankan

Gunakan Python 3.10 atau lebih baru. Program telah diuji dengan Python 3.10.10 dan tidak memerlukan pustaka pihak ketiga.

Clone repositori dan masuk ke direktori proyek:

```powershell
git clone https://github.com/rahadyand/CM_DAA_2026.git
cd CM_DAA_2026
```

### Soal 1b — Interpolation Search

```powershell
python -B soal1b_interpolation.py
```

Program mencari nilai pada array terurut menggunakan perkiraan posisi berdasarkan nilai elemen. Indeks dimulai dari 0 dan hasil `-1` menunjukkan bahwa nilai tidak ditemukan.

| Kasus | Nilai yang dicari | Hasil indeks |
| --- | ---: | ---: |
| Array P | 19 | 1 |
| Array Q | 11 | 6 |
| Array P | 20 | -1 |

Seluruh **8 kasus pengujian** berhasil (PASS), termasuk array kosong, satu elemen, elemen seragam, dan nilai di luar rentang.

Bukti lengkap: [hasil_eksekusi_soal1b.txt](hasil_eksekusi_soal1b.txt).

### Soal 4 — Backtracking dan 0/1 Knapsack

```powershell
python -B soal4_backtracking.py
```

Program menggunakan lima paket pertama (P001–P005) dari dataset simulasi skenario S1 dengan kapasitas maksimum **28 kg**. Tujuannya adalah memaksimalkan total skor prioritas tanpa melebihi kapasitas.

Hasil perbandingan:

| Algoritma | Paket terpilih | Berat | Skor prioritas | Sisa kapasitas |
| --- | --- | ---: | ---: | ---: |
| Backtracking | P002, P004, P005 | 25 kg | 860 | 3 kg |
| Greedy | P002, P004, P005 | 25 kg | 860 | 3 kg |
| Dynamic Programming | P002, P004, P005 | 25 kg | 860 | 3 kg |

Ketiga algoritma memperoleh hasil yang sama pada instansi ini. Backtracking dan Dynamic Programming menghasilkan skor optimum 860; hasil Greedy juga optimum untuk instansi ini, tetapi tidak dijamin optimum untuk semua instansi 0/1 Knapsack.

Ringkasan pengukuran:

- **Backtracking:** 51 simpul dikunjungi, 8 simpul dipangkas, dan 18 daun layak.
- **Greedy:** 8 perbandingan rasio, 5 pemeriksaan kapasitas, dan 3 paket dipilih.
- **Dynamic Programming:** 174 sel tabel, 140 sel diperbarui, dan 5 langkah rekonstruksi.

Bukti lengkap: [hasil_eksekusi_soal4.txt](hasil_eksekusi_soal4.txt).

## Catatan

- Dataset dan solver dari final project disalin tanpa perubahan.
- Skrip CM dikembangkan dengan bantuan AI.
- Program Soal 4 memverifikasi kelayakan solusi serta memastikan berkas solver asli tidak berubah selama eksekusi.
