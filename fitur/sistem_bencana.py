from alat.muat_data import (muat_penerima, muat_bantuan, muat_distribusi,
                            muat_posko, muat_jalur_posko, muat_relawan)
from fitur.fitur_penerima import FiturPenerima
from fitur.fitur_bantuan import FiturBantuan
from fitur.fitur_antrean import FiturAntrean
from fitur.fitur_distribusi import FiturDistribusi
from fitur.fitur_posko import FiturPosko


class SistemBencana:
    def __init__(self):
        self.penerima = FiturPenerima()
        self.bantuan = FiturBantuan()
        self.antrean = FiturAntrean(self.penerima)
        self.distribusi = FiturDistribusi(self.penerima, self.bantuan)
        self.posko = FiturPosko()

    def muat_data_awal(self, ukuran=100):
        self.penerima.muat(muat_penerima(f"penerima_{ukuran}.csv"))
        self.bantuan.muat(muat_bantuan(f"bantuan_{ukuran}.csv"))
        self.distribusi.muat(muat_distribusi())
        self.posko.muat(muat_posko(), muat_jalur_posko(), muat_relawan())

      def layani_dan_salurkan(self, id_bantuan, jumlah=1, tanggal=None):
        # Bersihkan jika di depan ada penerima yang datanya sudah terhapus
        while not self.antrean.antrean.kosong():
            calon = self.antrean.lihat_depan()
            if self.penerima.cari(calon.id_penerima) is calon:
                break
            self.antrean.layani()

        penerima = self.antrean.lihat_depan()
        if penerima is None:
            return False, "Antrean kosong"

        berhasil, pesan = self.distribusi.catat(
            penerima.id_penerima, id_bantuan, tanggal, jumlah
        )
        if not berhasil:
            return False, pesan

        self.antrean.layani()
        return True, f"Penerima {penerima.id_penerima} dilayani. {pesan}"

    def hapus_penerima_aman(self, id_penerima):
        penerima = self.penerima.cari(id_penerima)
        if penerima is None:
            return False, f"Penerima {id_penerima} tidak ditemukan"
        if self.antrean.antrean.berisi(penerima):
            return False, f"Tidak bisa dihapus: {id_penerima} masih berada dalam antrean"
        if self.distribusi.punya_riwayat_penerima(id_penerima):
            return False, f"Tidak bisa dihapus: {id_penerima} sudah tercatat di riwayat distribusi"
        return self.penerima.hapus(id_penerima)

    def hapus_bantuan_aman(self, id_bantuan):
        if self.bantuan.cari(id_bantuan) is None:
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        if self.distribusi.punya_riwayat_bantuan(id_bantuan):
            return False, f"Tidak bisa dihapus: {id_bantuan} sudah tercatat di riwayat distribusi"
        return self.bantuan.hapus(id_bantuan)
