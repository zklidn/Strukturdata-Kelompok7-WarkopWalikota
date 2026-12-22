# Strukdat-Kelompok7-WarkopWalikota

Proyek Akhir Kelompok Mata Kuliah **Struktur Data (Python)** — Sistem Kasir & Manajemen Antrean Dapur **Warkop Walikota** berbasis CLI tanpa `import`, tanpa struktur data instan (`dict`/`set`/`list.pop(0)`), dan tanpa fungsi sorting bawaan (`.sort()`/`sorted()`).

## Spesifikasi Kelompok 7
- **Modul 1 (Katalog Menu):** Circular Singly Linked List (`next` node terakhir kembali ke `head`), wajib menghitung jumlah node aktif (`count_nodes()`) & mencari menu termahal.
- **Modul 2 (Antrean Dapur):** Priority Queue — pesanan yang seluruh itemnya kategori **Makanan** diproses setelah pesanan **Minuman** selesai.
- **Modul 3 (Undo & Riwayat Struk):** Stack Manual (`push`/`pop`) & Doubly Linked List (`prev`/`next` navigasi maju-mundur).
- **Modul 4 (Sorting & Laporan):** **Bubble Sort** (menu urut Nama Z–A) + **Selection Sort** (laporan Omzet Terbesar saat `TUTUP KASIR` ke `laporan_warkop_walikota.txt`).

## Tabel Pembagian Tugas (Tim 3 Anggota)

| Nama Anggota | Modul yang Dipegang | Prefix Class/Method | Tanggung Jawab |
| :--- | :--- | :--- | :--- |
| Zulfikar | Modul 1 + Modul 3A | `Zulfikar` / `zulfikar_` | Circular Singly Linked List Menu, `count_nodes()`, cari menu termahal, & Stack Undo item |
| Nazlah | Modul 2 + Modul 3B | `Nazlah` / `nazlah_` | Queue Dapur (All-Makanan setelah Minuman selesai) & DLL Riwayat Struk |
| Siti | Modul 4 | `Siti` / `siti_` | Bubble Sort (Nama Z–A) + Selection Sort (Omzet Terbesar) + File I/O `laporan_warkop_walikota.txt` |

## Cara Menjalankan
1. Buka terminal di folder proyek.
2. Jalankan perintah:
   ```bash
   python main.py

