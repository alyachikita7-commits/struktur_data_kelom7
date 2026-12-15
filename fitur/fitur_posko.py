from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.graph_posko import GraphPosko


class FiturPosko:
    def __init__(self):
        self.graph = GraphPosko(berarah=False, berbobot=True)
        self.daftar_relawan = ArrayDinamis()

    def muat(self, daftar_posko, daftar_jalur, daftar_relawan):
        for posko in daftar_posko:
            self.graph.tambah_simpul(posko)
        for id_asal, id_tujuan, jarak in daftar_jalur:
            self.graph.tambah_sisi(id_asal, id_tujuan, jarak)
        for relawan in daftar_relawan:
            self.daftar_relawan.tambah(relawan)

    def tambah_posko(self, posko):
        if not self.graph.tambah_simpul(posko):
            return False, f"Posko {posko.id_posko} sudah terdaftar"
        return True, f"Posko {posko.id_posko} berhasil ditambahkan"

    def tambah_jalur(self, id_asal, id_tujuan, jarak):
        if jarak <= 0:
            return False, "Jarak harus lebih dari 0"
        if not self.graph.tambah_sisi(id_asal, id_tujuan, jarak):
            return False, "Jalur gagal ditambahkan (posko tidak ada, kembar, atau sama)"
        return True, f"Jalur {id_asal} - {id_tujuan} ({jarak} km) berhasil ditambahkan"

    def telusuri_bfs(self, id_awal):
        return self.graph.bfs(id_awal)

    def telusuri_dfs(self, id_awal):
        return self.graph.dfs(id_awal)

    def terhubung(self, id_asal, id_tujuan):
        hasil = self.graph.bfs(id_asal)
        if hasil is None or self.graph.cari_posko(id_tujuan) is None:
            return None
        for id_posko in hasil:
            if id_posko == id_tujuan:
                return True
        return False

    def tambah_relawan(self, relawan):
        if self.graph.cari_posko(relawan.id_posko) is None:
            return False, f"Posko {relawan.id_posko} tidak ditemukan"
        if self.daftar_relawan.cari("id_relawan", relawan.id_relawan) != -1:
            return False, f"Relawan {relawan.id_relawan} sudah terdaftar"
        self.daftar_relawan.tambah(relawan)
        return True, f"Relawan {relawan.id_relawan} berhasil ditambahkan"

    def relawan_di_posko(self, id_posko):
        hasil = ArrayDinamis()
        for relawan in self.daftar_relawan:
            if relawan.id_posko == id_posko:
                hasil.tambah(relawan)
        return hasil

    def tampilkan_jaringan(self):
        print(f"Jenis graph: {self.graph.jenis_graph()}")
        self.graph.tampilkan()

    @staticmethod
    def rangkai(daftar_id):
        teks = ""
        for id_posko in daftar_id:
            teks += id_posko + " -> "
        return teks[:-4]
