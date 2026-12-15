from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.linked_list import LinkedList
from struktur_data.antrean import Antrean


class Sisi:
    def __init__(self, tujuan, bobot):
        self.tujuan = tujuan
        self.bobot = bobot


class SimpulGraph:
    def __init__(self, data):
        self.data = data
        self.id_posko = data.id_posko
        self.tetangga = LinkedList()


class GraphPosko:
    def __init__(self, berarah=False, berbobot=False):
        self.berarah = berarah
        self.berbobot = berbobot
        self.daftar_simpul = ArrayDinamis()
        self.jumlah_sisi = 0

    def jenis_graph(self):
        arah = "Berarah" if self.berarah else "Tidak berarah"
        bobot = "berbobot" if self.berbobot else "tidak berbobot"
        return f"{arah}, {bobot}"

    def tambah_simpul(self, posko):
        if self.daftar_simpul.cari("id_posko", posko.id_posko) != -1:
            return False
        self.daftar_simpul.tambah(SimpulGraph(posko))
        return True

    def tambah_sisi(self, id_asal, id_tujuan, bobot=1):
        asal = self.daftar_simpul.cari("id_posko", id_asal)
        tujuan = self.daftar_simpul.cari("id_posko", id_tujuan)
        if asal == -1 or tujuan == -1 or asal == tujuan:
            return False
        if not self.berbobot:
            bobot = 1
        tetangga_asal = self.daftar_simpul.ambil(asal).tetangga
        if tetangga_asal.cari("tujuan", tujuan) is not None:
            return False
        tetangga_asal.tambah_belakang(Sisi(tujuan, bobot))
        if not self.berarah:
            self.daftar_simpul.ambil(tujuan).tetangga.tambah_belakang(Sisi(asal, bobot))
        self.jumlah_sisi += 1
        return True

    def hapus_sisi(self, id_asal, id_tujuan):
        asal = self.daftar_simpul.cari("id_posko", id_asal)
        tujuan = self.daftar_simpul.cari("id_posko", id_tujuan)
        if asal == -1 or tujuan == -1:
            return False
        berhasil = self.daftar_simpul.ambil(asal).tetangga.hapus("tujuan", tujuan)
        if berhasil and not self.berarah:
            self.daftar_simpul.ambil(tujuan).tetangga.hapus("tujuan", asal)
        if berhasil:
            self.jumlah_sisi -= 1
        return berhasil

    def cari_posko(self, id_posko):
        indeks = self.daftar_simpul.cari("id_posko", id_posko)
        if indeks == -1:
            return None
        return self.daftar_simpul.ambil(indeks).data

    def bfs(self, id_awal):
        awal = self.daftar_simpul.cari("id_posko", id_awal)
        if awal == -1:
            return None
        sudah_dikunjungi = [False] * len(self.daftar_simpul)
        hasil = ArrayDinamis()
        antrean = Antrean()
        antrean.enqueue(awal)
        sudah_dikunjungi[awal] = True
        while not antrean.kosong():
            sekarang = antrean.dequeue()
            simpul = self.daftar_simpul.ambil(sekarang)
            hasil.tambah(simpul.id_posko)
            for sisi in simpul.tetangga:
                if not sudah_dikunjungi[sisi.tujuan]:
                    sudah_dikunjungi[sisi.tujuan] = True
                    antrean.enqueue(sisi.tujuan)
        return hasil

    def dfs(self, id_awal):
        awal = self.daftar_simpul.cari("id_posko", id_awal)
        if awal == -1:
            return None
        sudah_dikunjungi = [False] * len(self.daftar_simpul)
        hasil = ArrayDinamis()
        self._dfs(awal, sudah_dikunjungi, hasil)
        return hasil

    def _dfs(self, sekarang, sudah_dikunjungi, hasil):
        sudah_dikunjungi[sekarang] = True
        simpul = self.daftar_simpul.ambil(sekarang)
        hasil.tambah(simpul.id_posko)
        for sisi in simpul.tetangga:
            if not sudah_dikunjungi[sisi.tujuan]:
                self._dfs(sisi.tujuan, sudah_dikunjungi, hasil)

    def tampilkan(self):
        for simpul in self.daftar_simpul:
            teks = ""
            for sisi in simpul.tetangga:
                id_tujuan = self.daftar_simpul.ambil(sisi.tujuan).id_posko
                if self.berbobot:
                    teks += f" -> {id_tujuan}({sisi.bobot})"
                else:
                    teks += f" -> {id_tujuan}"
            print(f"{simpul.id_posko}{teks if teks else ' -> (tidak ada tetangga)'}")

    def __len__(self):
        return len(self.daftar_simpul)
