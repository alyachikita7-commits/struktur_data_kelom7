from entitas.penerima import Penerima
from entitas.bantuan import Bantuan
from entitas.posko import Posko
from pengujian.pembantu import Penguji, ke_teks
from struktur_data.antrean import Antrean
from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.bst import BST
from struktur_data.graph_posko import GraphPosko
from struktur_data.hash_table import HashTable
from struktur_data.linked_list import LinkedList
from struktur_data.stack import Stack


def buat_penerima(nomor):
    return Penerima(f"P{nomor:05d}", f"Nama {nomor}", 3, "Desa Uji")


def uji_array(penguji):
    penguji.kelompok("Array Dinamis")
    susunan = ArrayDinamis()
    for nomor in range(1, 6):
        susunan.tambah(buat_penerima(nomor))
    penguji.cek(len(susunan) == 5, "tambah 5 data, jumlah = 5")
    penguji.cek(susunan.kapasitas == 8, "kapasitas 4 berlipat jadi 8 saat penuh")
    penguji.cek(susunan.ambil(2).id_penerima == "P00003", "ambil indeks 2")
    susunan.ubah(2, buat_penerima(99))
    penguji.cek(susunan.ambil(2).id_penerima == "P00099", "ubah indeks 2")
    dihapus = susunan.hapus(0)
    penguji.cek(dihapus.id_penerima == "P00001" and len(susunan) == 4,
                "hapus indeks 0 mengembalikan data dan jumlah turun")
    penguji.cek(susunan.ambil(0).id_penerima == "P00002", "data bergeser setelah hapus")
    penguji.cek(susunan.cari("id_penerima", "P00099") == 1, "cari menemukan indeks")
    penguji.cek(susunan.cari("id_penerima", "P77777") == -1, "cari tidak ada -> -1")
    penguji.cek_error(lambda: susunan.ambil(10), IndexError, "ambil di luar batas -> IndexError")
    penguji.cek_error(lambda: susunan.hapus(-1), IndexError, "hapus indeks negatif -> IndexError")


def uji_linked_list(penguji):
    penguji.kelompok("Linked List")
    daftar = LinkedList()
    daftar.tambah_belakang(buat_penerima(2))
    daftar.tambah_belakang(buat_penerima(3))
    daftar.tambah_depan(buat_penerima(1))
    urutan = ke_teks(daftar, "id_penerima")
    penguji.cek(urutan == ["P00001", "P00002", "P00003"], "tambah depan dan belakang berurutan")
    penguji.cek(daftar.cari("id_penerima", "P00002") is not None, "cari menemukan data")
    penguji.cek(daftar.cari("id_penerima", "P00009") is None, "cari tidak ada -> None")
    penguji.cek(daftar.hapus("id_penerima", "P00002") is True, "hapus simpul tengah")
    penguji.cek(daftar.hapus("id_penerima", "P00003") is True, "hapus simpul ekor")
    daftar.tambah_belakang(buat_penerima(4))
    penguji.cek(ke_teks(daftar, "id_penerima") == ["P00001", "P00004"],
                "tambah belakang tetap benar setelah ekor dihapus")
    penguji.cek(daftar.hapus("id_penerima", "P00001") is True and len(daftar) == 1,
                "hapus kepala, jumlah = 1")
    penguji.cek(daftar.hapus("id_penerima", "P00009") is False, "hapus data tidak ada -> False")
    daftar.hapus("id_penerima", "P00004")
    penguji.cek(len(daftar) == 0 and daftar.kepala is None and daftar.ekor is None,
                "list kosong: kepala dan ekor None")


def uji_stack(penguji):
    penguji.kelompok("Stack (LIFO)")
    tumpukan = Stack()
    penguji.cek(tumpukan.kosong() and tumpukan.pop() is None, "stack kosong: pop -> None")
    for nomor in range(1, 4):
        tumpukan.push(nomor)
    penguji.cek(tumpukan.peek() == 3, "peek menunjukkan data teratas")
    penguji.cek(tumpukan.pop() == 3 and tumpukan.pop() == 2, "pop berurutan 3 lalu 2 (LIFO)")
    penguji.cek(len(tumpukan) == 1, "sisa 1 data")


def uji_antrean(penguji):
    penguji.kelompok("Antrean / Queue (FIFO)")
    antrean = Antrean()
    penguji.cek(antrean.kosong() and antrean.dequeue() is None, "antrean kosong: dequeue -> None")
    for nomor in range(1, 4):
        antrean.enqueue(nomor)
    penguji.cek(antrean.peek() == 1, "peek menunjukkan data terdepan")
    penguji.cek(antrean.berisi(2) and not antrean.berisi(9), "berisi() mendeteksi data")
    penguji.cek(antrean.dequeue() == 1 and antrean.dequeue() == 2, "dequeue berurutan 1 lalu 2 (FIFO)")
    antrean.enqueue(4)
    penguji.cek(antrean.dequeue() == 3 and antrean.dequeue() == 4, "enqueue setelah dequeue tetap FIFO")
    penguji.cek(antrean.kosong(), "antrean kosong lagi")


def uji_bst(penguji):
    penguji.kelompok("BST")
    pohon = BST("id_penerima")
    for nomor in [50, 30, 70, 20, 40, 60, 80, 35]:
        pohon.insert(buat_penerima(nomor))
    penguji.cek(pohon.insert(buat_penerima(50)) is False, "insert kunci kembar ditolak")
    penguji.cek(len(pohon) == 8, "jumlah simpul 8")
    penguji.cek(pohon.search("P00040") is not None, "search menemukan data")
    penguji.cek(pohon.search("P00099") is None, "search tidak ada -> None")
    pohon.search("P00035")
    penguji.cek(pohon.langkah_terakhir == 4, "search P00035 butuh 4 langkah")
    pra = ke_teks(pohon.preorder(), "id_penerima")
    ino = ke_teks(pohon.inorder(), "id_penerima")
    pasca = ke_teks(pohon.postorder(), "id_penerima")
    penguji.cek(pra[0] == "P00050", "preorder diawali akar")
    penguji.cek(ino == sorted(ino), "inorder terurut naik")
    penguji.cek(pasca[-1] == "P00050", "postorder diakhiri akar")
    penguji.cek(len(pra) == len(ino) == len(pasca) == 8, "ketiga traversal memuat 8 data")
    penguji.cek(pohon.tinggi() == 4, "tinggi pohon 4")
    penguji.cek(pohon.delete("P00020") is True, "delete daun")
    penguji.cek(pohon.delete("P00040") is True, "delete simpul dengan satu anak")
    penguji.cek(pohon.delete("P00050") is True, "delete akar dengan dua anak")
    ino = ke_teks(pohon.inorder(), "id_penerima")
    penguji.cek(ino == ["P00030", "P00035", "P00060", "P00070", "P00080"],
                "isi pohon benar dan tetap terurut setelah 3 delete")
    penguji.cek(pohon.delete("P00099") is False, "delete data tidak ada -> False")
    miring = BST("id_penerima")
    for nomor in range(1, 5001):
        miring.insert(buat_penerima(nomor))
    penguji.cek(len(miring) == 5000 and miring.tinggi() == 5000,
                "BST miring 5000 data aman (insert dan tinggi iteratif)")


def uji_hash(penguji):
    penguji.kelompok("Hash Table")
    tabel = HashTable(kapasitas=5, nama_kunci="id_bantuan")
    penguji.cek(tabel.fungsi_hash("B00001") == tabel.fungsi_hash("B00001"), "fungsi hash konsisten")
    penguji.cek(0 <= tabel.fungsi_hash("B00001") < 5, "hasil hash dalam rentang kapasitas")
    for nomor in range(1, 4):
        tabel.insert(Bantuan(f"B{nomor:05d}", "Beras", 10, "kg"))
    penguji.cek(tabel.insert(Bantuan("B00001", "Beras", 10, "kg")) is False, "insert kunci kembar ditolak")
    penguji.cek(tabel.kapasitas == 5 and tabel.jumlah_resize == 0, "belum resize saat load factor <= 0.75")
    tabel.insert(Bantuan("B00004", "Beras", 10, "kg"))
    penguji.cek(tabel.kapasitas == 10 and tabel.jumlah_resize == 1,
                "resize jadi 10 saat load factor > 0.75")
    penguji.cek(all(tabel.search(f"B{n:05d}") is not None for n in range(1, 5)),
                "semua data tetap ditemukan setelah rehash")
    penguji.cek(tabel.delete("B00002") is True and tabel.search("B00002") is None, "delete menghapus data")
    penguji.cek(tabel.delete("B00002") is False, "delete data tidak ada -> False")
    penguji.cek(abs(tabel.faktor_beban() - tabel.jumlah / tabel.kapasitas) < 1e-9, "load factor = n / m")
    besar = HashTable(kapasitas=5, nama_kunci="id_bantuan")
    for nomor in range(1, 501):
        besar.insert(Bantuan(f"B{nomor:05d}", "Beras", 1, "kg"))
    penguji.cek(besar.jumlah_tabrakan > 0, "tabrakan terjadi dan ditangani (chaining)")
    penguji.cek(besar.faktor_beban() <= 0.75, "load factor tidak melebihi 0.75")
    penguji.cek(all(besar.search(f"B{n:05d}") is not None for n in range(1, 501)),
                "500 data semua ditemukan")


def buat_graph(berarah, berbobot):
    graph = GraphPosko(berarah=berarah, berbobot=berbobot)
    for kode in ["A", "B", "C", "D", "E"]:
        graph.tambah_simpul(Posko(kode, f"Posko {kode}", "Uji"))
    for asal, tujuan in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]:
        graph.tambah_sisi(asal, tujuan, 5)
    return graph


def uji_graph(penguji):
    penguji.kelompok("Graph")
    graph = buat_graph(False, True)
    penguji.cek(graph.tambah_simpul(Posko("A", "Kembar", "Uji")) is False, "simpul kembar ditolak")
    penguji.cek(graph.tambah_sisi("A", "B") is False, "sisi kembar ditolak")
    penguji.cek(graph.tambah_sisi("A", "A") is False, "sisi ke diri sendiri ditolak")
    penguji.cek(graph.tambah_sisi("A", "Z") is False, "sisi ke simpul tidak ada ditolak")
    penguji.cek(graph.jumlah_sisi == 4, "jumlah sisi 4")
    penguji.cek(ke_teks(graph.bfs("A")) == ["A", "B", "C", "D"], "BFS dari A = A B C D")
    penguji.cek(ke_teks(graph.dfs("A")) == ["A", "B", "D", "C"], "DFS dari A = A B D C")
    penguji.cek(ke_teks(graph.bfs("D")) == ["D", "B", "C", "A"], "BFS dari D (tidak berarah, dua arah)")
    penguji.cek(ke_teks(graph.bfs("E")) == ["E"], "simpul terpencil hanya mengunjungi dirinya")
    penguji.cek(graph.bfs("Z") is None and graph.dfs("Z") is None, "simpul awal tidak ada -> None")
    penguji.cek(graph.hapus_sisi("A", "B") is True, "hapus sisi berhasil")
    penguji.cek(ke_teks(graph.bfs("A")) == ["A", "C", "D", "B"], "BFS berubah setelah sisi A-B dihapus")
    berarah = buat_graph(True, False)
    penguji.cek(ke_teks(berarah.bfs("D")) == ["D"], "graph berarah: D tidak bisa kembali ke B/C")
    penguji.cek(ke_teks(berarah.bfs("A")) == ["A", "B", "C", "D"], "graph berarah: A menjangkau semua")
    penguji.cek("berarah" in berarah.jenis_graph().lower() and "Tidak" not in berarah.jenis_graph(),
                "jenis_graph menyebut berarah")


def main():
    penguji = Penguji("Pengujian struktur data")
    for uji in [uji_array, uji_linked_list, uji_stack, uji_antrean, uji_bst, uji_hash, uji_graph]:
        uji(penguji)
    return penguji.ringkasan()


if __name__ == "__main__":
    main()
