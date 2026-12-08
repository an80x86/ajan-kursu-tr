"""Ders 1.3: Araç, dil modeline verilen bir fonksiyondur; model onu metinle 'çağırır', çalıştıran ajandır."""
# %% 1) Araçsız dil modeli: büyük çarpma
import os
from huggingface_hub import InferenceClient
istemci = InferenceClient(model="moonshotai/Kimi-K2.5", token=os.environ["HF_TOKEN"])

def sor(mesajlar, en_fazla=200):
    c = istemci.chat.completions.create(messages=mesajlar, max_tokens=en_fazla,
                                        extra_body={"thinking": {"type": "disabled"}})
    return c.choices[0].message.content.strip()

a, b = 48_271_939, 7_364_215
print("Model:", sor([{"role": "user", "content": f"{a} çarpı {b} kaç? Yalnızca sayıyı yaz."}]))
print("Doğru:", a * b)

# %% 2) Aracı elle tarif etmek
def hesap_makinesi(a: int, b: int) -> int:
    """İki tam sayıyı çarpar."""
    return a * b

tarif = "Araç adı: hesap_makinesi, Açıklama: İki tam sayıyı çarpar., Girdiler: a: int, b: int, Çıktı: int"
print(tarif)

# %% 3) Tool sınıfı ve @tool dekoratörü: tarifi koddan otomatik çıkarmak
import inspect

class Tool:
    def __init__(self, name, description, func, arguments, outputs):
        self.name, self.description, self.func = name, description, func
        self.arguments, self.outputs = arguments, outputs

    def to_string(self):
        girdiler = ", ".join(f"{ad}: {tur}" for ad, tur in self.arguments)
        return (f"Araç adı: {self.name}, Açıklama: {self.description}, "
                f"Girdiler: {girdiler}, Çıktı: {self.outputs}")

    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)

def tool(func):
    imza = inspect.signature(func)
    girdiler = [(p.name, p.annotation.__name__) for p in imza.parameters.values()]
    return Tool(func.__name__, func.__doc__ or "Açıklama yok.", func, girdiler, imza.return_annotation.__name__)

@tool
def hesap_makinesi(a: int, b: int) -> int:
    """İki tam sayıyı çarpar."""
    return a * b

print(hesap_makinesi.to_string())
print(hesap_makinesi(6, 7))

# %% 4) Tarif sistem mesajına gider; model aracı metinle çağırır, ajan çalıştırır
import json, re
sistem = f"""Aşağıdaki araçları kullanabilirsin:
{hesap_makinesi.to_string()}

Bir araç gerekiyorsa yalnızca şu JSON'u yaz ve dur:
{{"arac": "<araç adı>", "girdiler": {{...}}}}
Araç sonucu sana 'Gözlem:' diye verilince kullanıcıya cevabı yaz."""
mesajlar = [{"role": "system", "content": sistem},
            {"role": "user", "content": f"{a} çarpı {b} kaç?"}]
cagri = sor(mesajlar)
print("Model yazdı:", cagri)
istek = json.loads(re.search(r"\{.*\}", cagri, re.S).group())
sonuc = hesap_makinesi(**istek["girdiler"])          # aracı model değil, biz (ajan) çalıştırıyoruz
print("Ajan çalıştırdı:", sonuc)
mesajlar += [{"role": "assistant", "content": cagri}, {"role": "user", "content": f"Gözlem: {sonuc}"}]
print("Cevap:", sor(mesajlar))
