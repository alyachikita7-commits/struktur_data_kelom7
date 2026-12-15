import time


def ukur(fungsi):
    mulai = time.perf_counter()
    fungsi()
    return time.perf_counter() - mulai


def ukur_bangun(fungsi_bangun, ulangi=3):
    terbaik = None
    hasil = None
    for _ in range(ulangi):
        mulai = time.perf_counter()
        hasil = fungsi_bangun()
        lama = time.perf_counter() - mulai
        if terbaik is None or lama < terbaik:
            terbaik = lama
    return hasil, terbaik
