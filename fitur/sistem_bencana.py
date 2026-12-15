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
