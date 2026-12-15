from demo.demo_4_graph import demo_variasi_graph
from entitas.bantuan import Bantuan
from entitas.penerima import Penerima
from entitas.posko import Posko
from entitas.relawan import Relawan
from fitur.fitur_bantuan import FiturBantuan
from fitur.fitur_posko import FiturPosko
from fitur.sistem_bencana import SistemBencana
from pengujian import uji_fitur, uji_struktur_data
from ukur_kinerja.ukur_waktu import jalankan_pengukuran
from menu.validasi import (garis, lapor, jeda, baca_teks, baca_id, baca_angka,
                           baca_pilihan, baca_tanggal, baca_ya_tidak)

BATAS_TINGGI_REKURSI = 900


class MenuUtama:
    def __init__(self):
        self.sistem = SistemBencana()
        self.sistem.muat_data_awal(100)

    def jalankan(self):
        pilihan = [
            ("Layanan Petugas", self.menu_petugas),
            ("Admin", self.menu_admin),
        ]
        while True:
            garis("SISTEM MANAJEMEN PENANGGULANGAN BENCANA")
            self._tampilkan_ringkasan()
            for nomor, (nama, _) in enumerate(pilihan, start=1):
                print(f"{nomor}. {nama}")
            print("0. Keluar")
            nomor = baca_pilihan("Pilih menu: ", len(pilihan))
            if nomor == 0:
                print("Terima kasih, program selesai.")
                return
            pilihan[nomor - 1][1]()

    def _tampilkan_ringkasan(self):
        sistem = self.sistem
        print(f"Data: {len(sistem.penerima)} penerima | {len(sistem.bantuan)} bantuan | "
              f"{len(sistem.distribusi)} distribusi | {len(sistem.posko.graph)} posko | "
              f"{len(sistem.posko.daftar_relawan)} relawan")
        print(f"Antrean: {len(sistem.antrean)} orang\n")

    def _jalankan_submenu(self, judul, pilihan, pakai_jeda=True):
        while True:
            garis(judul)
            for nomor, (nama, _) in enumerate(pilihan, start=1):
                print(f"{nomor}. {nama}")
            print("0. Kembali")
            nomor = baca_pilihan("Pilih menu: ", len(pilihan))
            if nomor == 0:
                return
            print()
            pilihan[nomor - 1][1]()
            if pakai_jeda:
                jeda()

    def _tanya_batas(self):
        return baca_angka("Tampilkan berapa data? (Enter = 20): ", minimum=1, bawaan=20)

    def _ukur_kinerja(self):
        if baca_ya_tidak("Sertakan ukuran 10.000 record? (butuh beberapa detik)"):
            jalankan_pengukuran([100, 1000, 10000])
        else:
            jalankan_pengukuran([100, 1000])

    def _jalankan_pengujian(self):
        lulus_struktur = uji_struktur_data.main()
        lulus_fitur = uji_fitur.main()
        print("\nSEMUA PENGUJIAN LULUS" if lulus_struktur and lulus_fitur
              else "\nADA PENGUJIAN YANG GAGAL")

    def _muat_ulang(self):
        ukuran = baca_angka("Ukuran data (100 / 1000 / 10000, Enter = 100): ", bawaan=100)
        if ukuran not in (100, 1000, 10000):
            print("Ukuran harus 100, 1000, atau 10000")
            return
        if not baca_ya_tidak("Perubahan data saat ini akan hilang. Lanjut?"):
            return
        self.sistem = SistemBencana()
        self.sistem.muat_data_awal(ukuran)
        print(f"Data uji {ukuran} record berhasil dimuat")

    # ---------- Peragaan Struktur Data ----------

    def menu_peragaan(self):
        self._jalankan_submenu("PERAGAAN STRUKTUR DATA", [
            ("Tiga traversal BST (preorder, inorder, postorder)", self._traversal_bst),
            ("Tampilkan bentuk pohon BST (maks 31 data)", self._tampilkan_pohon),
            ("Info BST (jumlah simpul, tinggi)", self._info_bst),
            ("Info Hash Table (load factor, tabrakan, resize)", self._info_tabel),
            ("Tampilkan isi Hash Table (kapasitas maks 40)", self._tampilkan_tabel),
            ("Demo collision & resizing (tabel kecil)", self._demo_hash_kecil),
            ("Ilustrasi variasi graph (berarah / berbobot)", demo_variasi_graph),
        ])

    # ---------- Menu Petugas & Admin ----------

    def menu_petugas(self):
        self._jalankan_submenu("LAYANAN PETUGAS", [
            ("Data Penerima", self.menu_penerima),
            ("Data Bantuan", self.menu_bantuan),
            ("Antrean Penerima", self.menu_antrean),
            ("Distribusi Bantuan", self.menu_distribusi),
            ("Posko & Relawan", self.menu_posko),
        ], pakai_jeda=False)

    def menu_admin(self):
        pilihan = [
            ("Peragaan Struktur Data", self.menu_peragaan, False),
            ("Pengukuran kinerja & analisis kompleksitas", self._ukur_kinerja, True),
            ("Pengujian otomatis (struktur data & fitur)", self._jalankan_pengujian, True),
            ("Muat ulang data uji (100 / 1.000 / 10.000)", self._muat_ulang, True),
        ]
        while True:
            garis("MENU ADMIN")
            for nomor, (nama, _, _) in enumerate(pilihan, start=1):
                print(f"{nomor}. {nama}")
            print("0. Kembali")
            nomor = baca_pilihan("Pilih menu: ", len(pilihan))
            if nomor == 0:
                return
            print()
            _, aksi, perlu_jeda = pilihan[nomor - 1]
            aksi()
            if perlu_jeda:
                jeda()

    @staticmethod
    def _rangkai_id(daftar, nama_atribut, batas):
        teks = ""
        for nomor, data in enumerate(daftar, start=1):
            if nomor > batas:
                return teks + f"... (+{len(daftar) - batas} lainnya)"
            teks += getattr(data, nama_atribut) + " "
        return teks

    # ---------- Penerima ----------

    def menu_penerima(self):
        self._jalankan_submenu("DATA PENERIMA", [
            ("Tampilkan semua (urutan masuk)", self._tampilkan_penerima),
            ("Tampilkan urut ID", self._tampilkan_penerima_urut),
            ("Tambah penerima", self._tambah_penerima),
            ("Cari penerima berdasarkan ID", self._cari_penerima),
            ("Ubah penerima", self._ubah_penerima),
            ("Hapus penerima", self._hapus_penerima),
        ])

    def _tampilkan_penerima(self):
        self.sistem.penerima.tampilkan_semua(self._tanya_batas())

    def _tampilkan_penerima_urut(self):
        self.sistem.penerima.tampilkan_urut(self._tanya_batas())

    def _tambah_penerima(self):
        id_penerima = baca_id("ID penerima (contoh P00101): ")
        nama = baca_teks("Nama / kode penerima: ")
        jumlah_keluarga = baca_angka("Jumlah anggota keluarga: ", minimum=1)
        lokasi = baca_teks("Lokasi: ")
        lapor(self.sistem.penerima.tambah(Penerima(id_penerima, nama, jumlah_keluarga, lokasi)))

    def _cari_penerima(self):
        id_penerima = baca_id("ID penerima: ")
        penerima = self.sistem.penerima.cari(id_penerima)
        print(penerima if penerima else f"Penerima {id_penerima} tidak ditemukan")
        print(f"Langkah pencarian di BST: {self.sistem.penerima.pohon.langkah_terakhir}")

    def _ubah_penerima(self):
        id_penerima = baca_id("ID penerima yang diubah: ")
        if self.sistem.penerima.cari(id_penerima) is None:
            print(f"Penerima {id_penerima} tidak ditemukan")
            return
        nama = baca_teks("Nama baru: ")
        jumlah_keluarga = baca_angka("Jumlah anggota keluarga baru: ", minimum=1)
        lokasi = baca_teks("Lokasi baru: ")
        lapor(self.sistem.penerima.ubah(id_penerima, nama, jumlah_keluarga, lokasi))

    def _hapus_penerima(self):
        id_penerima = baca_id("ID penerima yang dihapus: ")
        if baca_ya_tidak(f"Yakin hapus {id_penerima}?"):
            lapor(self.sistem.penerima.hapus(id_penerima))

    def _traversal_bst(self):
        pohon = self.sistem.penerima.pohon
        if len(pohon) == 0:
            print("Pohon kosong")
            return
        if pohon.tinggi() > BATAS_TINGGI_REKURSI:
            print("Pohon terlalu miring (tinggi > 900), traversal rekursif tidak aman")
            return
        batas = baca_angka("Tampilkan berapa ID pertama? (Enter = 10): ", minimum=1, bawaan=10)
        hasil = [
            ("Preorder  (akar, kiri, kanan)", pohon.preorder()),
            ("Inorder   (kiri, akar, kanan) -> terurut", pohon.inorder()),
            ("Postorder (kiri, kanan, akar)", pohon.postorder()),
        ]
        for nama, daftar in hasil:
            print(f"\n{nama}:")
            print(self._rangkai_id(daftar, "id_penerima", batas))

    def _tampilkan_pohon(self):
        self.sistem.penerima.tampilkan_pohon()

    def _info_bst(self):
        pohon = self.sistem.penerima.pohon
        print(f"Jumlah simpul : {len(pohon)}")
        print(f"Tinggi pohon  : {pohon.tinggi()}")

    # ---------- Bantuan ----------

    def menu_bantuan(self):
        self._jalankan_submenu("DATA BANTUAN", [
            ("Tampilkan semua bantuan", self._tampilkan_bantuan),
            ("Tambah bantuan", self._tambah_bantuan),
            ("Cari bantuan berdasarkan ID", self._cari_bantuan),
            ("Ubah jumlah bantuan", self._ubah_bantuan),
            ("Hapus bantuan", self._hapus_bantuan),
        ])

    def _tampilkan_bantuan(self):
        self.sistem.bantuan.tampilkan_semua(self._tanya_batas())

    def _tambah_bantuan(self):
        id_bantuan = baca_id("ID bantuan (contoh B00101): ")
        jenis = baca_teks("Jenis bantuan: ")
        jumlah = baca_angka("Jumlah: ", minimum=0)
        satuan = baca_teks("Satuan: ")
        lapor(self.sistem.bantuan.tambah(Bantuan(id_bantuan, jenis, jumlah, satuan)))

    def _cari_bantuan(self):
        id_bantuan = baca_id("ID bantuan: ")
        tabel = self.sistem.bantuan.tabel
        print(f"Fungsi hash: {id_bantuan} -> ember [{tabel.fungsi_hash(id_bantuan)}] "
              f"dari {tabel.kapasitas} ember")
        bantuan = self.sistem.bantuan.cari(id_bantuan)
        print(bantuan if bantuan else f"Bantuan {id_bantuan} tidak ditemukan")

    def _ubah_bantuan(self):
        id_bantuan = baca_id("ID bantuan: ")
        if self.sistem.bantuan.cari(id_bantuan) is None:
            print(f"Bantuan {id_bantuan} tidak ditemukan")
            return
        jumlah_baru = baca_angka("Jumlah baru: ", minimum=0)
        lapor(self.sistem.bantuan.ubah_jumlah(id_bantuan, jumlah_baru))

    def _hapus_bantuan(self):
        id_bantuan = baca_id("ID bantuan yang dihapus: ")
        if baca_ya_tidak(f"Yakin hapus {id_bantuan}?"):
            lapor(self.sistem.bantuan.hapus(id_bantuan))

    def _info_tabel(self):
        self.sistem.bantuan.info_tabel()

    def _tampilkan_tabel(self):
        self.sistem.bantuan.tampilkan_tabel()

    def _demo_hash_kecil(self):
        sumber = self.sistem.bantuan.daftar
        jumlah = min(20, len(sumber))
        if jumlah < 2:
            print("Data bantuan terlalu sedikit untuk demo")
            return
        kecil = FiturBantuan()
        print(f"Tabel baru kapasitas {kecil.tabel.kapasitas}, batas load factor "
              f"{kecil.tabel.BATAS_FAKTOR_BEBAN}. Memasukkan {jumlah} bantuan satu per satu")
        print("(nomor ember = posisi saat data dimasukkan, sebelum resize)\n")
        for nomor in range(jumlah):
            bantuan = sumber.ambil(nomor)
            tabel = kecil.tabel
            tabrakan_lama = tabel.jumlah_tabrakan
            resize_lama = tabel.jumlah_resize
            indeks = tabel.fungsi_hash(bantuan.id_bantuan)
            kecil.tambah(bantuan)
            catatan = ""
            if tabel.jumlah_tabrakan > tabrakan_lama:
                catatan += "  <- TABRAKAN (chaining)"
            if tabel.jumlah_resize > resize_lama:
                catatan += f"  <- RESIZE jadi {tabel.kapasitas} ember"
            print(f"{bantuan.id_bantuan} -> ember [{indeks:2}] | n={tabel.jumlah:2} "
                  f"m={tabel.kapasitas:2} LF={tabel.faktor_beban():.2f}{catatan}")
        print("\nIsi tabel akhir:")
        kecil.tampilkan_tabel()

    # ---------- Antrean ----------

    def menu_antrean(self):
        self._jalankan_submenu("ANTREAN PENERIMA", [
            ("Daftarkan penerima ke antrean", self._daftar_antrean),
            ("Layani antrean & salurkan bantuan", self._layani_dan_salurkan),
            ("Layani penerima terdepan", self._layani_antrean),
            ("Lihat penerima terdepan", self._lihat_depan_antrean),
            ("Tampilkan antrean", self._tampilkan_antrean),
        ])

    def _daftar_antrean(self):
        lapor(self.sistem.antrean.daftar(baca_id("ID penerima: ")))

    def _layani_dan_salurkan(self):
        while not self.sistem.antrean.antrean.kosong():
            calon = self.sistem.antrean.lihat_depan()
            if self.sistem.penerima.cari(calon.id_penerima) is calon:
                break
            self.sistem.antrean.layani()

        penerima = self.sistem.antrean.lihat_depan()
        if penerima is None:
            print("Antrean kosong")
            return

        print(f"Penerima terdepan: {penerima}")
        id_bantuan = baca_id("ID bantuan yang disalurkan: ")
        tanggal = baca_tanggal("Tanggal YYYY-MM-DD (Enter = hari ini): ")
        berhasil, pesan = self.sistem.distribusi.catat(
            penerima.id_penerima, id_bantuan, tanggal
        )
        if not berhasil:
            lapor((False, pesan))
            return

        self.sistem.antrean.layani()
        lapor((True, f"{penerima.id_penerima} dilayani. {pesan}"))

    def _layani_antrean(self):
        penerima = self.sistem.antrean.layani()
        print(f"Dilayani: {penerima}" if penerima else "Antrean kosong")

    def _lihat_depan_antrean(self):
        penerima = self.sistem.antrean.lihat_depan()
        print(f"Terdepan: {penerima}" if penerima else "Antrean kosong")

    def _tampilkan_antrean(self):
        self.sistem.antrean.tampilkan()

    # ---------- Distribusi ----------

    def menu_distribusi(self):
        self._jalankan_submenu("DISTRIBUSI BANTUAN", [
            ("Catat distribusi baru", self._catat_distribusi),
            ("Tandai distribusi selesai", self._selesaikan_distribusi),
            ("Batalkan distribusi", self._batalkan_distribusi),
            ("Koreksi aksi terakhir (undo)", self._koreksi_distribusi),
            ("Cari distribusi berdasarkan ID", self._cari_distribusi),
            ("Riwayat distribusi per penerima", self._riwayat_penerima),
            ("Tampilkan riwayat distribusi", self._tampilkan_riwayat),
            ("Tampilkan tumpukan aksi", self._tampilkan_aksi),
        ])

    def _catat_distribusi(self):
        id_penerima = baca_id("ID penerima: ")
        id_bantuan = baca_id("ID bantuan: ")
        tanggal = baca_tanggal("Tanggal YYYY-MM-DD (Enter = hari ini): ")
        lapor(self.sistem.distribusi.catat(id_penerima, id_bantuan, tanggal))

    def _selesaikan_distribusi(self):
        lapor(self.sistem.distribusi.selesaikan(baca_id("ID distribusi: ")))

    def _batalkan_distribusi(self):
        lapor(self.sistem.distribusi.batalkan(baca_id("ID distribusi: ")))

    def _koreksi_distribusi(self):
        lapor(self.sistem.distribusi.koreksi_terakhir())

    def _cari_distribusi(self):
        id_distribusi = baca_id("ID distribusi: ")
        distribusi = self.sistem.distribusi.cari(id_distribusi)
        print(distribusi if distribusi else f"Distribusi {id_distribusi} tidak ditemukan")

    def _riwayat_penerima(self):
        id_penerima = baca_id("ID penerima: ")
        hasil = self.sistem.distribusi.riwayat_penerima(id_penerima)
        if len(hasil) == 0:
            print(f"Belum ada distribusi untuk {id_penerima}")
        for distribusi in hasil:
            print(distribusi)

    def _tampilkan_riwayat(self):
        self.sistem.distribusi.tampilkan_riwayat(self._tanya_batas())

    def _tampilkan_aksi(self):
        self.sistem.distribusi.tampilkan_aksi()

    # ---------- Posko & Relawan ----------

    def menu_posko(self):
        self._jalankan_submenu("POSKO & RELAWAN", [
            ("Tampilkan jaringan posko", self._tampilkan_jaringan),
            ("Telusuri BFS dari posko", self._telusuri_bfs),
            ("Telusuri DFS dari posko", self._telusuri_dfs),
            ("Cek keterhubungan dua posko", self._cek_terhubung),
            ("Tambah posko", self._tambah_posko),
            ("Tambah jalur antarposko", self._tambah_jalur),
            ("Tampilkan relawan di posko", self._relawan_di_posko),
            ("Tambah relawan", self._tambah_relawan),
        ])

    def _tampilkan_jaringan(self):
        self.sistem.posko.tampilkan_jaringan()

    def _telusuri_bfs(self):
        id_awal = baca_id("ID posko awal: ")
        hasil = self.sistem.posko.telusuri_bfs(id_awal)
        print("BFS:", FiturPosko.rangkai(hasil) if hasil else f"Posko {id_awal} tidak ditemukan")

    def _telusuri_dfs(self):
        id_awal = baca_id("ID posko awal: ")
        hasil = self.sistem.posko.telusuri_dfs(id_awal)
        print("DFS:", FiturPosko.rangkai(hasil) if hasil else f"Posko {id_awal} tidak ditemukan")

    def _cek_terhubung(self):
        id_asal = baca_id("ID posko asal: ")
        id_tujuan = baca_id("ID posko tujuan: ")
        hasil = self.sistem.posko.terhubung(id_asal, id_tujuan)
        if hasil is None:
            print("Salah satu posko tidak ditemukan")
        elif hasil:
            print(f"{id_asal} dan {id_tujuan} TERHUBUNG")
        else:
            print(f"{id_asal} dan {id_tujuan} TIDAK terhubung")

    def _tambah_posko(self):
        id_posko = baca_id("ID posko (contoh K09): ")
        nama = baca_teks("Nama posko: ")
        lokasi = baca_teks("Lokasi: ")
        lapor(self.sistem.posko.tambah_posko(Posko(id_posko, nama, lokasi)))

    def _tambah_jalur(self):
        id_asal = baca_id("ID posko asal: ")
        id_tujuan = baca_id("ID posko tujuan: ")
        jarak = baca_angka("Jarak (km): ", minimum=1)
        lapor(self.sistem.posko.tambah_jalur(id_asal, id_tujuan, jarak))

    def _relawan_di_posko(self):
        id_posko = baca_id("ID posko: ")
        hasil = self.sistem.posko.relawan_di_posko(id_posko)
        if len(hasil) == 0:
            print(f"Tidak ada relawan di posko {id_posko}")
        for relawan in hasil:
            print(relawan)

    def _tambah_relawan(self):
        id_relawan = baca_id("ID relawan (contoh R051): ")
        nama = baca_teks("Nama relawan: ")
        id_posko = baca_id("ID posko: ")
        lapor(self.sistem.posko.tambah_relawan(Relawan(id_relawan, nama, id_posko)))
