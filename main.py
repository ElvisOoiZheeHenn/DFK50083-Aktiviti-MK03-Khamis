"""
main.py
Fail pusat kawalan utama sistem E-Bookstore.
Mengimport semua modul (pembersihan, inventori, cadangan, pesanan),
memproses aliran program secara berurutan, dan mencetak laporan akhir
yang tersusun kemas.

Kumpulan: B
"""

from pembersihan import bersihkan_data_mentah
from inventori import bina_inventori, kemaskini_stok
from cadangan import analisis_genre
from pesanan import proses_pesanan


def cetak_tajuk(tajuk: str) -> None:
    """
    Mencetak tajuk seksyen laporan dalam format yang tersusun dan selari.

    Parameter:
        tajuk (str): teks tajuk seksyen yang hendak dipaparkan.

    Return:
        None
    """
    print("\n" + "=" * 50)
    print(f"{tajuk.upper():^50}")
    print("=" * 50)


def cetak_inventori(inventori: dict) -> None:
    """
    Memaparkan keadaan inventori dalam format jadual yang kemas dan selari.

    Parameter:
        inventori (dict): kamus inventori {id_buku: (tajuk, harga, stok)}.

    Return:
        None
    """
    print(f"{'ID':<6}{'Tajuk Buku':<28}{'Harga (RM)':<12}{'Stok':<6}")
    print("-" * 52)
    for id_buku, (tajuk, harga, stok) in inventori.items():
        print(f"{id_buku:<6}{tajuk:<28}{harga:<12.2f}{stok:<6}")


def main() -> None:
    """
    Fungsi utama yang menjalankan keseluruhan aliran program sistem
    E-Bookstore: pembersihan data, pembinaan inventori, kemas kini stok,
    analisis genre, simulasi pesanan, dan paparan laporan akhir.

    Parameter:
        Tiada.

    Return:
        None
    """
    # ------------------------------------------------------------
    # 1. Data Mentah (Kumpulan B)
    # ------------------------------------------------------------
    data_mentah = (
        " b004:mAsTeR dAtA sCiEnCe:69.90:4 , "
        "b005:pYtHon cEpAt dAn mUdAh:29.90:12 , "
        "b006:aSas rObOtIk kInI:75.00:0 "
    )

    # ------------------------------------------------------------
    # 2. Pembersihan Data
    # ------------------------------------------------------------
    senarai_data_buku = bersihkan_data_mentah(data_mentah)

    # ------------------------------------------------------------
    # 3. Pembinaan Inventori
    # ------------------------------------------------------------
    inventori = bina_inventori(senarai_data_buku)

    # ------------------------------------------------------------
    # 4. Kemas Kini Stok (Dinamik, bukan hardcode)
    #    Contoh: tambah 10 unit stok bagi buku B005
    # ------------------------------------------------------------
    inventori = kemaskini_stok(inventori, id_buku="B005", jumlah_tambahan=10)

    # Contoh ujian defensive coding: ID buku yang tidak wujud
    inventori = kemaskini_stok(inventori, id_buku="B999", jumlah_tambahan=5)

    # ------------------------------------------------------------
    # 5. Analisis Genre (Set)
    # ------------------------------------------------------------
    genre_haziq = {"Teknologi", "Sains", "Biografi", "Fiksyen"}
    genre_siti = {"Masakan", "Sains", "Novel", "Teknologi", "Kesihatan"}
    hasil_analisis_genre = analisis_genre(genre_haziq, genre_siti)

    # ------------------------------------------------------------
    # 6. Simulasi Pesanan Pelanggan
    # ------------------------------------------------------------
    pesanan_pelanggan = ["B004", "B006", "B004", "B999"]
    inventori, jumlah_bil, buku_gagal_dibeli = proses_pesanan(
        inventori, pesanan_pelanggan
    )

    # ------------------------------------------------------------
    # 7. Laporan Akhir
    # ------------------------------------------------------------
    cetak_tajuk("Keadaan Akhir Inventori")
    cetak_inventori(inventori)

    cetak_tajuk("Analisis Set Genre")
    print(f"{'Genre Sama (Kedua-dua Pelanggan):':<38}{hasil_analisis_genre['genre_sama']}")
    print(f"{'Genre Hanya Haziq:':<38}{hasil_analisis_genre['hanya_pelanggan_a']}")
    print(f"{'Genre Hanya Siti:':<38}{hasil_analisis_genre['hanya_pelanggan_b']}")
    print(f"{'Semua Genre Unik:':<38}{hasil_analisis_genre['semua_genre']}")

    cetak_tajuk("Jumlah Bil Pelanggan")
    print(f"RM {jumlah_bil:.2f}")

    cetak_tajuk("Senarai Buku Gagal Dibeli")
    print(buku_gagal_dibeli if buku_gagal_dibeli else "Tiada")


if __name__ == "__main__":
    main()
