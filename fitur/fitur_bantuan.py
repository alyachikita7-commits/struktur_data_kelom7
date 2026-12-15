from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.hash_table import HashTable


class FiturBantuan:
    def __init__(self):
        self.daftar = ArrayDinamis()
        self.tabel = HashTable(kapasitas=10, nama_kunci="id_bantuan")

    def muat(self, daftar_bantuan):
        for bantuan in daftar_bantuan:
            self.tambah(bantuan)

    def tambah(self, bantuan):
        if not self.tabel.insert(bantuan):
            return False, f"ID {bantuan.id_bantuan} sudah terdaftar"
        self.daftar.tambah(bantuan)
        return True, f"Bantuan {bantuan.id_bantuan} berhasil ditambahkan"

    def cari(self, id_bantuan):
        return self.tabel.search(id_bantuan)

    def ubah_jumlah(self, id_bantuan, jumlah_baru):
        bantuan = self.cari(id_bantuan)
        if bantuan is None:
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        if jumlah_baru < 0:
            return False, "Jumlah bantuan tidak boleh negatif"
        bantuan.jumlah = jumlah_baru
        return True, f"Jumlah bantuan {id_bantuan} diubah menjadi {jumlah_baru} {bantuan.satuan}"

    def hapus(self, id_bantuan):
        if not self.tabel.delete(id_bantuan):
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        indeks = self.daftar.cari("id_bantuan", id_bantuan)
        self.daftar.hapus(indeks)
        return True, f"Bantuan {id_bantuan} berhasil dihapus"

    def tampilkan_semua(self, batas=20):
        for nomor, bantuan in enumerate(self.daftar, start=1):
            if nomor > batas:
                print(f"... dan {len(self.daftar) - batas} data lainnya")
                break
            print(f"{nomor}. {bantuan}")

    def info_tabel(self):
        print(f"Jumlah data (n)  : {self.tabel.jumlah}")
        print(f"Kapasitas (m)    : {self.tabel.kapasitas}")
        print(f"Load factor n/m  : {self.tabel.faktor_beban():.2f}")
        print(f"Jumlah tabrakan  : {self.tabel.jumlah_tabrakan}")
        print(f"Jumlah resize    : {self.tabel.jumlah_resize}")

    def tampilkan_tabel(self):
        if self.tabel.kapasitas > 40:
            print(f"Kapasitas tabel {self.tabel.kapasitas}, terlalu besar untuk digambar (maks 40)")
            return
        self.tabel.tampilkan()

    def __len__(self):
        return len(self.daftar)
