from datetime import date

from entitas.distribusi import Distribusi
from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.linked_list import LinkedList
from struktur_data.stack import Stack

STATUS_VALID = ["Diproses", "Selesai", "Dibatalkan"]


class AksiDistribusi:
    def __init__(self, jenis, distribusi, status_lama=None, status_baru=None):
        self.jenis = jenis
        self.distribusi = distribusi
        self.status_lama = status_lama
        self.status_baru = status_baru

    def __str__(self):
        if self.jenis == "catat":
            return f"Catat distribusi {self.distribusi.id_distribusi}"
        return (f"Ubah status {self.distribusi.id_distribusi}: "
                f"{self.status_lama} -> {self.status_baru}")


class FiturDistribusi:
    def __init__(self, fitur_penerima, fitur_bantuan):
        self.fitur_penerima = fitur_penerima
        self.fitur_bantuan = fitur_bantuan
        self.riwayat = LinkedList()
        self.tumpukan_aksi = Stack()
        self.nomor_berikutnya = 1

    def muat(self, daftar_distribusi):
        for distribusi in daftar_distribusi:
            self.riwayat.tambah_belakang(distribusi)
        self.nomor_berikutnya = len(self.riwayat) + 1

    def _buat_id(self):
        while True:
            id_baru = f"D{self.nomor_berikutnya:05d}"
            self.nomor_berikutnya += 1
            if self.riwayat.cari("id_distribusi", id_baru) is None:
                return id_baru

    def catat(self, id_penerima, id_bantuan, tanggal=None):
        if self.fitur_penerima.cari(id_penerima) is None:
            return False, f"Penerima {id_penerima} tidak ditemukan"
        if self.fitur_bantuan.cari(id_bantuan) is None:
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        if tanggal is None:
            tanggal = str(date.today())
        distribusi = Distribusi(self._buat_id(), id_penerima, id_bantuan, tanggal, "Diproses")
        self.riwayat.tambah_belakang(distribusi)
        self.tumpukan_aksi.push(AksiDistribusi("catat", distribusi))
        return True, f"Distribusi {distribusi.id_distribusi} berhasil dicatat"

    def ubah_status(self, id_distribusi, status_baru):
        if status_baru not in STATUS_VALID:
            return False, "Status harus Diproses, Selesai, atau Dibatalkan"
        distribusi = self.riwayat.cari("id_distribusi", id_distribusi)
        if distribusi is None:
            return False, f"Distribusi {id_distribusi} tidak ditemukan"
        if distribusi.status == status_baru:
            return False, f"Distribusi {id_distribusi} sudah berstatus {status_baru}"
        self.tumpukan_aksi.push(AksiDistribusi("ubah_status", distribusi,
                                               distribusi.status, status_baru))
        distribusi.status = status_baru
        return True, f"Status {id_distribusi} menjadi {status_baru}"

    def batalkan(self, id_distribusi):
        return self.ubah_status(id_distribusi, "Dibatalkan")

    def selesaikan(self, id_distribusi):
        return self.ubah_status(id_distribusi, "Selesai")

    def koreksi_terakhir(self):
        aksi = self.tumpukan_aksi.pop()
        if aksi is None:
            return False, "Tidak ada aksi yang bisa dikoreksi"
        if aksi.jenis == "catat":
            self.riwayat.hapus("id_distribusi", aksi.distribusi.id_distribusi)
            return True, f"Dikoreksi: pencatatan {aksi.distribusi.id_distribusi} dibatalkan"
        aksi.distribusi.status = aksi.status_lama
        return True, (f"Dikoreksi: status {aksi.distribusi.id_distribusi} "
                      f"kembali ke {aksi.status_lama}")

    def cari(self, id_distribusi):
        return self.riwayat.cari("id_distribusi", id_distribusi)

    def riwayat_penerima(self, id_penerima):
        hasil = ArrayDinamis()
        for distribusi in self.riwayat:
            if distribusi.id_penerima == id_penerima:
                hasil.tambah(distribusi)
        return hasil

    def tampilkan_riwayat(self, batas=20):
        for nomor, distribusi in enumerate(self.riwayat, start=1):
            if nomor > batas:
                print(f"... dan {len(self.riwayat) - batas} data lainnya")
                break
            print(f"{nomor}. {distribusi}")

    def tampilkan_aksi(self):
        if self.tumpukan_aksi.kosong():
            print("Belum ada aksi")
            return
        self.tumpukan_aksi.tampilkan()

    def __len__(self):
        return len(self.riwayat)

    def _catat_distribusi(self):
        id_penerima = baca_id("ID penerima: ")
        id_bantuan = baca_id("ID bantuan: ")
        jumlah = baca_angka("Jumlah bantuan (Enter = 1): ", minimum=1, bawaan=1)
        tanggal = baca_tanggal("Tanggal YYYY-MM-DD (Enter = hari ini): ")
        lapor(self.sistem.distribusi.catat(id_penerima, id_bantuan, tanggal, jumlah))
