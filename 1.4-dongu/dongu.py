"""Ders 1.4: Ajan bir döngüdür: Düşünce -> Eylem -> Gözlem, hedefe ulaşana kadar."""
# %% 1) Araçsız, adım adım düşünerek (Chain-of-Thought)
import os, json, re
from huggingface_hub import InferenceClient
istemci = InferenceClient(model="moonshotai/Kimi-K2.5", token=os.environ["HF_TOKEN"])

def sor(mesajlar, en_fazla=400):
    c = istemci.chat.completions.create(messages=mesajlar, max_tokens=en_fazla,
                                        extra_body={"thinking": {"type": "disabled"}})
    return c.choices[0].message.content.strip()

soru = "48271939 ile 7364215'i çarp, sonuca 123456789 ekle. Sonuç kaç?"
dogru = 48271939 * 7364215 + 123456789
cevap = sor([{"role": "user", "content": soru + " Adım adım düşünelim."}], en_fazla=1500)
print(cevap[-300:])
print("Doğru:", dogru)

# %% 2) Sistem mesajı: araçlar + Düşünce/Eylem/Gözlem kuralı
def carp(a: int, b: int) -> int:
    """İki tam sayıyı çarpar."""
    return a * b

def topla(a: int, b: int) -> int:
    """İki tam sayıyı toplar."""
    return a + b

araclar = {"carp": carp, "topla": topla}
sistem = """Soruları cevaplamak için şu araçları kullanabilirsin:
carp: İki tam sayıyı çarpar. Girdiler: a: int, b: int
topla: İki tam sayıyı toplar. Girdiler: a: int, b: int

Her adımda tam olarak şu biçimi kullan:
Düşünce: bir sonraki adımda ne yapman gerektiği
Eylem: {"arac": "<araç adı>", "girdiler": {"a": ..., "b": ...}}
Gözlem: aracın sonucu

Gözlem'i sen yazma; onu sana biz vereceğiz. Cevabı bildiğinde şunu yaz:
Düşünce: Artık cevabı biliyorum.
Son cevap: <sayı>"""

mesajlar = [{"role": "system", "content": sistem}, {"role": "user", "content": soru}]
adim = sor(mesajlar).split("Gözlem:")[0].strip()   # Gözlem'den sonrasını kesiyoruz: onu araç verecek
print(adim)

# %% 3) Eylemi ayrıştır, aracı çalıştır, gözlemi ekle
eylem = json.loads(re.search(r"Eylem:\s*(\{.*\})", adim, re.S).group(1))
gozlem = araclar[eylem["arac"]](**eylem["girdiler"])
print("Ajan çalıştırdı:", eylem["arac"], eylem["girdiler"], "->", gozlem)
mesajlar += [{"role": "assistant", "content": adim}, {"role": "user", "content": f"Gözlem: {gozlem}"}]

# %% 4) Döngü: son cevap gelene kadar düşün, eyle, gözlemle
while True:
    adim = sor(mesajlar).split("Gözlem:")[0].strip()
    print(adim, "\n")
    if "Son cevap:" in adim:
        break
    eylem = json.loads(re.search(r"Eylem:\s*(\{.*\})", adim, re.S).group(1))
    gozlem = araclar[eylem["arac"]](**eylem["girdiler"])
    print("Gözlem:", gozlem, "\n")
    mesajlar += [{"role": "assistant", "content": adim}, {"role": "user", "content": f"Gözlem: {gozlem}"}]
print("Doğru:", dogru)
