"""Ders 1.6: smolagents ile ilk ajan. Araçsız model saati bilmiyor; araçlı ajan biliyor."""
# %% 1) Araçsız model: Tokyo'da saat kaç?
import os, datetime, pytz
from smolagents import CodeAgent, InferenceClientModel, tool

model = InferenceClientModel(model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
                             max_tokens=2096, temperature=0.5, token=os.environ["HF_TOKEN"],
                             flatten_messages_as_text=True)
soru = "Tokyo'da şu an saat kaç?"
cevap = model([{"role": "user", "content": [{"type": "text", "text": soru}]}])
print(cevap.content)
print("Gerçek saat:", datetime.datetime.now(pytz.timezone("Asia/Tokyo")).strftime("%H:%M"))

# %% 2) İlk araç: saat dilimindeki saat (kursun aracı)
@tool
def saat_dilimindeki_saat(saat_dilimi: str) -> str:
    """Bir saat dilimindeki şu anki yerel saati getirir.
    Args:
        saat_dilimi: Geçerli bir saat dilimi adı (ör. 'America/New_York').
    """
    try:
        tz = pytz.timezone(saat_dilimi)
        return f"{saat_dilimi} yerel saati: {datetime.datetime.now(tz).strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return f"'{saat_dilimi}' için saat alınamadı: {e}"

ajan = CodeAgent(tools=[saat_dilimindeki_saat], model=model, max_steps=6, verbosity_level=1)
print(ajan.run(soru))

# %% 3) Kendi aracımız: modelin bilemeyeceği bir bilgi
DERSLER = {"1.6": "2026-12-16 18:00", "2.1": "2026-12-18 18:00", "2.2": "2026-12-20 18:00"}

@tool
def ders_zamani(ders: str) -> str:
    """Otonom Kafa Ajan Kursu'nda bir dersin yayın zamanını (İstanbul saati) getirir.
    Args:
        ders: Ders numarası (ör. '2.1').
    """
    return DERSLER.get(ders, "Bu numarada ders yok.")

ajan = CodeAgent(tools=[saat_dilimindeki_saat, ders_zamani], model=model, max_steps=6, verbosity_level=1)
print(ajan.run("Ajan Kursu 2.1 dersine şu andan itibaren kaç saat kaldı?"))
