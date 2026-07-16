"""
pesanan.py
Modul ini bertanggungjawab untuk mensimulasikan proses pesanan pelanggan
dan mengira jumlah bil, sambil mengemas kini inventori secara langsung.
"""


def proses_pesanan(inventori: dict, senarai_pesanan: list) -> tuple:
    """
    Memproses senarai pesanan pelanggan terhadap inventori semasa.

    Bagi setiap ID buku dalam senarai pesanan:
    - Sekiranya ID buku tidak wujud dalam inventori, ia direkodkan sebagai gagal.
    - Sekiranya stok buku mencukupi (> 0), harga ditambah ke jumlah bil
      dan stok buku dikurangkan sebanyak 1.
    - Sekiranya stok buku telah habis, ia direkodkan sebagai gagal.

    Parameter:
        inventori (dict): kamus inventori semasa {id_buku: (tajuk, harga, stok)}.
        senarai_pesanan (list): senarai ID buku yang dipesan oleh pelanggan.

    Return:
        tuple: (inventori_terkini, jumlah_bil, buku_gagal_dibeli)
            - inventori_terkini (dict): inventori selepas kemas kini stok
            - jumlah_bil (float): jumlah bil keseluruhan pesanan yang berjaya
            - buku_gagal_dibeli (list): senarai ID buku yang gagal dibeli
    """
    jumlah_bil = 0.0
    buku_gagal_dibeli = []

    for id_pesanan in senarai_pesanan:
        # Semakan keselamatan kunci (in / not in) sebelum mengakses dictionary
        if id_pesanan not in inventori:
            print(f"Ralat: Buku {id_pesanan} tidak wujud!")
            buku_gagal_dibeli.append(id_pesanan)
            continue

        tajuk_buku, harga, stok = inventori[id_pesanan]

        if stok > 0:
            jumlah_bil = jumlah_bil + harga
            stok_baru = stok - 1
            inventori[id_pesanan] = (tajuk_buku, harga, stok_baru)
        else:
            print(f"Maaf, Buku {tajuk_buku} telah habis stok!")
            buku_gagal_dibeli.append(id_pesanan)

    return inventori, jumlah_bil, buku_gagal_dibeli
