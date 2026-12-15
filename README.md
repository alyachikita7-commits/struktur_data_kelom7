# Sistem Manajemen Penanggulangan Bencana dan Distribusi Bantuan

Proyek UAS mata kuliah **Struktur Data (PIF251315)**, Teknik Informatika, UIN Sultan Syarif Kasim Riau, tahun akademik 2025/2026.
**Kelompok 7, Kasus 7.**

## Deskripsi Aplikasi

Aplikasi berbasis CLI (Command Line Interface) dengan pendekatan OOP untuk membantu lembaga penanggulangan bencana mengelola:

- data penerima bantuan (korban) dan pencariannya,
- data bantuan dan pencarian cepat berdasarkan ID,
- antrean penerima bantuan,
- pencatatan riwayat distribusi beserta koreksi/pembatalan (undo),
- posko, relawan, dan keterhubungan antarposko.

Semua struktur data **dibuat sendiri** (tanpa `dict`, `set`, `collections`, `heapq`, `bisect`, dan sejenisnya sebagai pengganti struktur data inti). Seluruh data bersifat **simulasi**, bukan data pribadi yang nyata.

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | ............................ | ............ |
| 2 | ............................ | ............ |
| 3 | ............................ | ............ |
| 4 | ............................ | ............ |

## Struktur Data yang Dipakai

| Struktur data | Dipakai untuk | File |
|---|---|---|
| Array Dinamis | Daftar penerima, bantuan, dan relawan (kapasitas berlipat otomatis) | `struktur_data/array_dinamis.py` |
| Linked List | Riwayat distribusi bantuan | `struktur_data/linked_list.py` |
| Stack | Riwayat koreksi/pembatalan distribusi (undo, LIFO) | `struktur_data/stack.py` |
| Queue (Antrean) | Antrean penerima bantuan (FIFO) | `struktur_data/antrean.py` |
| BST | Data penerima, kunci = ID Penerima; traversal preorder, inorder, postorder | `struktur_data/bst.py` |
| Hash Table | Pencarian bantuan, kunci = ID Bantuan; chaining, load factor, resizing | `struktur_data/hash_table.py` |
| Graph (adjacency list) | Keterhubungan antarposko; BFS dan DFS | `struktur_data/graph_posko.py` |

Graph utama aplikasi bersifat **tidak berarah dan berbobot** (jalur antarposko dua arah, bobot = jarak dalam km). Variasi graph berarah/tidak berarah dan berbobot/tidak berbobot dapat dilihat lewat menu Peragaan Struktur Data atau `python -m demo.demo_4_graph`.

## Kebutuhan

- Python 3 (dikembangkan dan diuji dengan Python 3.12)
- Seluruh program utama hanya memakai pustaka standar Python
- `matplotlib` (opsional, hanya untuk membuat grafik hasil pengukuran kinerja)

Memasang kebutuhan opsional:

```
pip install -r requirements.txt
```

## Cara Menjalankan

Semua perintah dijalankan dari **folder utama proyek** (folder yang berisi `main.py`).

```
git clone <link-repository>
cd sistem-bencana
python main.py
```

### Menu utama

```
LAYANAN PETUGAS
1. Data Penerima        (Array Dinamis + BST)
2. Data Bantuan         (Array Dinamis + Hash Table)
3. Antrean Penerima     (Queue)
4. Distribusi Bantuan   (Linked List + Stack)
5. Posko & Relawan      (Graph, BFS, DFS)

UNTUK DEMO & EVALUASI
6. Peragaan Struktur Data (traversal, pohon, hash, variasi graph)
7. Analisis & Pengujian (kinerja, uji otomatis, data uji)

0. Keluar
```

Menu 1-5 adalah fitur yang dipakai petugas. Menu 6 dan 7 dipakai saat demo dan evaluasi.

Beberapa menu yang berguna saat demonstrasi:

- **Peragaan > Tiga traversal BST**: menampilkan preorder, inorder, dan postorder. Menu lain di kelompok ini menggambar bentuk pohon (maksimal 31 data) dan menampilkan tinggi pohon.
- **Peragaan > Demo collision & resizing**: memasukkan 20 bantuan satu per satu ke tabel kecil sehingga tabrakan, load factor, dan resize terlihat langkah demi langkah.
- **Peragaan > Ilustrasi variasi graph**: empat variasi graph (berarah/tidak berarah, berbobot/tidak berbobot).
- **Analisis > Pengukuran kinerja, Pengujian otomatis, Muat ulang data uji**: ukuran 100 / 1.000 / 10.000 data.
- **Distribusi > Koreksi aksi terakhir**: undo memakai Stack.
- **Posko > Telusuri BFS / DFS**: penelusuran dari posko awal yang dipilih.

### Demo per struktur data

```
python -m demo.demo_1_linear       # Array Dinamis, Linked List, Stack, Queue
python -m demo.demo_2_bst          # BST, tiga traversal, BST seimbang vs miring
python -m demo.demo_3_hash_table   # Hash Table, collision, load factor, resizing
python -m demo.demo_4_graph        # Graph, BFS, DFS, empat variasi graph
python -m demo.demo_5_fitur        # Fitur aplikasi secara terintegrasi
```

### Pengujian

```
python -m pengujian.uji_struktur_data   # 72 pengujian struktur data
python -m pengujian.uji_fitur           # 72 pengujian fitur dan validasi input
```

### Pengukuran kinerja

```
python -m ukur_kinerja.ukur_waktu
```

Mengukur waktu rata-rata insert, search, dan delete pada 100, 1.000, dan 10.000 record, lalu membandingkannya dengan teori Big-O. Hasil disimpan di `ukur_kinerja/hasil/` (`hasil_kinerja.csv` dan `grafik_kinerja.png`). Angka waktu dapat berbeda sedikit di setiap komputer, jadi yang dibandingkan adalah pola kenaikannya.

### Data uji

Folder `data_uji/` berisi data simulasi: penerima dan bantuan masing-masing 100, 1.000, dan 10.000 record, ditambah posko, jalur posko, relawan, dan distribusi. Data dapat dibuat ulang (hasilnya sama karena memakai benih tetap):

```
python -m alat.buat_data_uji
```

## Kompleksitas Operasi (Ringkasan)

| Struktur data | Insert | Search | Delete |
|---|---|---|---|
| Array Dinamis | O(1) amortisasi | O(n) | O(n) |
| Linked List (dengan pointer ekor) | O(1) di belakang | O(n) | O(n) |
| Stack / Queue | O(1) | - | O(1) |
| BST seimbang | O(log n) | O(log n) | O(log n) |
| BST miring (kasus terburuk) | O(n) | O(n) | O(n) |
| Hash Table (chaining) | O(1) rata-rata | O(1) rata-rata | O(1) rata-rata |
| Graph (adjacency list) | - | BFS/DFS: O(V + E) | - |

## Struktur Proyek

```
sistem-bencana/
  main.py            titik masuk program
  struktur_data/     implementasi struktur data buatan sendiri
  entitas/           kelas Penerima, Bantuan, Distribusi, Relawan, Posko
  fitur/             logika fitur yang menggabungkan struktur data
  menu/              menu CLI dan validasi input
  alat/              pembuat/pemuat data uji dan pengukur waktu
  data_uji/          data simulasi (CSV)
  demo/              demo tiap struktur data
  pengujian/         pengujian otomatis
  ukur_kinerja/      pengukuran kinerja dan hasilnya
```
