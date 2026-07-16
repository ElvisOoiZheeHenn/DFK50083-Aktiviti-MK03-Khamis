"""
pembersihan.py
Modul ini bertanggungjawab untuk memproses dan membersihkan data mentah
mengenai buku, sebelum data tersebut digunakan oleh modul-modul lain
seperti inventori.py dan main.py.
"""


def bersihkan_data_mentah(data_mentah: str) -> list:
    """
    Membersihkan rentetan (string) data mentah buku dan menukarkannya
    kepada senarai (list) data buku yang tersusun.

    Data mentah dijangka dalam format:
        "id_buku:tajuk_buku:harga:stok , id_buku:tajuk_buku:harga:stok , ..."

    Fungsi ini akan:
    - Membuang ruang kosong berlebihan (strip)
    - Membuang aksara '\\n' tersembunyi dalam tajuk
    - Menukar ID buku kepada huruf besar (UPPER CASE)
    - Menukar tajuk buku kepada format Title Case
    - Menukar harga kepada float dan stok kepada int secara selamat
      menggunakan blok try-except (defensive coding)

    Parameter:
        data_mentah (str): rentetan data mentah buku yang belum diproses.

    Return:
        list: senarai bersarang (nested list) dalam format
              [id_buku, tajuk_buku, harga, stok] bagi setiap buku yang sah.
    """
    senarai_data_buku = []

    if not isinstance(data_mentah, str) or data_mentah.strip() == "":
        print("Amaran: Data mentah kosong atau tidak sah.")
        return senarai_data_buku

    senarai_item_mentah = data_mentah.strip().split(',')

    for item in senarai_item_mentah:
        item_bersih = item.strip()

        if item_bersih == "":
            continue

        bahagian = item_bersih.split(':')

        # Semakan keselamatan: pastikan data mempunyai 4 bahagian
        # (id_buku, tajuk, harga, stok) sebelum diproses lanjut.
        if len(bahagian) < 4:
            print(f"Amaran: Format data tidak lengkap, dilangkau -> {item_bersih}")
            continue

        id_buku = bahagian[0].strip().upper()
        tajuk_buku = bahagian[1].replace('\n', ' ').strip().title()

        # Membuang ruang kosong tersembunyi dalam nilai harga
        # (contoh: "38. 90" -> "38.90") sebelum ditukar ke float.
        harga_mentah = bahagian[2].replace(' ', '').strip()
        stok_mentah = bahagian[3].strip()

        # Blok try-except wajib bagi penukaran jenis data float()
        try:
            harga = float(harga_mentah)
        except ValueError:
            print(f"Amaran: Harga tidak sah untuk {id_buku}, ditetapkan sebagai 0.0")
            harga = 0.0

        # Blok try-except wajib bagi penukaran jenis data int()
        try:
            stok = int(stok_mentah)
        except ValueError:
            print(f"Amaran: Stok tidak sah untuk {id_buku}, ditetapkan sebagai 0")
            stok = 0

        senarai_data_buku.append([id_buku, tajuk_buku, harga, stok])

    return senarai_data_buku
