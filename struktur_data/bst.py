from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.antrean import Antrean


class SimpulPohon:
    def __init__(self, data):
        self.data = data
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self, nama_kunci="id_penerima"):
        self.akar = None
        self.jumlah = 0
        self.nama_kunci = nama_kunci
        self.langkah_terakhir = 0

    def _kunci(self, data):
        return getattr(data, self.nama_kunci)

    def insert(self, data):
        kunci = self._kunci(data)
        simpul_baru = SimpulPohon(data)
        if self.akar is None:
            self.akar = simpul_baru
            self.jumlah += 1
            return True
        saat_ini = self.akar
        while True:
            kunci_saat_ini = self._kunci(saat_ini.data)
            if kunci == kunci_saat_ini:
                return False
            if kunci < kunci_saat_ini:
                if saat_ini.kiri is None:
                    saat_ini.kiri = simpul_baru
                    break
                saat_ini = saat_ini.kiri
            else:
                if saat_ini.kanan is None:
                    saat_ini.kanan = simpul_baru
                    break
                saat_ini = saat_ini.kanan
        self.jumlah += 1
        return True

    def search(self, kunci):
        self.langkah_terakhir = 0
        saat_ini = self.akar
        while saat_ini is not None:
            self.langkah_terakhir += 1
            kunci_saat_ini = self._kunci(saat_ini.data)
            if kunci == kunci_saat_ini:
                return saat_ini.data
            if kunci < kunci_saat_ini:
                saat_ini = saat_ini.kiri
            else:
                saat_ini = saat_ini.kanan
        return None

    def delete(self, kunci):
        induk = None
        saat_ini = self.akar
        while saat_ini is not None and self._kunci(saat_ini.data) != kunci:
            induk = saat_ini
            if kunci < self._kunci(saat_ini.data):
                saat_ini = saat_ini.kiri
            else:
                saat_ini = saat_ini.kanan

        if saat_ini is None:
            return False

        if saat_ini.kiri is not None and saat_ini.kanan is not None:
            induk_pengganti = saat_ini
            pengganti = saat_ini.kanan
            while pengganti.kiri is not None:
                induk_pengganti = pengganti
                pengganti = pengganti.kiri
            saat_ini.data = pengganti.data
            induk = induk_pengganti
            saat_ini = pengganti

        if saat_ini.kiri is not None:
            anak = saat_ini.kiri
        else:
            anak = saat_ini.kanan

        if induk is None:
            self.akar = anak
        elif induk.kiri is saat_ini:
            induk.kiri = anak
        else:
            induk.kanan = anak
        self.jumlah -= 1
        return True

    def preorder(self):
        hasil = ArrayDinamis()
        self._preorder(self.akar, hasil)
        return hasil

    def _preorder(self, simpul, hasil):
        if simpul is None:
            return
        hasil.tambah(simpul.data)
        self._preorder(simpul.kiri, hasil)
        self._preorder(simpul.kanan, hasil)

    def inorder(self):
        hasil = ArrayDinamis()
        self._inorder(self.akar, hasil)
        return hasil

    def _inorder(self, simpul, hasil):
        if simpul is None:
            return
        self._inorder(simpul.kiri, hasil)
        hasil.tambah(simpul.data)
        self._inorder(simpul.kanan, hasil)

    def postorder(self):
        hasil = ArrayDinamis()
        self._postorder(self.akar, hasil)
        return hasil

    def _postorder(self, simpul, hasil):
        if simpul is None:
            return
        self._postorder(simpul.kiri, hasil)
        self._postorder(simpul.kanan, hasil)
        hasil.tambah(simpul.data)

    def tinggi(self):
        if self.akar is None:
            return 0
        antrean = Antrean()
        antrean.enqueue(self.akar)
        tinggi = 0
        while not antrean.kosong():
            for _ in range(len(antrean)):
                simpul = antrean.dequeue()
                if simpul.kiri is not None:
                    antrean.enqueue(simpul.kiri)
                if simpul.kanan is not None:
                    antrean.enqueue(simpul.kanan)
            tinggi += 1
        return tinggi

    def tampilkan_pohon(self):
        if self.akar is None:
            print("(pohon kosong)")
            return
        self._cetak(self.akar, 0)

    def _cetak(self, simpul, kedalaman):
        if simpul is None:
            return
        self._cetak(simpul.kanan, kedalaman + 1)
        awalan = "    " * kedalaman
        if kedalaman > 0:
            awalan += "└── "
        print(awalan + str(self._kunci(simpul.data)))
        self._cetak(simpul.kiri, kedalaman + 1)

    def __len__(self):
        return self.jumlah
