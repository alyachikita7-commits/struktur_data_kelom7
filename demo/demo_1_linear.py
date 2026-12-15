from entitas.penerima import Penerima
from entitas.distribusi import Distribusi
from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.linked_list import LinkedList
from struktur_data.stack import Stack
from struktur_data.antrean import Antrean


def garis(judul):
    print("\n" + "=" * 50)
    print(judul)
    print("=" * 50)


def demo_array():
    garis("1. ARRAY DINAMIS - data penerima")
    daftar = ArrayDinamis(kapasitas=2)
    daftar.tambah(Penerima("P001", "Budi", 4, "Desa Sukamaju"))
    daftar.tambah(Penerima("P002", "Siti", 3, "Desa Sukamaju"))
    print("Kapasitas awal 2, tambah data ke-3 -> otomatis diperbesar")
    daftar.tambah(Penerima("P003", "Andi", 5, "Desa Harapan"))
    print(f"Jumlah: {len(daftar)}, kapasitas sekarang: {daftar.kapasitas}")
    daftar.tampilkan()
    daftar.ubah(1, Penerima("P002", "Siti Aminah", 3, "Desa Sukamaju"))
    print("\nSetelah ubah indeks 1:")
    daftar.tampilkan()
    daftar.hapus(0)
    print("\nSetelah hapus indeks 0:")
    daftar.tampilkan()
    print(f"\nCari P003 -> indeks {daftar.cari('id_penerima', 'P003')}")
    print(f"Cari P999 -> indeks {daftar.cari('id_penerima', 'P999')}")


def demo_linked_list():
    garis("2. LINKED LIST - riwayat distribusi")
    riwayat = LinkedList()
    riwayat.tambah_belakang(Distribusi("D001", "P001", "B001", "2026-11-01", "Selesai"))
    riwayat.tambah_belakang(Distribusi("D002", "P002", "B002", "2026-11-02", "Selesai"))
    riwayat.tambah_belakang(Distribusi("D003", "P003", "B001", "2026-11-03", "Diproses"))
    print("Traversal:")
    riwayat.tampilkan()
    hasil = riwayat.cari("id_distribusi", "D002")
    print(f"\nCari D002 -> {hasil}")
    riwayat.hapus("id_distribusi", "D002")
    print("\nSetelah hapus D002:")
    riwayat.tampilkan()
    print(f"\nTotal riwayat: {len(riwayat)}")


def demo_stack():
    garis("3. STACK - pembatalan distribusi (LIFO)")
    undo = Stack()
    for kode in ["D001", "D002", "D003"]:
        undo.push(kode)
        print(f"push {kode}")
    print("\nIsi stack (atas ke bawah):")
    undo.tampilkan()
    print(f"\npeek (atas) -> {undo.peek()}")
    print("Pembatalan berurutan:")
    while not undo.kosong():
        print(f"pop -> {undo.pop()}")
    print("Terbukti LIFO: yang terakhir masuk, pertama keluar")


def demo_antrean():
    garis("4. ANTREAN - penerima bantuan (FIFO)")
    antrean = Antrean()
    for kode in ["P001", "P002", "P003"]:
        antrean.enqueue(kode)
        print(f"enqueue {kode}")
    print("\nIsi antrean (depan ke belakang):")
    antrean.tampilkan()
    print(f"\npeek (depan) -> {antrean.peek()}")
    print("Pelayanan berurutan:")
    while not antrean.kosong():
        print(f"dequeue -> {antrean.dequeue()}")
    print("Terbukti FIFO: yang pertama masuk, pertama keluar")


if __name__ == "__main__":
    demo_array()
    demo_linked_list()
    demo_stack()
    demo_antrean()
