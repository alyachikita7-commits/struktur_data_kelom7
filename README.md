# Sistem Manajemen Penanggulangan Bencana dan Distribusi Bantuan

Proyek Ujian Akhir Semester (UAS) mata kuliah **Struktur Data (PIF251315)**, Program Studi Teknik Informatika, Fakultas Sains dan Teknologi, UIN Sultan Syarif Kasim Riau, Tahun Akademik 2025/2026.

**Kelompok 7 — Kasus 7**

---

## 1. Deskripsi Proyek

Sistem Manajemen Penanggulangan Bencana dan Distribusi Bantuan merupakan aplikasi berbasis Command Line Interface (CLI) yang dikembangkan menggunakan bahasa pemrograman Python dengan pendekatan Object-Oriented Programming (OOP).

Aplikasi ini dirancang untuk membantu pengelolaan data dan proses distribusi bantuan dalam situasi bencana, mulai dari pendataan penerima bantuan, pengelolaan persediaan bantuan, pengaturan antrean, pencatatan distribusi, hingga pengelolaan posko dan relawan.

Proyek ini mengimplementasikan berbagai struktur data yang dibuat secara mandiri tanpa menggunakan struktur data bawaan Python seperti `dict`, `set`, `collections`, `heapq`, dan `bisect` sebagai pengganti implementasi struktur data inti.

Seluruh data yang digunakan merupakan data simulasi dan tidak menggunakan data pribadi masyarakat yang sebenarnya.

## 2. Tujuan Pengembangan

Pengembangan aplikasi ini bertujuan untuk:

- Mengimplementasikan berbagai konsep struktur data dalam permasalahan nyata.
- Mengelola data penerima dan bantuan secara terorganisasi.
- Menerapkan algoritma pencarian dan pengelolaan data.
- Memahami penggunaan struktur data dalam proses distribusi bantuan.
- Menganalisis kompleksitas algoritma berdasarkan notasi Big-O.
- Mengukur dan membandingkan kinerja operasi pada berbagai ukuran data.

## 3. Fitur Utama Aplikasi

Aplikasi memiliki beberapa fitur utama yang dikelompokkan berdasarkan kebutuhan pengguna.

### A. Layanan Petugas

1. **Data Penerima**
   - Menampilkan seluruh data penerima bantuan.
   - Menampilkan data berdasarkan urutan ID.
   - Menambahkan data penerima.
   - Mencari penerima berdasarkan ID.
   - Mengubah informasi penerima.
   - Menghapus data penerima.

2. **Data Bantuan**
   - Menampilkan seluruh data bantuan.
   - Menambahkan jenis bantuan.
   - Mencari bantuan berdasarkan ID.
   - Mengubah jumlah bantuan.
   - Menghapus data bantuan.

3. **Antrean Penerima**
   - Mendaftarkan penerima ke dalam antrean.
   - Melayani penerima berdasarkan urutan antrean.
   - Melihat penerima pada posisi terdepan.
   - Menampilkan seluruh antrean.

4. **Distribusi Bantuan**
   - Mencatat distribusi bantuan.
   - Menandai distribusi sebagai selesai.
   - Membatalkan distribusi.
   - Mengoreksi aksi terakhir menggunakan fitur Undo.
   - Mencari distribusi berdasarkan ID.
   - Menampilkan riwayat distribusi per penerima.
   - Menampilkan riwayat distribusi dan tumpukan aksi.

5. **Posko dan Relawan**
   - Menampilkan jaringan antarposko.
   - Melakukan penelusuran menggunakan BFS dan DFS.
   - Memeriksa keterhubungan dua posko.
   - Menambahkan posko baru.
   - Menambahkan jalur antarposko.
   - Menampilkan relawan berdasarkan posko.
   - Menambahkan relawan.

### B. Menu Admin

Menu Admin menyediakan fitur untuk demonstrasi dan evaluasi implementasi struktur data, meliputi:

1. **Peragaan Struktur Data**
   - Menampilkan traversal BST (Preorder, Inorder, dan Postorder).
   - Menampilkan bentuk pohon BST.
   - Menampilkan informasi jumlah simpul dan tinggi pohon.
   - Menampilkan informasi Hash Table, termasuk load factor, tabrakan, dan resizing.
   - Menampilkan isi Hash Table.
   - Memperagakan proses collision dan resizing.
   - Memperagakan variasi graph berarah, tidak berarah, berbobot, dan tidak berbobot.

2. **Pengukuran Kinerja dan Analisis Kompleksitas**
   - Mengukur waktu operasi struktur data.
   - Membandingkan hasil pengukuran dengan teori Big-O.
   - Menghasilkan file CSV dan grafik pengukuran.

3. **Pengujian Otomatis**
   - Menguji implementasi struktur data.
   - Menguji fitur aplikasi dan validasi input.

4. **Muat Ulang Data Uji**
   - Memuat ulang data simulasi dengan ukuran 100, 1.000, atau 10.000 record.

## 4. Implementasi Struktur Data

Berikut merupakan struktur data yang diimplementasikan dalam aplikasi:

| Struktur Data | Implementasi dan Kegunaan |
|---|---|
| Array Dinamis | Menyimpan data penerima, bantuan, dan relawan dengan kapasitas yang dapat bertambah otomatis. |
| Linked List | Menyimpan riwayat distribusi bantuan. |
| Stack | Mengelola riwayat aksi untuk mendukung fitur Undo dengan prinsip LIFO (Last In, First Out). |
| Queue | Mengelola antrean penerima bantuan menggunakan prinsip FIFO (First In, First Out). |
| Binary Search Tree (BST) | Mengelola dan mencari data penerima berdasarkan ID serta menyediakan traversal Preorder, Inorder, dan Postorder. |
| Hash Table | Mengelola pencarian data bantuan berdasarkan ID menggunakan metode Chaining, Load Factor, dan Resizing. |
| Graph | Merepresentasikan hubungan antarposko menggunakan Adjacency List serta mendukung algoritma BFS dan DFS. |

**Implementasi Graph:**

Graph utama aplikasi menggunakan graph tidak berarah dan berbobot. Setiap simpul merepresentasikan posko, sedangkan sisi merepresentasikan jalur antarposko dengan bobot berupa jarak dalam kilometer.

Variasi graph lainnya, yaitu berarah, tidak berarah, berbobot, dan tidak berbobot, juga diperagakan melalui fitur demonstrasi.

## 5. Alur Kerja Sistem

Secara umum, alur kerja aplikasi adalah sebagai berikut:

1. Program dijalankan melalui `main.py`.
2. Sistem memuat data simulasi awal.
3. Pengguna memilih menu Layanan Petugas atau Admin.
4. Petugas dapat mengelola data penerima dan bantuan.
5. Penerima yang membutuhkan bantuan dapat dimasukkan ke dalam antrean.
6. Proses distribusi dicatat dan disimpan sebagai riwayat.
7. Setiap aksi distribusi dapat dikoreksi menggunakan fitur Undo.
8. Pengelolaan posko dan relawan dilakukan melalui representasi Graph.
9. Admin dapat melakukan demonstrasi struktur data, pengujian otomatis, dan pengukuran kinerja.

## 6. Struktur Folder Proyek

Berikut merupakan susunan direktori proyek:

```text
struktur_data_kelom7/
│
├── alat/
│   ├── pembuat dan pemuat data
│   └── alat pendukung lainnya
│
├── data_uji/
│   └── data simulasi dalam format CSV
│
├── demo/
│   ├── demo_1_linear.py
│   ├── demo_2_bst.py
│   ├── demo_3_hash_table.py
│   ├── demo_4_graph.py
│   └── demo_5_fitur.py
│
├── entitas/
│   └── kelas objek penerima, bantuan,
│       distribusi, posko, dan relawan
│
├── fitur/
│   └── implementasi logika fitur aplikasi
│
├── menu/
│   ├── menu_utama.py
│   └── validasi.py
│
├── pengujian/
│   ├── uji_struktur_data.py
│   └── uji_fitur.py
│
├── struktur_data/
│   ├── array_dinamis.py
│   ├── linked_list.py
│   ├── stack.py
│   ├── antrean.py
│   ├── bst.py
│   ├── hash_table.py
│   └── graph_posko.py
│
├── ukur_kinerja/
│   ├── ukur_waktu.py
│   └── hasil/
│
├── main.py
├── requirements.txt
└── README.md
```

## 7. Kebutuhan Sistem

Untuk menjalankan aplikasi, diperlukan:

- Python 3 (dikembangkan dan diuji menggunakan Python 3.12).
- Terminal atau Command Prompt.
- Visual Studio Code atau editor kode lainnya (opsional).
- Matplotlib (opsional, untuk menghasilkan grafik pengukuran kinerja).

Sebagian besar implementasi program hanya menggunakan pustaka standar Python.

## 8. Instalasi dan Cara Menjalankan

Ikuti langkah-langkah berikut untuk menjalankan aplikasi.

**Langkah 1. Clone Repository**

Buka terminal, kemudian jalankan perintah:

```bash
git clone https://github.com/alyachikita7-commits/struktur_data_kelom7.git
```

**Langkah 2. Masuk ke Folder Proyek**

```bash
cd struktur_data_kelom7
```

**Langkah 3. Instalasi Dependensi (Opsional)**

Untuk menggunakan fitur grafik pengukuran kinerja, jalankan:

```bash
pip install -r requirements.txt
```

**Langkah 4. Jalankan Aplikasi**

```bash
python main.py
```

Setelah program dijalankan, menu utama aplikasi akan ditampilkan pada terminal.

## 9. Struktur Menu Aplikasi

Berikut merupakan gambaran menu utama aplikasi:

```text
SISTEM MANAJEMEN PENANGGULANGAN BENCANA

1. Layanan Petugas
   ├── Data Penerima
   ├── Data Bantuan
   ├── Antrean Penerima
   ├── Distribusi Bantuan
   └── Posko & Relawan

2. Admin
   ├── Peragaan Struktur Data
   ├── Pengukuran Kinerja & Analisis Kompleksitas
   ├── Pengujian Otomatis
   └── Muat Ulang Data Uji

0. Keluar
```

Menu Layanan Petugas digunakan untuk menjalankan fungsi operasional aplikasi, sedangkan Menu Admin digunakan untuk demonstrasi, pengujian, dan evaluasi implementasi struktur data.

## 10. Demonstrasi Struktur Data

Selain melalui aplikasi utama, setiap struktur data juga dapat dijalankan secara terpisah untuk mempermudah proses demonstrasi.

Jalankan perintah berikut dari folder utama proyek:

**A. Demonstrasi Struktur Data Linear**

```bash
python -m demo.demo_1_linear
```

Memperagakan Array Dinamis, Linked List, Stack, dan Queue.

**B. Demonstrasi Binary Search Tree**

```bash
python -m demo.demo_2_bst
```

Memperagakan BST, tiga jenis traversal, serta perbandingan BST seimbang dan miring.

**C. Demonstrasi Hash Table**

```bash
python -m demo.demo_3_hash_table
```

Memperagakan Hash Table, Collision, Load Factor, dan Resizing.

**D. Demonstrasi Graph**

```bash
python -m demo.demo_4_graph
```

Memperagakan Graph, BFS, DFS, dan empat variasi graph.

**E. Demonstrasi Fitur Aplikasi**

```bash
python -m demo.demo_5_fitur
```

Memperagakan integrasi struktur data dalam fitur aplikasi.

## 11. Pengujian Program

Pengujian dilakukan untuk memastikan setiap implementasi struktur data dan fitur aplikasi berjalan sesuai dengan fungsinya.

Terdapat dua kelompok pengujian otomatis.

**A. Pengujian Struktur Data**

```bash
python -m pengujian.uji_struktur_data
```

Pengujian dilakukan terhadap operasi dan perilaku struktur data yang diimplementasikan.

**B. Pengujian Fitur Aplikasi**

```bash
python -m pengujian.uji_fitur
```

Pengujian dilakukan terhadap fungsi aplikasi, integrasi struktur data, serta validasi input.

Kedua pengujian tersebut juga dapat dijalankan melalui menu Admin pada aplikasi utama.

## 12. Pengukuran Kinerja dan Analisis Kompleksitas

Pengukuran kinerja dilakukan untuk mengetahui waktu eksekusi beberapa operasi pada struktur data dengan ukuran data yang berbeda.

Jalankan perintah:

```bash
python -m ukur_kinerja.ukur_waktu
```

Pengukuran mencakup:

- Operasi Insert.
- Operasi Search.
- Operasi Delete.

Ukuran data yang digunakan adalah:

- 100 record.
- 1.000 record.
- 10.000 record.

Hasil pengukuran disimpan dalam folder `ukur_kinerja/hasil/`, berupa:

- `hasil_kinerja.csv` sebagai dokumentasi hasil pengukuran.
- `grafik_kinerja.png` sebagai visualisasi perbandingan waktu eksekusi.

Hasil pengukuran digunakan untuk membandingkan kinerja aktual dengan kompleksitas algoritma berdasarkan teori Big-O.

Perlu diperhatikan bahwa waktu eksekusi dapat berbeda pada setiap komputer karena dipengaruhi oleh spesifikasi perangkat dan kondisi sistem.

## 13. Pembuatan Data Uji

Folder `data_uji/` berisi data simulasi yang digunakan untuk menjalankan dan menguji aplikasi.

Data yang tersedia meliputi:

- Data penerima bantuan.
- Data bantuan.
- Data posko.
- Data jalur antarposko.
- Data relawan.
- Data distribusi bantuan.

Data penerima dan bantuan tersedia dalam beberapa ukuran, yaitu 100, 1.000, dan 10.000 record.

Untuk membuat ulang data uji, jalankan:

```bash
python -m alat.buat_data_uji
```

Proses pembuatan data menggunakan nilai benih (*seed*) tetap sehingga data yang dihasilkan dapat direproduksi.

## 14. Analisis Kompleksitas Algoritma (Big-O)

Berikut merupakan ringkasan kompleksitas operasi pada struktur data yang digunakan:

| Struktur Data | Insert | Search | Delete |
|---|---|---|---|
| Array Dinamis | O(1) amortisasi | O(n) | O(n) |
| Linked List (pointer ekor) | O(1) di belakang | O(n) | O(n) |
| Stack / Queue | O(1) | - | O(1) |
| BST Seimbang | O(log n) | O(log n) | O(log n) |
| BST Miring (kasus terburuk) | O(n) | O(n) | O(n) |
| Hash Table (Chaining) | O(1) rata-rata | O(1) rata-rata | O(1) rata-rata |
| Graph (Adjacency List) | - | BFS/DFS: O(V + E) | - |

Keterangan:

- `n` = jumlah elemen atau data.
- `V` = jumlah vertex (simpul).
- `E` = jumlah edge (sisi).
- `O(1)` = kompleksitas konstan.
- `O(log n)` = kompleksitas logaritmik.
- `O(n)` = kompleksitas linear.
- `O(V + E)` = kompleksitas berdasarkan jumlah simpul dan sisi pada graph.

Kompleksitas BST bergantung pada bentuk pohon, sedangkan kompleksitas Hash Table merupakan kompleksitas rata-rata dengan distribusi hash yang baik. Pada kondisi terburuk, operasi Hash Table dapat mencapai O(n).

---

## 15. Anggota Kelompok

**Kelompok 7 — Kasus 7**

| No. | Nama | NIM |
| 1. | [Naufal Kurnia | 12550111917 |
| 2. | Alya Chikita | 12550121300 |


---

**Mata Kuliah:** Struktur Data (PIF251315)  
**Program Studi:** Teknik Informatika  
**Fakultas:** Sains dan Teknologi  
**Universitas:** UIN Sultan Syarif Kasim Riau  
**Tahun Akademik:** 2025/2026
