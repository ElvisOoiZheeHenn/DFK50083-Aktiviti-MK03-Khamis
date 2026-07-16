"""
cadangan.py
Modul ini bertanggungjawab untuk menganalisis minat genre pelanggan
menggunakan operasi set (himpunan) bagi tujuan cadangan buku.
"""


def analisis_genre(genre_pelanggan_a: set, genre_pelanggan_b: set) -> dict:
    """
    Menganalisis persamaan dan perbezaan minat genre antara dua pelanggan
    menggunakan operasi set: intersection, difference, dan union.

    Parameter:
        genre_pelanggan_a (set): set genre minat pelanggan pertama.
        genre_pelanggan_b (set): set genre minat pelanggan kedua.

    Return:
        dict: kamus hasil analisis dengan kunci berikut:
            - "genre_sama"       : genre yang diminati oleh kedua-dua pelanggan
            - "hanya_pelanggan_a": genre yang hanya diminati pelanggan A
            - "hanya_pelanggan_b": genre yang hanya diminati pelanggan B
            - "semua_genre"      : gabungan semua genre unik kedua-dua pelanggan
    """
    genre_sama = genre_pelanggan_a.intersection(genre_pelanggan_b)
    hanya_pelanggan_a = genre_pelanggan_a.difference(genre_pelanggan_b)
    hanya_pelanggan_b = genre_pelanggan_b.difference(genre_pelanggan_a)
    semua_genre = genre_pelanggan_a.union(genre_pelanggan_b)

    return {
        "genre_sama": genre_sama,
        "hanya_pelanggan_a": hanya_pelanggan_a,
        "hanya_pelanggan_b": hanya_pelanggan_b,
        "semua_genre": semua_genre,
    }
