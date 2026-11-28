"""Ajanlık seviyeleri: aynı model, çıktısı programı ne kadar yönetiyor?"""
import os
from huggingface_hub import InferenceClient

istemci = InferenceClient(model="moonshotai/Kimi-K2.5", token=os.environ["HF_TOKEN"])

def sor(metin):
    cevap = istemci.chat.completions.create(
        messages=[{"role": "user", "content": metin}], max_tokens=200,
        extra_body={"thinking": {"type": "disabled"}})
    return cevap.choices[0].message.content.strip()

# 1) Basit işleyici: model çıktısı programın akışını etkilemez
print("1)", sor("Tek cümleyle: yapay zekâ ajanı nedir?"))

# 2) Yönlendirici: model çıktısı hangi yola gidileceğini seçer
istek = "Bana bir kahve yapar mısın?"
karar = sor(f"Bu isteği yerine getirmek için mutfağa gitmek gerekir mi? "
            f"Yalnızca EVET ya da HAYIR yaz.\nİstek: {istek}")
print("2)", karar, "->", "mutfağa git" if "EVET" in karar.upper() else "salonda kal")

# 3) Araç çağırıcı: model hangi fonksiyonun hangi girdiyle çalışacağını seçer
def kahve_yap(tur):
    return f"{tur} hazır."
def cay_demle(tur):
    return f"{tur} demlendi."
araclar = {"kahve_yap": kahve_yap, "cay_demle": cay_demle}
secim = sor("Araçlar: kahve_yap(tur), cay_demle(tur). İstek: 'Bir sade Türk kahvesi.'\n"
            "Başka hiçbir şey yazmadan yalnızca şu biçimde cevap ver: arac_adi|tur")
ad, tur = secim.splitlines()[-1].split("|")[:2]
print("3)", secim, "->", araclar[ad.strip()](tur.strip()))

# 4) Çok adımlı ajan: döngünün ne zaman biteceğine model karar verir
adimlar = ["mutfağa git", "kahve makinesini çalıştır", "kahveyi demle", "kahveyi getir"]
yapilan = []
for adim_no in range(1, 9):
    siradaki = sor(f"Görev: kahve getir. Yapılabilecek adımlar: {adimlar}. Yapılanlar: {yapilan}.\n"
                   "Sıradaki adımı aynen yaz; görev bittiyse yalnızca BİTTİ yaz.")
    if "BİTTİ" in siradaki.upper():
        break
    yapilan.append(siradaki)
    print(f"4) adım {adim_no}: {siradaki}")
print("4) model 'bitti' dedi:", len(yapilan), "adım")
