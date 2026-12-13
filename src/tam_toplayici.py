#FULL ADDER

def AND(a, b):  #Bitler 1 ve 1 ise 1.Diger durumlarda 0.
    if a == 1 and b == 1:
        return 1
    else:
        return 0

def OR(a, b):   #Bitlerden biri 1 ise 1.İkisi de 0 ise 0.
    if a == 1 or b == 1:
        return 1
    else:
        return 0

def XOR(a, b):  #Bitler farklıysa 1.Ayniysa 0.
    if a != b:
        return 1
    else:
        return 0


def halfadder(a, b):    #Toplam = a XOR b, elde = a AND b
    toplam = XOR(a, b)
    elde = AND(a, b)
    return toplam, elde

def fulladder(a, b, onceki_elde):   #Iki yari toplayici ve bir OR'dan olusur.
    top1, elde1 = halfadder(a, b)    #a ve b toplanir.
    toplam, elde2 = halfadder(top1, onceki_elde)    #Elde girisi eklenir.
    son_elde = OR(elde1, elde2)    #Iki eldeden biri 1 ise cikis eldesi 1.
    return toplam, son_elde


def gecerli_mi(sayi):   #Sayi 4 haneli, sadece 0 ve 1'lerden olusmalidir.
    if len(sayi) != 4:
        return False
    for harf in sayi:
        if harf != "0" and harf != "1":
            return False
        
    return True

def sayigir(metin):    
    while True:
        sayi = input(metin)
        if gecerli_mi(sayi):
            return sayi
        print("Hatali giris! Lutfen 0 ve 1'lerden olusan 4 haneli bir sayi giriniz.")


def main():
    print("-- 4-Bit Tam Toplayici Simülatörü --")
    sayi1 = sayigir("Birinci sayiyi giriniz: ")
    sayi2 = sayigir("İkinci sayiyi giriniz: ")

    elde = 0    #Kendinden once basamak olmadigi icin elde girisi 0'dir.
    sonuc = ["0"] * 4   #Sonuc bitlerini tutan liste

    print()     #En sagdaki bitten baslayarak sola dogru gidilir
    for i in range(3, -1, -1):     #3'ten başla, 0'a kadar birer birer azalt.
        a = int(sayi1[i])
        b = int(sayi2[i])
        toplam, yenielde = fulladder(a, b, elde)
        sonuc[i] = str(toplam)
        print(f"Basamak {i}: a={a}, b={b}, elde girisi={elde} -> toplam={toplam}, elde cikisi={yenielde}")
        elde = yenielde     #Eldeyi bir sonraki basamaga aktar.

    print()
    print("4-bit sonuc:", "".join(sonuc))
    if elde == 1:
        print("Tasma oldu(overflow)! Son elde biti: 1")
        print("Tam sonuc: 1" + "".join(sonuc))
    else:
        print("Tasma yok. Son elde biti: 0")

main()
