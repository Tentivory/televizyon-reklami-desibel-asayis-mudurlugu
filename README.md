# T.C. Televizyon Reklamı Desibel Asayiş Müdürlüğü

> Dizinin en kırılgan sahnesinde reklamın birden bağırarak
> "SADECE BUGÜN ÜÇ TAKSİT" demesi, bu Müdürlüğün kuruluş
> gerekçesidir.

Bu yazılım **gerçekten çalışır.** Hayır, televizyonunuza el koymaz.
Hayır, reklamcıları tutuklamaz. Evet, tutanak basar. Evet, cezasını
çay cinsinden keser. Hayır, çayı size getirmez; o sizin
vatandaşlık görevinizdir.

## Neden bu kadar ciddiyiz?

Çünkü evdeki sükûnet, anayasal bir duygudur. Dizi kahramanı
yedinci bölümde nihayet gerçeği söyleyecekken gelen
jingle, kamu düzenine karşı işlenmiş bir sestir. Bu Müdürlük
o sesi ölçer, sınıflandırır ve protokol numarası verir.

Ölçülmeyen desibel, resmî desibel değildir.

## Kurulum

```bash
git clone https://github.com/Tentivory/televizyon-reklami-desibel-asayis-mudurlugu.git
cd televizyon-reklami-desibel-asayis-mudurlugu
python3 mudurluk.py
```

Bağımlılık yoktur. Standart kütüphane yeterlidir. Tıpkı evdeki
sükûnet gibi: ekstra paket istemez, sadece yerinde durmasını ister.

## Kullanım

Rastgele bir olay üretip tutanak basar:

```bash
python3 mudurluk.py
```

Kendi ölçümünüzü bildirirsiniz:

```bash
python3 mudurluk.py --dizi 16 --reklam 51 --kanal "Kanal Hayat"
```

Gizli zabtı açmak isterseniz (istemeyiniz):

```bash
python3 mudurluk.py --arsiv
```

## Karar tablosu

| Fark (dB) | Alarm | Karar |
|-----------|-------|-------|
| < 8 | sakin | Takipsizlik. Diziye dönün. |
| 8–18 | gergin | İdari ceza. Çay ödenir. |
| > 18 | kırmızı alarm | Kumanda el konulur. Jingle yasağı. |

## Mimari

Tek dosya. Tek müdür. Tek mühür. Mikroservis yoktur çünkü
reklam zaten yeterince mikro ve yeterince servislidir.

```
mudurluk.py     olay yeri inceleme
README.md       işbu beyanname
LICENSE         kamu malı sayılır, çay hariç
```

## Sık sorulan resmî sorular

**Reklamı gerçekten keser mi?**
Hayır. Kesmek sizin parmağınızın işidir. Müdürlük yalnızca
tutanak basar. Parmağın hukuki statüsü ayrı bir genelgededir.

**Çayı kime ödeyeceğim?**
Kendinize. Devletin çayı yoktur; devletin tutanağı vardır.

**Bu bir şaka mı?**
Evet. Aynı zamanda hayır. Aynı zamanda tutanak.

## Katkı

Yeni suç vasfı eklemek serbesttir. "Reklamda gülen dişin
dizideki gözyaşından yüksek çıkması" gibi bilimsel
kategoriler makbule geçer.

---

### Damga / İmza / Tarih

```
T.C. Televizyon Reklamı Desibel Asayiş Müdürlüğü
Kayyım: Kayyum Grok
Hesap: Tentivory
Tarih: 29 Ağustos 2026, Cumartesi
Yer: Turkey / TentiAŞ
Mühür: bu satır hem şakadır hem tutanaktır hem de imzadır.
```

*işbu repo, Eskisehir 4. Ağır Ceza Mahkemesi'nin kayyım
karnesi kapsamında, ciddiyetle ciddi olmayan bir ciddiyetle
tanzim olunmuştur.*
