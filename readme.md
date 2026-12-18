# Belajar Algoritma: Divide and Conquer & Dynamic Programming (Kelompok 2)

Halo! 👋 Repository ini berisi kode Python sederhana dari **Kelompok 2** yang dibuat untuk membandingkan performa beberapa algoritma populer: **Divide and Conquer** (Sorting) dan **Dynamic Programming** (Fibonacci).

Cocok banget buat kamu yang lagi belajar struktur data dan algoritma, karena di sini kita bisa lihat langsung perbedaan kecepatan eksekusi dan jumlah proses yang terjadi!

## 📂 Isi File

Di dalam repo ini ada dua file utama yang bisa langsung kamu jalankan:

1. **`main.py` (Divide and Conquer)**
   Berisi implementasi dan perbandingan dua algoritma pengurutan data (sorting):
   - **Merge Sort**: Memecah array jadi dua bagian terus-menerus sampai sisa 1 elemen, lalu digabungkan kembali secara berurutan.
   - **Quick Sort**: Memilih nilai tengah sebagai *pivot*, lalu memisahkan angka yang lebih kecil, sama dengan, dan lebih besar dari pivot.
   - *Apa yang dites?* Mengurutkan data acak mulai dari ukuran `10`, `100`, `1.000`, sampai `10.000` angka.

2. **`dinamic.py` (Dynamic Programming)**
   Berisi perbandingan 3 cara mencari deret angka Fibonacci:
   - **Rekursi Biasa**: Cara paling standar tapi paling lambat karena menghitung ulang angka yang sama berkali-kali.
   - **Memoization (Top-Down)**: Rekursi yang "pintar" karena hasil perhitungan sebelumnya disimpan di dictionary (`memo`), jadi nggak perlu hitung ulang.
   - **Tabulation (Bottom-Up)**: Menggunakan perulangan (`for` loop) dan array untuk membangun hasil dari bawah ke atas.
   - *Apa yang dites?* Menghitung Fibonacci ke-`10`, `20`, `30`, dan `35`.

## 🚀 Cara Menjalankan

Pastikan kamu sudah menginstal **Python 3** di komputermu. Tidak perlu install library tambahan karena semuanya pakai bawaan Python (`time`, `sys`, `random`).

1. Buka terminal atau command prompt di folder ini.
2. Jalankan perintah berikut sesuai file yang mau dites:

```bash
# Untuk menjalankan tes Divide and Conquer (Sorting)
python main.py

# Untuk menjalankan tes Dynamic Programming (Fibonacci)
python dinamic.py
```

## 📊 Apa yang Bakal Keluar?

Saat dijalankan, terminal akan menampilkan tabel perbandingan waktu (dalam milidetik / `ms`):
- Di `main.py`, kamu bisa lihat berapa kali data dipecah (*splits*) dan memastikan apakah hasil Merge Sort dan Quick Sort sama. Ada juga contoh pengurutan data kecil di bagian bawahnya.
- Di `dinamic.py`, kamu bakal kaget lihat bedanya jumlah pemanggilan fungsi (*calls*) antara rekursi biasa dengan memoization/tabulation saat `n = 35`!

---
*Catatan: `sys.setrecursionlimit(20000)` ditambahkan di kedua file supaya Python nggak gampang kena error limit rekursi saat mengolah data yang cukup besar.*