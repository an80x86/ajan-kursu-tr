"""Ders 2.1: smolagents neden, kod ajanları. Alfred partiyi hazırlıyor."""
# %% 1) Kendi aracımızla menü: kod ajanı
import os, datetime
from smolagents import CodeAgent, ToolCallingAgent, InferenceClientModel, tool

model = InferenceClientModel(model_id="Qwen/Qwen2.5-Coder-32B-Instruct", max_tokens=2096,
                             token=os.environ["HF_TOKEN"], flatten_messages_as_text=True)

@tool
def menu_oner(etkinlik: str) -> str:
    """Partinin türüne göre bir menü önerir.
    Args:
        etkinlik: Partinin türü. İzin verilen değerler:
            "gunluk": gündelik parti, "resmi": resmi parti, "superkahraman": süper kahraman partisi.
    """
    menuler = {"gunluk": "Pizza, atıştırmalık ve içecek.",
               "resmi": "Şaraplı ve tatlılı üç çeşit akşam yemeği.",
               "superkahraman": "Enerji veren, sağlıklı açık büfe."}
    return menuler.get(etkinlik, "Uşağa özel menü.")

ajan = CodeAgent(tools=[menu_oner], model=model, max_steps=6, verbosity_level=1)
print(ajan.run("Resmi bir parti için menü hazırla."))

# %% 2) Kod mu, JSON mu? Üç menüyü birden isteyelim
gorev = "Gündelik, resmi ve süper kahraman partileri için üç menüyü de getir."
kod_ajani = CodeAgent(tools=[menu_oner], model=model, max_steps=6, verbosity_level=1)
print(kod_ajani.run(gorev))
print("Kod ajanı adım sayısı:", len(kod_ajani.memory.steps) - 1)
json_ajani = ToolCallingAgent(tools=[menu_oner], model=model, max_steps=6, verbosity_level=-1)
try:
    json_ajani.run(gorev)
except Exception as e:
    print("JSON ajanı çalışmadı:", str(e).split("'message': '")[-1].split(". Try")[0])

# %% 3) Hazırlık ne zaman biter? Colab gibi saati UTC olan bir makinede
import time
os.environ["TZ"] = "UTC"; time.tzset()   # Colab'ın saati UTC'dir
gorev = """Alfred partiye hazırlanıyor. Görevler:
1. İçecekler: 30 dakika  2. Konağı süslemek: 60 dakika
3. Menü: 45 dakika  4. Müzik listesi: 45 dakika
Hepsine şimdi sırayla başlarsak parti İstanbul saatiyle kaçta hazır olur?"""
ajan = CodeAgent(tools=[], model=model, max_steps=6, verbosity_level=1)
print(ajan.run(gorev))
istanbul = datetime.timezone(datetime.timedelta(hours=3))
dogru = lambda: (datetime.datetime.now(istanbul) + datetime.timedelta(minutes=180)).strftime("%H:%M")
print("Doğru cevap:", dogru())

# %% 4) Ajana iki modül daha izin verelim
ajan = CodeAgent(tools=[], model=model, max_steps=6, verbosity_level=1,
                 additional_authorized_imports=["zoneinfo", "pytz"])
print(ajan.run(gorev))
print("Doğru cevap:", dogru())
