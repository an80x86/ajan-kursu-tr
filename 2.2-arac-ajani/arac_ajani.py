"""Ders 2.2: araç çağıran ajanlar ve araçlar. Alfred partiye ikram ve tema arıyor."""
# %% 1) @tool ile araç: en iyi ikram firması
import os
from smolagents import CodeAgent, ToolCallingAgent, OpenAIServerModel, Tool, tool

# Model: Llama 3.3 70B, OpenRouter üzerinden (Hugging Face kredisi bitince aynı model burada da var)
model = OpenAIServerModel(model_id="meta-llama/llama-3.3-70b-instruct", max_tokens=2096,
                          api_base="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])

@tool
def ikram_bul(sorgu: str) -> str:
    """Gotham'daki en yüksek puanlı ikram firmasını döndürür.
    Args:
        sorgu: İkram firması aramak için bir arama terimi.
    """
    firmalar = {"Gotham İkram": 4.9, "Wayne Konağı Mutfağı": 4.8, "Gotham Etkinlik": 4.7}
    return max(firmalar, key=firmalar.get)

ajan = CodeAgent(tools=[ikram_bul], model=model, max_steps=5, verbosity_level=1)
print(ajan.run("Gotham'daki en yüksek puanlı ikram firmasının adı ne?"))

# %% 2) Tool sınıfıyla araç: süper kahraman partisi teması
class TemaAraci(Tool):
    name = "parti_temasi"
    description = "Kategoriye göre süper kahraman temalı bir parti fikri önerir."
    inputs = {"kategori": {"type": "string",
              "description": "Parti türü: 'klasik kahramanlar', 'kötü adam maskesi' ya da 'fütüristik gotham'."}}
    output_type = "string"

    def forward(self, kategori: str):
        temalar = {
            "klasik kahramanlar": "Adalet Gecesi: konuklar en sevdikleri kahraman kılığında gelir.",
            "kötü adam maskesi": "Gotham Kötüler Balosu: konuklar ünlü kötü adamlar gibi giyinir.",
            "fütüristik gotham": "Neo-Gotham Gecesi: neon ışıklar ve geleceğin aletleri.",
        }
        return temalar.get(kategori.lower(), "Tema bulunamadı. Kategoriler: klasik kahramanlar, kötü adam maskesi, fütüristik gotham.")

tema = TemaAraci()
ajan = CodeAgent(tools=[tema], model=model, max_steps=5, verbosity_level=1)
print(ajan.run("'Kötü adam maskesi' teması için iyi bir parti fikri ne olur?"))

# %% 3) Aynı araçlar, JSON yazan ajan: ToolCallingAgent
json_ajani = ToolCallingAgent(tools=[ikram_bul, tema], model=model, max_steps=5, verbosity_level=1)
print(json_ajani.run("'Kötü adam maskesi' teması için iyi bir parti fikri ne olur?"))

# %% 4) Aynı iş, iki ajan: üç tema + ikram firması
gorev = "Üç kategorinin üçü için de tema fikrini getir ve en yüksek puanlı ikram firmasını söyle."
for Sinif in (CodeAgent, ToolCallingAgent):
    a = Sinif(tools=[ikram_bul, tema], model=model, max_steps=8, verbosity_level=0)
    cevap = a.run(gorev)
    print(f"{Sinif.__name__}: {len(a.memory.steps) - 1} adım")
    print(cevap, "\n")
