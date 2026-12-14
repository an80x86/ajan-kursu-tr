"""Ders 1.5: Sahte ajan kütüphanesi. Gözlemi kim yazıyor: model mi, araç mı?"""
# %% 1) Sistem mesajı: araç tarifi + döngü kuralları
import os, json, re
from huggingface_hub import InferenceClient
istemci = InferenceClient(model="moonshotai/Kimi-K2.5", token=os.environ["HF_TOKEN"])

sistem = """Soruları cevaplamak için şu aracı kullanabilirsin:
hava_durumu: Bir şehrin şu anki hava durumunu getirir. Girdi: sehir: str

Her zaman şu biçimi kullan:
Düşünce: bir sonraki adımda ne yapman gerektiği
Eylem: {"arac": "hava_durumu", "girdiler": {"sehir": "..."}}
Gözlem: aracın sonucu
... (Düşünce/Eylem/Gözlem gerektiği kadar tekrarlanabilir)
Düşünce: Artık cevabı biliyorum.
Son cevap: sorunun cevabı"""

mesajlar = [{"role": "system", "content": sistem},
            {"role": "user", "content": "Londra'da hava nasıl?"}]
print(len(mesajlar), "mesaj hazır")

# %% 2) Modeli serbest bırakıyoruz
def sor(mesajlar):
    c = istemci.chat.completions.create(messages=mesajlar, max_tokens=300,
                                        extra_body={"thinking": {"type": "disabled"}})
    return c.choices[0].message.content.strip()

serbest = sor(mesajlar)
print(serbest)

# %% 3) Gözlem'den önce duruyoruz, aracı biz çalıştırıyoruz
def hava_durumu(sehir):
    return f"{sehir}: güneşli, sıcaklık düşük"

adim = serbest.split("Gözlem:")[0].strip()
eylem = json.loads(re.search(r"Eylem:\s*(\{.*\})", adim, re.S).group(1))
gozlem = hava_durumu(**eylem["girdiler"])
print(adim)
print("Gözlem:", gozlem, " <- bunu araç yazdı")

# %% 4) Gerçek gözlemi ekleyip devam ettiriyoruz
mesajlar += [{"role": "assistant", "content": adim},
             {"role": "user", "content": f"Gözlem: {gozlem}"}]
print(sor(mesajlar))
