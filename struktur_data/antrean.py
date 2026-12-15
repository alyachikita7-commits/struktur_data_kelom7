from struktur_data.linked_list import Simpul


class Antrean:
    def __init__(self):
        self.depan = None
        self.belakang = None
        self.jumlah = 0

    def kosong(self):
        return self.depan is None

    def enqueue(self, data):
        simpul_baru = Simpul(data)
        if self.belakang is None:
            self.depan = simpul_baru
        else:
            self.belakang.berikutnya = simpul_baru
        self.belakang = simpul_baru
        self.jumlah += 1

    def dequeue(self):
        if self.kosong():
            return None
        data = self.depan.data
        self.depan = self.depan.berikutnya
        if self.depan is None:
            self.belakang = None
        self.jumlah -= 1
        return data

    def peek(self):
        if self.kosong():
            return None
        return self.depan.data

    def berisi(self, data):
        simpul = self.depan
        while simpul is not None:
            if simpul.data == data:
                return True
            simpul = simpul.berikutnya
        return False

    def tampilkan(self):
        simpul = self.depan
        nomor = 1
        while simpul is not None:
            print(f"{nomor}. {simpul.data}")
            simpul = simpul.berikutnya
            nomor += 1

    def __len__(self):
        return self.jumlah
