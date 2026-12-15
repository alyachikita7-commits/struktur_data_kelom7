class ArrayDinamis:
    def __init__(self, kapasitas=4):
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.isi = [None] * kapasitas

    def _perbesar(self):
        kapasitas_baru = self.kapasitas * 2
        isi_baru = [None] * kapasitas_baru
        for i in range(self.jumlah):
            isi_baru[i] = self.isi[i]
        self.isi = isi_baru
        self.kapasitas = kapasitas_baru

    def tambah(self, data):
        if self.jumlah == self.kapasitas:
            self._perbesar()
        self.isi[self.jumlah] = data
        self.jumlah += 1

    def ambil(self, indeks):
        if indeks < 0 or indeks >= self.jumlah:
            raise IndexError("Indeks di luar batas")
        return self.isi[indeks]

    def ubah(self, indeks, data_baru):
        if indeks < 0 or indeks >= self.jumlah:
            raise IndexError("Indeks di luar batas")
        self.isi[indeks] = data_baru

    def hapus(self, indeks):
        if indeks < 0 or indeks >= self.jumlah:
            raise IndexError("Indeks di luar batas")
        data_dihapus = self.isi[indeks]
        for i in range(indeks, self.jumlah - 1):
            self.isi[i] = self.isi[i + 1]
        self.isi[self.jumlah - 1] = None
        self.jumlah -= 1
        return data_dihapus

    def cari(self, nama_atribut, nilai):
        for i in range(self.jumlah):
            if getattr(self.isi[i], nama_atribut) == nilai:
                return i
        return -1

    def tampilkan(self):
        for i in range(self.jumlah):
            print(f"[{i}] {self.isi[i]}")

    def __len__(self):
        return self.jumlah

    def __iter__(self):
        for i in range(self.jumlah):
            yield self.isi[i]
