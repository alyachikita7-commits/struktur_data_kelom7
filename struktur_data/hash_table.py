from struktur_data.linked_list import LinkedList


class HashTable:
    BATAS_FAKTOR_BEBAN = 0.75

    def __init__(self, kapasitas=5, nama_kunci="id_bantuan"):
        self.kapasitas = kapasitas
        self.nama_kunci = nama_kunci
        self.jumlah = 0
        self.jumlah_tabrakan = 0
        self.jumlah_resize = 0
        self.ember = [None] * kapasitas

    def _kunci(self, data):
        return getattr(data, self.nama_kunci)

    def fungsi_hash(self, kunci, kapasitas=None):
        if kapasitas is None:
            kapasitas = self.kapasitas
        nilai = 0
        for karakter in kunci:
            nilai = nilai * 31 + ord(karakter)
        return nilai % kapasitas

    def faktor_beban(self):
        return self.jumlah / self.kapasitas

    def insert(self, data):
        kunci = self._kunci(data)
        if self.search(kunci) is not None:
            return False
        indeks = self.fungsi_hash(kunci)
        if self.ember[indeks] is None:
            self.ember[indeks] = LinkedList()
        else:
            self.jumlah_tabrakan += 1
        self.ember[indeks].tambah_belakang(data)
        self.jumlah += 1
        if self.faktor_beban() > self.BATAS_FAKTOR_BEBAN:
            self._resize()
        return True

    def search(self, kunci):
        indeks = self.fungsi_hash(kunci)
        if self.ember[indeks] is None:
            return None
        return self.ember[indeks].cari(self.nama_kunci, kunci)

    def delete(self, kunci):
        indeks = self.fungsi_hash(kunci)
        if self.ember[indeks] is None:
            return False
        berhasil = self.ember[indeks].hapus(self.nama_kunci, kunci)
        if berhasil:
            self.jumlah -= 1
        return berhasil

    def _resize(self):
        kapasitas_baru = self.kapasitas * 2
        ember_baru = [None] * kapasitas_baru
        for rantai in self.ember:
            if rantai is None:
                continue
            for data in rantai:
                indeks = self.fungsi_hash(self._kunci(data), kapasitas_baru)
                if ember_baru[indeks] is None:
                    ember_baru[indeks] = LinkedList()
                ember_baru[indeks].tambah_belakang(data)
        self.ember = ember_baru
        self.kapasitas = kapasitas_baru
        self.jumlah_resize += 1

    def tampilkan(self):
        for indeks in range(self.kapasitas):
            rantai = self.ember[indeks]
            if rantai is None or len(rantai) == 0:
                print(f"[{indeks:2}] (kosong)")
            else:
                teks = ""
                for data in rantai:
                    teks += self._kunci(data) + " -> "
                print(f"[{indeks:2}] {teks}None")

    def __len__(self):
        return self.jumlah
