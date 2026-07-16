"""
inventori.py
Modul ini bertanggungjawab untuk membina dan mengemas kini struktur data
inventori (dictionary) sistem E-Bookstore.
"""


def bina_inventori(senarai_data_buku: list) -> dict:
    """
    Membina kamus (dictionary) inventori daripada senarai data buku
    yang telah dibersihkan.

    Parameter:
        senarai_data_buku (list): senarai bersarang dalam format
            [id_buku, tajuk_buku, harga, stok] hasil daripada
            fungsi bersihkan_data_mentah() dalam modul pembersihan.py.

    Return:
        dict: kamus inventori dengan struktur
              {id_buku: (tajuk_buku, harga, stok)}
    """
    inventori = {}

    for data_buku in senarai_data_buku:
        # Semakan keselamatan sebelum unpack data
        if len(data_buku) < 4:
            continue

        id_buku, tajuk_buku, harga, stok = data_buku
        inventori[id_buku] = (tajuk_buku, harga, stok)

    return inventori


def kemaskini_stok(inventori: dict, id_buku: str, jumlah_tambahan: int) -> dict:
    """
    Mengemas kini kuantiti stok bagi mana-mana buku secara dinamik
    berdasarkan ID buku dan jumlah tambahan yang diberikan sebagai
    parameter (tiada hardcoding dibenarkan).

    Parameter:
        inventori (dict): kamus inventori semasa {id_buku: (tajuk, harga, stok)}.
        id_buku (str): ID buku yang hendak dikemas kini (contoh: "B002").
        jumlah_tambahan (int): jumlah unit yang hendak ditambah pada stok
                                sedia ada. Boleh bernilai negatif untuk
                                mengurangkan stok.

    Return:
        dict: kamus inventori yang telah dikemas kini. Sekiranya id_buku
              tidak wujud, inventori asal dipulangkan tanpa perubahan.
    """
    # Semakan keselamatan kunci (in / not in) untuk mengelakkan KeyError
    if id_buku not in inventori:
        print(f"Ralat: ID buku '{id_buku}' tidak wujud dalam inventori!")
        return inventori

    tajuk_buku, harga, stok_lama = inventori[id_buku]
    stok_baru = stok_lama + jumlah_tambahan

    # Elak stok menjadi nilai negatif
    if stok_baru < 0:
        print(f"Amaran: Kemas kini stok untuk '{id_buku}' ditolak (stok tidak boleh negatif).")
        return inventori

    inventori[id_buku] = (tajuk_buku, harga, stok_baru)
    return inventori
