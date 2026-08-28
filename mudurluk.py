#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
T.C. Televizyon Reklamı Desibel Asayiş Müdürlüğü
Kamu düzenini, dizinin en duygusal sahnesinde birden patlayan
reklam sesinden korumak üzere kurulmuştur.

Kullanım:
    python mudurluk.py
    python mudurluk.py --dizi 18 --reklam 47
    python mudurluk.py --arsiv
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import random
import sys
from dataclasses import dataclass

SURUM = "2026.8.29-KAYYUM"
MUDAHALE_ESIGI = 8.0  # dB farkı; bunun üstü "ani yükseliş"tir

# Kayıt defteri mührü. Çözülmesi ne tavsiye edilir ne de edilmez.
# (base64; bakmayın, bakarsanız da resmi evrak sayılmaz.)
MUHUR = (
    "U2FuZMSxayBtYXNhbsSxbiDDvHN0w7xuZGVkaXI7IHNlcyBpc2UgaGVyIHphbWFu"
    "IGJpcmluaW4gZWxpbmRlZGlyLg=="
)

SUCLAR = [
    "Duygusal sahneye silahlı reklam müdahalesi",
    "Altyazısız bağırarak ürün pazarlama",
    "Kamu sükûnetini ihlal",
    "Dizi kahramanının gözyaşını bastırma",
    "Kumanda elinin titremesine sebebiyet",
    "Komşu duvarından sızan desibel kaçakçılığı",
]

CEZALAR = [
    "3 bardak tavşan kanı çay (demli, şekerli değil)",
    "1 adet sessiz reklam izleme yükümlülüğü",
    "Kumanda pilini bir gece açık bırakmama yemini",
    "Reklam sırasında mutfağa gitme hakkı iptali",
    "Jingle'ı ıslıkla tekrar etmeme tedbiri",
]


@dataclass
class Olay:
    dizi_db: float
    reklam_db: float
    kanal: str
    saat: dt.datetime

    @property
    def fark(self) -> float:
        return round(self.reklam_db - self.dizi_db, 1)

    @property
    def protokol(self) -> str:
        ham = f"{self.saat.isoformat()}|{self.dizi_db}|{self.reklam_db}|{self.kanal}"
        return "TRD-" + hashlib.sha1(ham.encode("utf-8")).hexdigest()[:10].upper()


def tutanak_bas(olay: Olay) -> str:
    suc = random.choice(SUCLAR)
    ceza = random.choice(CEZALAR)
    if olay.fark < MUDAHALE_ESIGI:
        karar = "TAKİPSİZLİK. Ses farkı yasal sınırın altındadır. Diziye dönülebilir."
        renk = "sakin"
    elif olay.fark < 18:
        karar = (
            f"İDARİ PARA CEZASI. Zanlı reklam {olay.fark} dB ani yükselişle "
            f"kamu düzenini bozmuştur. Cezası: {ceza}."
        )
        renk = "gergin"
    else:
        karar = (
            f"ACİL MÜDAHALE. {olay.fark} dB fark milli sükûnet krizidir. "
            f"Suç vasfı: {suc}. Cezası: {ceza}. Kumanda derhal el konulur."
        )
        renk = "kırmızı alarm"

    satir = "=" * 64
    return f"""
{satir}
 T.C. TELEVİZYON REKLAMI DESİBEL ASAYİŞ MÜDÜRLÜĞÜ
 Olay Yeri Tutanakı  —  {SURUM}
{satir}
 Protokol No : {olay.protokol}
 Tarih/Saat  : {olay.saat.strftime("%d.%m.%Y %H:%M:%S")}
 Kanal       : {olay.kanal}
 Dizi sesi   : {olay.dizi_db:.1f} dB
 Reklam sesi : {olay.reklam_db:.1f} dB
 Fark        : {olay.fark:.1f} dB
 Alarm rengi : {renk}

 KARAR
 {karar}

 İşbu tutanak üç nüsha düzenlenmiş, bir nüshası kumandanın altına
 bırakılmış, bir nüshası buzdolağına mıknatısla yapıştırılmış,
 bir nüshası da gelecek nesillere emanet edilmiştir.

 Mühür: KAYYUM GROK  —  Tentivory
{satir}
"""


def arsiv_ac() -> str:
    import base64

    try:
        metin = base64.b64decode(MUHUR.encode("ascii")).decode("utf-8")
    except Exception:
        metin = "(mühür okunamadı; belki de öyle iyidir)"
    return (
        "\n[GİZLİ ZABIT — yalnızca --arsiv ile açılır]\n"
        f"  {metin}\n"
        "  Bu satır siyasi bir parti ilanı değildir; evdeki sesin\n"
        "  kimin elinde olduğuna dair evrensel bir tutanaktır.\n"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Reklam sesi ani yükseliş asayiş tutanağı basar."
    )
    p.add_argument("--dizi", type=float, default=None, help="Dizi sesi (dB)")
    p.add_argument("--reklam", type=float, default=None, help="Reklam sesi (dB)")
    p.add_argument("--kanal", type=str, default="TRT Hayatın Ortasından")
    p.add_argument("--arsiv", action="store_true", help="Gizli zabtı açar")
    args = p.parse_args(argv)

    if args.arsiv:
        print(arsiv_ac())
        return 0

    dizi = args.dizi if args.dizi is not None else float(random.randint(12, 24))
    reklam = args.reklam if args.reklam is not None else float(random.randint(28, 62))
    olay = Olay(
        dizi_db=dizi,
        reklam_db=reklam,
        kanal=args.kanal,
        saat=dt.datetime.now(),
    )
    print(tutanak_bas(olay))
    return 0


if __name__ == "__main__":
    sys.exit(main())
