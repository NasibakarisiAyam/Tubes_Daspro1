
type akun = tuple[int, str, str, int, int, int, int, int, int, int, int, int, int, tuple]



# KONSTANTA


def harga_paket(): return 500000

def kuota_gratis(): return 1000

def kuota_premium(): return 100000

def masa_paket(): return 1                     

def periode_penggunaan(): return 5             

def batas_kupon_paket(): return 5              

def batas_kupon_reset(): return 5              

def paket_gratis(): return "gratis"

def paket_premium(): return "premium"

def nol(): return 0

def riwayat_kosong(): return ()

def jam_bulan(): return 720

def jam_masa_paket(): return masa_paket() * jam_bulan()

def target_rangkaian_bulan(): return 5         

def target_rangkaian_periode(): return 5       

def biaya_per_karakter(): return 5

def status_berhasil(): return "berhasil"



# KONSTRUKTOR


def buat_akun(
    id_akun,
    nama,
    paket,
    kuota,
    kupon_paket,
    kupon_reset,
    total_bonus_paket,
    total_bonus_reset,
    rangkaian_bulan,
    rangkaian_periode,
    total_waktu,
    waktu_periode,
    waktu_paket,
    riwayat
) -> akun:
    return (
        id_akun,
        nama,
        paket,
        kuota,
        kupon_paket,
        kupon_reset,
        total_bonus_paket,
        total_bonus_reset,
        rangkaian_bulan,
        rangkaian_periode,
        total_waktu,
        waktu_periode,
        waktu_paket,
        riwayat
    )



# SELEKTOR


def take_id(akun: akun) -> int: return akun[0]

def take_nama(akun: akun) -> str: return akun[1]

def take_paket(akun: akun) -> str: return akun[2]

def take_kuota(akun: akun) -> int: return akun[3]

def take_kupon_paket(akun: akun) -> int: return akun[4]

def take_kupon_reset(akun: akun) -> int: return akun[5]

def take_total_bonus_paket(akun: akun) -> int: return akun[6]

def take_total_bonus_reset(akun: akun) -> int: return akun[7]

def take_rangkaian_bulan(akun: akun) -> int: return akun[8]

def take_rangkaian_periode(akun: akun) -> int: return akun[9]

def take_total_waktu(akun: akun) -> int: return akun[10]

def take_waktu_periode(akun: akun) -> int: return akun[11]    

def take_waktu_paket(akun: akun) -> int: return akun[12]      

def take_riwayat(akun: akun) -> tuple: return akun[13]



# PEMBARUAN (mengembalikan akun baru, tanpa mutasi)


def set_field(akun, indeks, nilai):
    return akun[:indeks] + (nilai,) + akun[indeks + 1:]

def set_paket(akun, v): return set_field(akun, 2, v)

def set_kuota(akun, v): return set_field(akun, 3, v)

def set_kupon_paket(akun, v): return set_field(akun, 4, v)

def set_kupon_reset(akun, v): return set_field(akun, 5, v)

def set_total_bonus_paket(akun, v): return set_field(akun, 6, v)

def set_total_bonus_reset(akun, v): return set_field(akun, 7, v)

def set_rangkaian_bulan(akun, v): return set_field(akun, 8, v)

def set_rangkaian_periode(akun, v): return set_field(akun, 9, v)

def set_total_waktu(akun, v): return set_field(akun, 10, v)

def set_waktu_periode(akun, v): return set_field(akun, 11, v)

def set_waktu_paket(akun, v): return set_field(akun, 12, v)



# PREDIKAT


def akun_gratis(akun): return take_paket(akun) == paket_gratis()

def akun_premium(akun): return take_paket(akun) == paket_premium()

def owning_kupon_paket(akun): return take_kupon_paket(akun) > nol()

def owning_kupon_reset(akun): return take_kupon_reset(akun) > nol()

def kapasitas_kuota(akun):
    return kuota_gratis() if akun_gratis(akun) else kuota_premium()

def kuota_full(akun):
    if akun_gratis(akun): return take_kuota(akun) == kuota_gratis()
    else: return take_kuota(akun) == kuota_premium()



# COLLECTION HANDLING


def cek_registerd_id(daftar_akun, id_akun):
    if daftar_akun == []:
        return False
    elif take_id(daftar_akun[0]) == id_akun:
        return True
    else:
        return cek_registerd_id(daftar_akun[1:], id_akun)

def add_akun(daftar_akun, akun_baru):
    return daftar_akun + [akun_baru]

def cari_akun(daftar_akun, id_akun):
    if daftar_akun == []:
        return None
    elif take_id(daftar_akun[0]) == id_akun:
        return daftar_akun[0]
    else:
        return cari_akun(daftar_akun[1:], id_akun)

def jumlah_akun(daftar_akun):
    if daftar_akun == []:
        return 0
    else:
        return 1 + jumlah_akun(daftar_akun[1:])

def add_riwayat(akun, aktivitas):
    return akun[:13] + (take_riwayat(akun) + (aktivitas,),)

def tampilkan_riwayat(riwayat):
    return "".join(map(lambda r: str(r) + "\n", riwayat))

def simpan_akun(daftar_akun, akun):
    
    if daftar_akun == []:
        return []
    elif take_id(daftar_akun[0]) == take_id(akun):
        return [akun] + daftar_akun[1:]
    else:
        return [daftar_akun[0]] + simpan_akun(daftar_akun[1:], akun)

def catat(akun, jenis, detail=""):
    
    return add_riwayat(akun, (take_total_waktu(akun), jenis, detail))



# REGISTER AND LOGIN HANDLING


def registrasi_akun(id_akun, nama):
    return catat(
        buat_akun(id_akun, nama, paket_gratis(), kuota_gratis(),
                  nol(), nol(), nol(), nol(), nol(), nol(),
                  nol(), nol(), nol(), riwayat_kosong()),
        "daftar")

def registrasi(daftar_akun, id_akun, nama):
    if nama == "":
        return (False, "nama lu kosong", daftar_akun)
    elif cek_registerd_id(daftar_akun, id_akun):
        return (False, "ID sudah digunakan", daftar_akun)
    else:
        return (True, "registrasi berhasil boy",
                add_akun(daftar_akun, registrasi_akun(id_akun, nama)))

def login(daftar_akun, id_akun):
    if cek_registerd_id(daftar_akun, id_akun):
        return (True, "login berhasil", cari_akun(daftar_akun, id_akun))
    else:
        return (False, "ID tidak terdaftar bre", None)



# PAYMENT PAKAGES HANDLING


def cek_nominal_pembayaran(nominal):
    return nominal == harga_paket()

def jadikan_premium(akun):
    return set_waktu_paket(
        set_rangkaian_bulan(
            set_kuota(set_paket(akun, paket_premium()), kuota_premium()),
            nol()),
        nol())

def aktivasi_premium(akun, nominal, status_pembayaran):
    if akun_premium(akun):
        return (False, "paket premium masih aktif", akun)
    elif status_pembayaran != status_berhasil():
        return (False, "pembayaran belum berhasil", akun)
    elif not cek_nominal_pembayaran(nominal):
        return (False, "nominal pembayaran tidak sesuai", akun)
    else:
        return (True, "paket premium aktif",
                catat(jadikan_premium(akun), "aktivasi_premium", nominal))

def kembali_gratis(akun):
    return set_waktu_paket(
        set_rangkaian_bulan(
            set_kuota(set_paket(akun, paket_gratis()), kuota_gratis()),
            nol()),
        nol())

def ganti_paket(akun, paket_baru):
    if paket_baru == take_paket(akun):
        return (False, "paket tersebut sedang aktif", akun)
    elif paket_baru == paket_gratis():
        return (True, "beralih ke paket gratis", catat(kembali_gratis(akun), "ke_gratis"))
    elif paket_baru == paket_premium():
        return (False, "Paket premium harus beli atau ga dari kupon bre", akun)
    else:
        return (False, "paket tidak dikenal", akun)



# CHAT HANDLING


def hitung_karakter(pesan):
    return len(pesan)

def buat_jawaban(pesan):
    return "ABCD" * hitung_karakter(pesan)

def hitung_kuota_chat(pesan):
    return biaya_per_karakter() * hitung_karakter(pesan)

def kirim_chat(akun, pesan):
    if hitung_kuota_chat(pesan) == 0:
        return (False, "pesan lu kosong", akun)
    elif hitung_kuota_chat(pesan) > take_kuota(akun):
        return (False, "kuota lu udah limit boy, beli dlu sana ", akun)
    else:
        return (True, buat_jawaban(pesan),
                catat(set_kuota(akun, take_kuota(akun) - hitung_kuota_chat(pesan)),
                      "chat", hitung_kuota_chat(pesan)))



# KUPON HANDLING


def tambah_rangkaian_bulan(akun):
    return set_rangkaian_bulan(akun, take_rangkaian_bulan(akun) + 1)

def cek_bonus_paket(akun):
    return take_rangkaian_bulan(akun) >= target_rangkaian_bulan()

def tambah_kupon_paket(akun):
    
    if take_total_bonus_paket(akun) < batas_kupon_paket():
        return set_rangkaian_bulan(
            set_total_bonus_paket(
                set_kupon_paket(akun, take_kupon_paket(akun) + 1),
                take_total_bonus_paket(akun) + 1),
            nol())
    else:
        return set_rangkaian_bulan(akun, nol())

def reedem_kupon_paket(akun):
    if not akun_gratis(akun):
        return (False, "kupon hanya bisa dipakai saat paket gratis", akun)
    elif not owning_kupon_paket(akun):
        return (False, "Lu ga punya kupon paket", akun)
    else:
        return (True, "premium lu aktif lewat kupon paket bre",
                catat(jadikan_premium(set_kupon_paket(akun, take_kupon_paket(akun) - 1)),
                      "reedem_kupon_paket"))



# RESET KUPON HANDLING


def tambah_rangkaian_periode(akun):
    return set_rangkaian_periode(akun, take_rangkaian_periode(akun) + 1)

def cek_bonus_reset(akun):
    return take_rangkaian_periode(akun) >= target_rangkaian_periode()

def tambah_reset_kupon(akun):
    
    if take_total_bonus_reset(akun) < batas_kupon_reset():
        return set_rangkaian_periode(
            set_total_bonus_reset(
                set_kupon_reset(akun, take_kupon_reset(akun) + 1),
                take_total_bonus_reset(akun) + 1),
            nol())
    else:
        return set_rangkaian_periode(akun, nol())

def reedem_kupon_reset(akun):
    if not owning_kupon_reset(akun):
        return (False, "lu ga punya kupon reset", akun)
    elif kuota_full(akun):
        return (False, "kuota lu masih penuh", akun)
    else:
        return (True, "kuota dipulihkan",
                catat(set_waktu_periode(
                          pulihkan_kuota(set_kupon_reset(akun, take_kupon_reset(akun) - 1)),
                          nol()),
                      "reedem_kupon_reset"))



# TIME HANDLING


def pulihkan_kuota(akun):
    return set_kuota(akun, kapasitas_kuota(akun))

def periksa_masa_premium(akun):
    if akun_premium(akun) and take_waktu_paket(akun) >= jam_masa_paket():
        return catat(kembali_gratis(akun), "premium_berakhir")
    else:
        return akun

def hitung_rangkaian_periode(akun):
    
    return (tambah_rangkaian_periode(akun) if take_kuota(akun) > nol()
            else set_rangkaian_periode(akun, nol()))

def beri_bonus_reset(akun):
    return tambah_reset_kupon(akun) if cek_bonus_reset(akun) else akun

def proses_periode_penggunaan(akun):
    return catat(
        set_waktu_periode(pulihkan_kuota(beri_bonus_reset(hitung_rangkaian_periode(akun))), nol()),
        "periode_berakhir")

def beri_bonus_paket(akun):
    return tambah_kupon_paket(akun) if cek_bonus_paket(akun) else akun

def proses_bulan_gratis(akun):
    return catat(
        set_waktu_paket(beri_bonus_paket(tambah_rangkaian_bulan(akun)), nol()),
        "bulan_gratis_berakhir")

def proses_akhir_bulan(akun):
    return periksa_masa_premium(akun) if akun_premium(akun) else proses_bulan_gratis(akun)

def tambah_waktu(akun, jam):
    return set_waktu_paket(
        set_waktu_periode(
            set_total_waktu(akun, take_total_waktu(akun) + jam),
            take_waktu_periode(akun) + jam),
        take_waktu_paket(akun) + jam)

def cek_akhir_periode(akun):
    return proses_periode_penggunaan(akun) if take_waktu_periode(akun) >= periode_penggunaan() else akun

def cek_akhir_bulan(akun):
    return proses_akhir_bulan(akun) if take_waktu_paket(akun) >= jam_masa_paket() else akun

def langkah_waktu(akun, sisa):
    
    return min(sisa,
               periode_penggunaan() - take_waktu_periode(akun),
               jam_masa_paket() - take_waktu_paket(akun))

def maju_langkah(akun, sisa, langkah):
    return maju_rekursif(
        cek_akhir_bulan(cek_akhir_periode(tambah_waktu(akun, langkah))),
        sisa - langkah)

def maju_rekursif(akun, sisa):
    if sisa > jam_bulan():
        
        return maju_rekursif(maju_rekursif(akun, sisa // 2), sisa - sisa // 2)
    elif sisa == 0:
        return akun
    else:
        return maju_langkah(akun, sisa, langkah_waktu(akun, sisa))

def maju(akun, jumlah_jam):
    if jumlah_jam < 0:
        return (False, "waktu ga bisa mundur bre", akun)
    else:
        return (True, "waktu maju " + str(jumlah_jam) + " jam", maju_rekursif(akun, jumlah_jam))



# ACCOUNT INFORMATION HANDLING


def show_kuota(akun):
    return "Kuota: " + str(take_kuota(akun)) + " / " + str(kapasitas_kuota(akun))

def show_kupon(akun):
    return ("Kupon paket: " + str(take_kupon_paket(akun))
            + " (rangkaian bulan " + str(take_rangkaian_bulan(akun)) + "/" + str(target_rangkaian_bulan()) + ")\n"
            + "Kupon reset: " + str(take_kupon_reset(akun))
            + " (rangkaian periode " + str(take_rangkaian_periode(akun)) + "/" + str(target_rangkaian_periode()) + ")")

def show_riwayat(akun):
    return tampilkan_riwayat(take_riwayat(akun))

def show_account_information(akun):
    return ("ID    : " + str(take_id(akun)) + "\n"
            + "Nama  : " + take_nama(akun) + "\n"
            + "Paket : " + take_paket(akun) + "\n"
            + show_kuota(akun) + "\n"
            + show_kupon(akun) + "\n"
            + "Waktu : " + str(take_total_waktu(akun)) + " jam")



# CLI HANDLING


def ke_angka(teks):
    return int(teks) if teks.isdigit() else None

def baca_angka(prompt):
    return ke_angka(input(prompt))

def lapor(hasil):
    
    print(hasil[1])
    return hasil[2]

def lanjut_menu(daftar_akun, akun):
    return main_menu(simpan_akun(daftar_akun, akun), akun)


# --- menu awal ---

def first_menu(daftar_akun):
    print("\n=== MENU AWAL ===\n1. Registrasi\n2. Login\n0. Keluar")
    return pilih_menu_awal(daftar_akun, input("Pilih: "))

def pilih_menu_awal(daftar_akun, pilihan):
    if pilihan == "1":
        return first_menu(register_menu(daftar_akun))
    elif pilihan == "2":
        return first_menu(login_menu(daftar_akun))
    elif pilihan == "0":
        print("Sampai jumpa bre.")
        return daftar_akun
    else:
        print("Pilihannya Ga valid bre.")
        return first_menu(daftar_akun)


# --- registrasi ---

def register_menu(daftar_akun):
    return proses_register(daftar_akun, baca_angka("ID (angka): "), input("Nama: "))

def proses_register(daftar_akun, id_akun, nama):
    if id_akun is None:
        print("ID harus berupa angka bre.")
        return daftar_akun
    else:
        return lapor(registrasi(daftar_akun, id_akun, nama))


# --- login ---

def login_menu(daftar_akun):
    return proses_login(daftar_akun, baca_angka("ID (angka): "))

def proses_login(daftar_akun, id_akun):
    if id_akun is None:
        print("ID harus berupa angka bre.")
        return daftar_akun
    else:
        return masuk_akun(daftar_akun, login(daftar_akun, id_akun))

def masuk_akun(daftar_akun, hasil):
    print(hasil[1])
    return main_menu(daftar_akun, hasil[2]) if hasil[0] else daftar_akun


# --- menu akun (menu utama setelah login) ---

def main_menu(daftar_akun, akun):
    print("\n=== MAIN MENU SI BRO " + take_nama(akun) + " ===")
    print("1. Informasi akun\n2. Chat\n3. Paket & pembayaran\n4. Kupon\n5. Maju waktu\n0. Logout")
    return pilih_main_menu(daftar_akun, akun, input("Pilih: "))

def pilih_main_menu(daftar_akun, akun, pilihan):
   
    if pilihan == "1":
        return lanjut_menu(daftar_akun, info_menu(akun))
    elif pilihan == "2":
        return lanjut_menu(daftar_akun, chat_menu(akun))
    elif pilihan == "3":
        return lanjut_menu(daftar_akun, payment_menu(akun))
    elif pilihan == "4":
        return lanjut_menu(daftar_akun, kupon_menu(akun))
    elif pilihan == "5":
        return lanjut_menu(daftar_akun, maju_menu(akun))
    elif pilihan == "0":
        print("Logout.")
        return daftar_akun
    else:
        print("Ga Valid bre, soalny ga ada.")
        return main_menu(daftar_akun, akun)


# --- submenu: informasi akun ---

def info_menu(akun):
    print("\n--- INFORMASI AKUN ---")
    print("1. Data akun\n2. Kuota\n3. Kupon\n4. Riwayat\n0. Kembali")
    return pilih_info_menu(akun, input("Pilih: "))

def pilih_info_menu(akun, pilihan):
    if pilihan == "1":
        print("\n" + show_account_information(akun))
        return info_menu(akun)
    elif pilihan == "2":
        print("\n" + show_kuota(akun))
        return info_menu(akun)
    elif pilihan == "3":
        print("\n" + show_kupon(akun))
        return info_menu(akun)
    elif pilihan == "4":
        print("\nRiwayat (waktu, jenis, detail):\n" + show_riwayat(akun))
        return info_menu(akun)
    elif pilihan == "0":
        return akun
    else:
        print("Pilihannya Ga valid bre.")
        return info_menu(akun)


# --- submenu: chat ---

def chat_menu(akun):
    print("\n--- CHAT ---")
    print(show_kuota(akun))
    print("1. Kirim pesan\n0. Kembali")
    return pilih_chat_menu(akun, input("Pilih: "))

def pilih_chat_menu(akun, pilihan):
    if pilihan == "1":
        return chat_menu(tampil_chat(kirim_chat(akun, input("Pesan: "))))
    elif pilihan == "0":
        return akun
    else:
        print("Pilihannya Ga valid bre.")
        return chat_menu(akun)

def tampil_chat(hasil):
    print(("Jawaban: " + hasil[1]) if hasil[0] else ("Gagal: " + hasil[1]))
    return hasil[2]


# --- submenu: paket & pembayaran ---

def payment_menu(akun):
    print("\n--- PAKET & PEMBAYARAN ---")
    print("Paket aktif: " + take_paket(akun)
          + (" (sisa " + str(jam_masa_paket() - take_waktu_paket(akun)) + " jam)"
             if akun_premium(akun) else ""))
    print("1. Bayar premium (Rp " + str(harga_paket()) + ")\n2. Kembali ke gratis\n0. Kembali")
    return pilih_payment_menu(akun, input("Pilih: "))

def pilih_payment_menu(akun, pilihan):
    if pilihan == "1":
        return payment_menu(proses_bayar(akun, baca_angka("Nominal pembayaran: ")))
    elif pilihan == "2":
        return payment_menu(lapor(ganti_paket(akun, paket_gratis())))
    elif pilihan == "0":
        return akun
    else:
        print("Pilihannya Ga valid bre.")
        return payment_menu(akun)

def proses_bayar(akun, nominal):
    if nominal is None:
        print("Nominalnya Harus angka bre.")
        return akun
    else:
        return lapor(aktivasi_premium(akun, nominal, status_berhasil()))


# --- submenu: kupon ---

def kupon_menu(akun):
    print("\n--- KUPON ---")
    print(show_kupon(akun))
    print("1. Pakai kupon reset\n2. Pakai kupon paket\n0. Kembali")
    return pilih_kupon_menu(akun, input("Pilih: "))

def pilih_kupon_menu(akun, pilihan):
    if pilihan == "1":
        return kupon_menu(lapor(reedem_kupon_reset(akun)))
    elif pilihan == "2":
        return kupon_menu(lapor(reedem_kupon_paket(akun)))
    elif pilihan == "0":
        return akun
    else:
        print("Pilihannya Ga valid bre.")
        return kupon_menu(akun)


# --- submenu: maju waktu ---

def maju_menu(akun):
    print("\n--- MAJU WAKTU ---")
    print("Waktu sekarang: " + str(take_total_waktu(akun)) + " jam")
    print("1. Maju waktu\n0. Kembali")
    return pilih_maju_menu(akun, input("Pilih: "))

def pilih_maju_menu(akun, pilihan):
    if pilihan == "1":
        return maju_menu(proses_maju(akun, baca_angka("Maju berapa jam: ")))
    elif pilihan == "0":
        return akun
    else:
        print("Pilihannya Ga valid bre.")
        return maju_menu(akun)

def proses_maju(akun, jam):
    if jam is None:
        print("Jumlah jam harus berupa angka bre.")
        return akun
    else:
        return lapor(maju(akun, jam))


if __name__ == "__main__":
    first_menu([])