import builtins

from entitas.bantuan import Bantuan
from entitas.penerima import Penerima
from entitas.posko import Posko
from entitas.relawan import Relawan
from fitur.sistem_bencana import SistemBencana
from menu import validasi
from pengujian.pembantu import Penguji, ke_teks


def buat_sistem(ukuran=100):
    sistem = SistemBencana()
    sistem.muat_data_awal(ukuran)
    return sistem


def berhasil(hasil):
    return hasil[0] is True


def uji_muat_data(penguji):
    penguji.kelompok("Muat data awal")
    for ukuran in [100, 1000, 10000]:
        sistem = buat_sistem(ukuran)
        penguji.cek(len(sistem.penerima) == ukuran and len(sistem.bantuan) == ukuran,
                    f"ukuran {ukuran}: penerima dan bantuan termuat")
        penguji.cek(len(sistem.penerima.pohon) == ukuran and sistem.bantuan.tabel.jumlah == ukuran,
                    f"ukuran {ukuran}: BST dan Hash Table sinkron dengan Array")
    sistem = buat_sistem()
    penguji.cek(len(sistem.distribusi) == 100 and len(sistem.posko.graph) == 10
                and len(sistem.posko.daftar_relawan) == 50, "100 distribusi, 10 posko, 50 relawan")


def uji_penerima(penguji):
    penguji.kelompok("Fitur penerima (Array + BST)")
    fitur = buat_sistem().penerima
    penguji.cek(berhasil(fitur.tambah(Penerima("P99001", "Uji", 4, "Desa A"))), "tambah penerima baru")
    penguji.cek(not berhasil(fitur.tambah(Penerima("P99001", "Kembar", 2, "Desa A"))), "ID kembar ditolak")
    penguji.cek(fitur.cari("P99001").nama == "Uji", "cari lewat BST")
    penguji.cek(berhasil(fitur.ubah("P99001", "Uji Baru", 5, "Desa B"))
                and fitur.cari("P99001").lokasi == "Desa B", "ubah penerima")
    penguji.cek(not berhasil(fitur.ubah("P99001", "X", 0, "Y")), "ubah dengan keluarga 0 ditolak")
    penguji.cek(not berhasil(fitur.ubah("P00000", "X", 1, "Y")), "ubah ID tidak ada ditolak")
    penguji.cek(len(fitur) == 101 and len(fitur.pohon) == 101, "Array dan BST sama-sama 101")
    penguji.cek(berhasil(fitur.hapus("P99001")) and fitur.cari("P99001") is None, "hapus penerima")
    penguji.cek(len(fitur) == 100 and len(fitur.pohon) == 100, "Array dan BST kembali 100")
    penguji.cek(not berhasil(fitur.hapus("P99001")), "hapus ID tidak ada ditolak")
    urut = ke_teks(fitur.pohon.inorder(), "id_penerima")
    penguji.cek(urut == sorted(urut), "inorder BST terurut")
    penguji.cek_error(lambda: Penerima("P1", "X", 0, "Y"), ValueError, "entitas menolak keluarga < 1")


def uji_bantuan(penguji):
    penguji.kelompok("Fitur bantuan (Array + Hash Table)")
    fitur = buat_sistem().bantuan
    penguji.cek(berhasil(fitur.tambah(Bantuan("B99001", "Terpal", 300, "lembar"))), "tambah bantuan baru")
    penguji.cek(not berhasil(fitur.tambah(Bantuan("B99001", "Kembar", 1, "kg"))), "ID kembar ditolak")
    penguji.cek(fitur.cari("B99001").jenis == "Terpal", "cari lewat Hash Table")
    penguji.cek(berhasil(fitur.ubah_jumlah("B99001", 450)) and fitur.cari("B99001").jumlah == 450,
                "ubah jumlah")
    penguji.cek(not berhasil(fitur.ubah_jumlah("B99001", -1)), "jumlah negatif ditolak")
    penguji.cek(berhasil(fitur.hapus("B99001")) and fitur.cari("B99001") is None, "hapus bantuan")
    penguji.cek(len(fitur) == 100 and fitur.tabel.jumlah == 100, "Array dan Hash Table sinkron")
    penguji.cek(fitur.tabel.faktor_beban() <= 0.75, "load factor <= 0.75")
    penguji.cek_error(lambda: Bantuan("B1", "X", -5, "kg"), ValueError, "entitas menolak jumlah negatif")


def uji_antrean(penguji):
    penguji.kelompok("Fitur antrean (Queue)")
    sistem = buat_sistem()
    antrean = sistem.antrean
    penguji.cek(not berhasil(antrean.daftar("P77777")), "penerima tidak terdaftar ditolak")
    penguji.cek(berhasil(antrean.daftar("P00001")) and berhasil(antrean.daftar("P00002"))
                and berhasil(antrean.daftar("P00003")), "tiga penerima masuk antrean")
    penguji.cek(not berhasil(antrean.daftar("P00001")), "penerima dobel ditolak")
    penguji.cek(antrean.lihat_depan().id_penerima == "P00001", "terdepan = P00001")
    sistem.penerima.hapus("P00002")
    penguji.cek(antrean.layani().id_penerima == "P00001", "layani pertama = P00001 (FIFO)")
    penguji.cek(antrean.layani().id_penerima == "P00003", "penerima yang sudah dihapus dilewati")
    penguji.cek(antrean.layani() is None and len(antrean) == 0, "antrean kosong -> layani None")


def uji_distribusi(penguji):
    penguji.kelompok("Fitur distribusi (Linked List + Stack)")
    fitur = buat_sistem().distribusi
    awal = len(fitur)
    penguji.cek(fitur.koreksi_terakhir()[0] is False, "koreksi tanpa aksi ditolak")
    penguji.cek(not berhasil(fitur.catat("P77777", "B00001")), "catat dengan penerima tidak ada ditolak")
    penguji.cek(not berhasil(fitur.catat("P00001", "B77777")), "catat dengan bantuan tidak ada ditolak")
    penguji.cek(berhasil(fitur.catat("P00001", "B00001", "2026-11-12")) and len(fitur) == awal + 1,
                "catat distribusi menambah riwayat")
    id_baru = f"D{awal + 1:05d}"
    penguji.cek(fitur.cari(id_baru).status == "Diproses", "status awal Diproses")
    penguji.cek(berhasil(fitur.selesaikan(id_baru)) and fitur.cari(id_baru).status == "Selesai",
                "selesaikan distribusi")
    penguji.cek(not berhasil(fitur.selesaikan(id_baru)), "status sama ditolak")
    penguji.cek(not berhasil(fitur.ubah_status(id_baru, "Hilang")), "status tidak valid ditolak")
    penguji.cek(berhasil(fitur.batalkan(id_baru)) and fitur.cari(id_baru).status == "Dibatalkan",
                "batalkan distribusi")
    penguji.cek(berhasil(fitur.koreksi_terakhir()) and fitur.cari(id_baru).status == "Selesai",
                "undo pertama: kembali ke Selesai (LIFO)")
    penguji.cek(berhasil(fitur.koreksi_terakhir()) and fitur.cari(id_baru).status == "Diproses",
                "undo kedua: kembali ke Diproses")
    penguji.cek(berhasil(fitur.koreksi_terakhir()) and fitur.cari(id_baru) is None and len(fitur) == awal,
                "undo ketiga: pencatatan dibatalkan")
    penguji.cek(not berhasil(fitur.koreksi_terakhir()), "tumpukan habis, koreksi ditolak")
    fitur.catat("P00001", "B00002")
    fitur.catat("P00001", "B00003")
    penguji.cek(len(fitur.riwayat_penerima("P00001")) >= 2, "riwayat per penerima terisi")
    semua_id = ke_teks(fitur.riwayat, "id_distribusi")
    penguji.cek(all(semua_id.count(kode) == 1 for kode in semua_id), "semua ID distribusi unik")


def uji_posko(penguji):
    penguji.kelompok("Fitur posko & relawan (Graph)")
    fitur = buat_sistem().posko
    penguji.cek("Tidak berarah" in fitur.graph.jenis_graph() and "berbobot" in fitur.graph.jenis_graph()
                and "tidak berbobot" not in fitur.graph.jenis_graph(), "graph utama tidak berarah dan berbobot")
    penguji.cek(fitur.terhubung("K01", "K05") is True, "K01 dan K05 terhubung")
    penguji.cek(fitur.terhubung("K01", "K99") is None, "posko tidak ada -> None")
    penguji.cek(len(fitur.telusuri_bfs("K01")) == len(fitur.telusuri_dfs("K01")) == 10,
                "BFS dan DFS menjangkau 10 posko")
    penguji.cek(berhasil(fitur.tambah_posko(Posko("K11", "Posko Baru", "Uji"))), "tambah posko")
    penguji.cek(not berhasil(fitur.tambah_posko(Posko("K11", "Kembar", "Uji"))), "posko kembar ditolak")
    penguji.cek(fitur.terhubung("K01", "K11") is False, "posko baru terpencil: tidak terhubung")
    penguji.cek(not berhasil(fitur.tambah_jalur("K11", "K01", 0)), "jarak 0 ditolak")
    penguji.cek(berhasil(fitur.tambah_jalur("K11", "K01", 7)), "tambah jalur")
    penguji.cek(fitur.terhubung("K05", "K11") is True, "setelah jalur, K05 menjangkau K11")
    penguji.cek(not berhasil(fitur.tambah_relawan(Relawan("R900", "Uji", "K99"))), "relawan di posko tidak ada ditolak")
    penguji.cek(berhasil(fitur.tambah_relawan(Relawan("R900", "Uji", "K11"))), "tambah relawan")
    penguji.cek(not berhasil(fitur.tambah_relawan(Relawan("R900", "Kembar", "K11"))), "relawan kembar ditolak")
    penguji.cek(len(fitur.relawan_di_posko("K11")) == 1, "relawan_di_posko benar")


def uji_validasi(penguji):
    penguji.kelompok("Validasi input menu")
    asli = builtins.input

    def isi(jawaban):
        antrean = list(jawaban)
        builtins.input = lambda pesan="": antrean.pop(0)

    try:
        isi(["abc", "0", "7"])
        penguji.cek(validasi.baca_angka("", minimum=1) == 7, "baca_angka menolak huruf dan di bawah minimum")
        isi([""])
        penguji.cek(validasi.baca_angka("", bawaan=20) == 20, "baca_angka memakai nilai bawaan")
        isi(["", "p 1", "p001"])
        penguji.cek(validasi.baca_id("") == "P001", "baca_id menolak kosong/spasi dan membesarkan huruf")
        isi(["", "Budi"])
        penguji.cek(validasi.baca_teks("") == "Budi", "baca_teks menolak kosong")
        isi(["2026-13-45", "12-11-2026", "2026-11-12"])
        penguji.cek(validasi.baca_tanggal("") == "2026-11-12", "baca_tanggal menolak format salah")
        isi([""])
        penguji.cek(validasi.baca_tanggal("") is None, "baca_tanggal kosong -> None")
        isi(["x", "y"])
        penguji.cek(validasi.baca_ya_tidak("") is True, "baca_ya_tidak menolak selain y/t")
        isi(["9", "3"])
        penguji.cek(validasi.baca_pilihan("", 5) == 3, "baca_pilihan menolak di luar rentang")
    finally:
        builtins.input = asli


def main():
    penguji = Penguji("Pengujian fitur")
    for uji in [uji_muat_data, uji_penerima, uji_bantuan, uji_antrean,
                uji_distribusi, uji_posko, uji_validasi]:
        uji(penguji)
    return penguji.ringkasan()


if __name__ == "__main__":
    main()
