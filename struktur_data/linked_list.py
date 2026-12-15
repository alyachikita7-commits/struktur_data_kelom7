class Simpul:
    def __init__(self, data):
        self.data = data
        self.berikutnya = None


class LinkedList:
    def __init__(self):
        self.kepala = None
        self.ekor = None
        self.jumlah = 0

    def tambah_depan(self, data):
        simpul_baru = Simpul(data)
        simpul_baru.berikutnya = self.kepala
        self.kepala = simpul_baru
        if self.ekor is None:
            self.ekor = simpul_baru
        self.jumlah += 1

    def tambah_belakang(self, data):
        simpul_baru = Simpul(data)
        if self.kepala is None:
            self.kepala = simpul_baru
        else:
            self.ekor.berikutnya = simpul_baru
        self.ekor = simpul_baru
        self.jumlah += 1

    def cari(self, nama_atribut, nilai):
        simpul = self.kepala
        while simpul is not None:
            if getattr(simpul.data, nama_atribut) == nilai:
                return simpul.data
            simpul = simpul.berikutnya
        return None

    def hapus(self, nama_atribut, nilai):
        sebelumnya = None
        simpul = self.kepala
        while simpul is not None:
            if getattr(simpul.data, nama_atribut) == nilai:
                if sebelumnya is None:
                    self.kepala = simpul.berikutnya
                else:
                    sebelumnya.berikutnya = simpul.berikutnya
                if simpul is self.ekor:
                    self.ekor = sebelumnya
                self.jumlah -= 1
                return True
            sebelumnya = simpul
            simpul = simpul.berikutnya
        return False

    def tampilkan(self):
        simpul = self.kepala
        nomor = 1
        while simpul is not None:
            print(f"{nomor}. {simpul.data}")
            simpul = simpul.berikutnya
            nomor += 1

    def __len__(self):
        return self.jumlah

    def __iter__(self):
        simpul = self.kepala
        while simpul is not None:
            yield simpul.data
            simpul = simpul.berikutnya
