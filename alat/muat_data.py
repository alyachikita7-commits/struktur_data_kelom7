import csv
import os

from alat.buat_data_uji import FOLDER_DATA
from entitas.penerima import Penerima
from entitas.bantuan import Bantuan
from entitas.distribusi import Distribusi
from entitas.relawan import Relawan
from entitas.posko import Posko
from struktur_data.array_dinamis import ArrayDinamis


def _baca_baris(nama_file):
    jalur = os.path.join(FOLDER_DATA, nama_file)
    with open(jalur, newline="", encoding="utf-8") as berkas:
        for baris in csv.DictReader(berkas):
            yield baris


def muat_penerima(nama_file="penerima_100.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah(Penerima(b["id_penerima"], b["nama"], int(b["jumlah_keluarga"]), b["lokasi"]))
    return hasil


def muat_bantuan(nama_file="bantuan_100.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah(Bantuan(b["id_bantuan"], b["jenis"], int(b["jumlah"]), b["satuan"]))
    return hasil


def muat_posko(nama_file="posko.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah(Posko(b["id_posko"], b["nama"], b["lokasi"]))
    return hasil


def muat_jalur_posko(nama_file="jalur_posko.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah((b["id_asal"], b["id_tujuan"], int(b["jarak_km"])))
    return hasil


def muat_relawan(nama_file="relawan.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah(Relawan(b["id_relawan"], b["nama"], b["id_posko"]))
    return hasil


def muat_distribusi(nama_file="distribusi.csv"):
    hasil = ArrayDinamis()
    for b in _baca_baris(nama_file):
        hasil.tambah(Distribusi(b["id_distribusi"], b["id_penerima"], b["id_bantuan"],
                                b["tanggal"], b["status"]))
    return hasil
