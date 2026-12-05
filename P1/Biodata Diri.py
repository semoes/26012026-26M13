huruf = {
    "T": ["*****", "  *  ", "  *  ", "  *  ", "  *  "],
    "S": [" ****", "*    ", " *** ", "    *", "**** "],
    "M": ["*   *", "** **", "* * *", "*   *", "*   *"],
    "U": ["*   *", "*   *", "*   *", "*   *", " *** "],
    "H": ["*   *", "*   *", "*****", "*   *", "*   *"],
    "A": [" *** ", "*   *", "*****", "*   *", "*   *"],
    "F": ["*****", "*    ", "**** ", "*    ", "*    "],
    "B": ["**** ", "*   *", "**** ", "*   *", "**** "],
    "D": ["**** ", "*   *", "*   *", "*   *", "**** "],
    "L": ["*    ", "*    ", "*    ", "*    ", "*****"]
}

def cetak(teks):
    for i in range(5):
        print("  ".join(
            "     " if c == " " else huruf[c][i]
            for c in teks
        ))

print("*" * 55)
cetak("TS")
print()
cetak("MUSHTHAFA")
print()
cetak("ABDULLAH")
print("*" * 55)

print("\nBIODATA DIRI")
print("-" * 40)
print("Nama  : T S Mushthafa Abdullah")
print("NIM   : 26012026")
print("Kelas : 26M13")
print("Prodi : Manajemen Informatika")
print("-" * 40)
