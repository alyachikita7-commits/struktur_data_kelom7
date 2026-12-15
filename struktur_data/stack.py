from struktur_data.linked_list import Simpul


class Stack:
    def __init__(self):
        self.atas = None
        self.jumlah = 0

    def kosong(self):
        return self.atas is None

    def push(self, data):
        simpul_baru = Simpul(data)
        simpul_baru.berikutnya = self.atas
        self.atas = simpul_baru
        self.jumlah += 1

    def pop(self):
        if self.kosong():
            return None
        data = self.atas.data
        self.atas = self.atas.berikutnya
        self.jumlah -= 1
        return data

    def peek(self):
        if self.kosong():
            return None
        return self.atas.data

    def tampilkan(self):
        simpul = self.atas
        while simpul is not None:
            print(f"| {simpul.data} |")
            simpul = simpul.berikutnya

    def __len__(self):
        return self.jumlah
