print("=== KALKULATOR UANG JAJAN ===")

uang_jajan = int(input("Masukkan uang jajan: Rp"))
pengeluaran = int(input("Masukkan total pengeluaran: Rp"))

sisa_uang = uang_jajan - pengeluaran

print("\n=== HASIL ===")
print("Uang jajan:", uang_jajan)
print("Pengeluaran:", pengeluaran)
print("Sisa uang:", sisa_uang)

if sisa_uang > 0:
    print("Kamu masih memiliki sisa uang.")
elif sisa_uang == 0:
    print("Uangmu habis, tetapi tidak minus.")
else:
    print("Pengeluaranmu melebihi uang jajan.")