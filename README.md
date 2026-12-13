# Sanal Kapilar ile 4-Bit Tam Toplayici Simulatoru #

# Ogrenci Bilgileri #

- Ad Soyad: Begum Zehra Berktas
- Ogrenci Numarasi: 26360859090
- Ders: BLM101 Bilgisayar Muhendisligine Giris, Donem Projesi
- Universite: Bursa Teknik Universitesi, Bilgisayar Muhendisligi

# Proje Konusu #

 Python'in hazir + operatorunu kullanmadan, sadece temel mantik
kapilarini fonksiyon olarak kodlayip bunlari birbirine baglayarak iki adet 4-bit
ikilik sayiyi toplayan bir dijital devre simulatoru.

# Kurulum ve Calistirma #

Python 3.6 veya daha yeni bir surum gerekiyor, baska kutuphane gerekmiyor. Calistirmak icin:

```
python src/tam_toplayici.py
```
# Proje ve Algoritma Aciklamasi #

Bu projede iki tane 4 bitlik ikilik sayiyi Python'daki + isaretini kullanmadan topladim. Bunun icin once AND, OR ve XOR kapilarini birer fonksiyon olarak yazdim, sonra toplama islemini bu kapilarla yaptim.

Kodda kullandigim fonksiyonlar:

- AND(a, b): iki bit de 1 ise 1 verir, yoksa 0 verir.
- OR(a, b): bitlerden biri 1 ise 1 verir.
- XOR(a, b): bitler birbirinden farkliysa 1 verir.
- halfadder(a, b): iki biti toplar. Toplam bitini XOR ile, elde bitini AND ile bulur.
- fulladder(a, b, onceki_elde): uc biti toplar. Icinde iki tane halfadder ve bir OR var. Ilk halfadder a ile b'yi toplar, ikincisi cikan sonuca onceki eldeyi ekler. Iki eldeden biri 1 ise cikis eldesi 1 olur.
- gecerli_mi(sayi): girilen sayinin 4 haneli oldugunu ve sadece 0 ile 1'den olustugunu kontrol eder.
- sayigir(metin): gecerli bir sayi girilene kadar kullaniciya tekrar sorar.
- main(): programin ana kismi, sonucu ve tasma durumunu ekrana yazar.

Toplama mantigi su sekilde calisiyor:

1. Kullanicidan iki sayi alinir.
2. En sagdaki bitten once baska basamak olmadigi icin ilk elde 0 alinir.
3. Dongu en sagdaki bitten baslayip sola dogru gider. Kodda bu indeks 3'ten 0'a kadar gitmek demek.
4. Her basamakta fulladder cagrilir. Cikan toplam biti sonuc listesine yazilir.
5. O basamaktan cikan elde, bir sonraki basamaga elde girisi olarak gider.
6. Dongu bitince elde hala 1 ise sonuc 4 bite sigmamistir. Bu duruma tasma (overflow) denir ve program bunu yazdirip 5 bitlik tam sonucu gosterir.

Ornek olarak 1011 ile 0110 girersem program su ciktiyi veriyor:

```
Basamak 3: a=1, b=0, elde girisi=0 -> toplam=1, elde cikisi=0
Basamak 2: a=1, b=1, elde girisi=0 -> toplam=0, elde cikisi=1
Basamak 1: a=0, b=1, elde girisi=1 -> toplam=0, elde cikisi=1
Basamak 0: a=1, b=0, elde girisi=1 -> toplam=0, elde cikisi=1

4-bit sonuc: 0001
Tasma oldu(overflow)! Son elde biti: 1
Tam sonuc: 10001
```
Onluk sistemde 11 + 6 = 17 eder. 17 sayisi 4 bite sigmadigi icin tasma olur ve tam sonuc 10001 cikar.

# Repo Icerigi #

- src/tam_toplayici.py: Python kodu
- sunum.pdf: konu anlatim slaytlari
- README.md: bu dosya
