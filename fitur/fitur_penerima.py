from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.bst import BST


class FiturPenerima:
    def __init__(self):
        self.daftar = ArrayDinamis()
        self.pohon = BST("id_penerima")

    def muat(self, daftar_penerima):
        for penerima in daftar_penerima:
            self.tambah(penerima)

    def tambah(self, penerima):
        if not self.pohon.insert(penerima):
            return False, f"ID {penerima.id_penerima} sudah terdaftar"
        self.daftar.tambah(penerima)
        return True, f"Penerima {penerima.id_penerima} berhasil ditambahkan"

    def cari(self, id_penerima):
        return self.pohon.search(id_penerima)

    def ubah(self, id_penerima, nama, jumlah_keluarga, lokasi):
        penerima = self.cari(id_penerima)
        if penerima is None:
            return False, f"Penerima {id_penerima} tidak ditemukan"
        if jumlah_keluarga < 1:
            return False, "Jumlah anggota keluarga minimal 1"
        penerima.nama = nama
        penerima.jumlah_keluarga = jumlah_keluarga
        penerima.lokasi = lokasi
        return True, f"Penerima {id_penerima} berhasil diubah"

    def hapus(self, id_penerima):
        if not self.pohon.delete(id_penerima):
            return False, f"Penerima {id_penerima} tidak ditemukan"
        indeks = self.daftar.cari("id_penerima", id_penerima)
        self.daftar.hapus(indeks)
        return True, f"Penerima {id_penerima} berhasil dihapus"

    def tampilkan_semua(self, batas=20):
        self._cetak(self.daftar, batas)

    def tampilkan_urut(self, batas=20):
        self._cetak(self.pohon.inorder(), batas)

    def _cetak(self, daftar, batas):
        for nomor, penerima in enumerate(daftar, start=1):
            if nomor > batas:
                print(f"... dan {len(daftar) - batas} data lainnya")
                break
            print(f"{nomor}. {penerima}")

    def tampilkan_pohon(self):
        if len(self.pohon) > 31:
            print(f"Pohon berisi {len(self.pohon)} simpul, terlalu besar untuk digambar (maks 31)")
            return
        self.pohon.tampilkan_pohon()

    def __len__(self):
        return len(self.daftar)
