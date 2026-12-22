"""Ders 2.3: getirme ajanları (ajan destekli RAG). Alfred'in parti notlarından bilgi getiren ajan."""
# %% 1) Bilgi tabanı ve BM25 arama aracı
import os, warnings
warnings.filterwarnings("ignore")
from langchain_community.docstore.document import Document
from langchain_community.retrievers import BM25Retriever
from smolagents import CodeAgent, OpenAIServerModel, Tool

model = OpenAIServerModel(model_id="meta-llama/llama-3.3-70b-instruct", max_tokens=2096,
                          api_base="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])

notlar = [
    "Konuk notu: Robin'in fıstık alerjisi var, tabağına fıstık girmemeli.",
    "Menü: Joker'in Gülümseme Kurabiyesi fıstık ezmesiyle yapılır.",
    "Menü: Hulk'un Yeşil Smoothie'si ıspanak ve elmayla hazırlanır.",
    "Menü: Demir Adam'ın Güç Bifteği ızgarada pişirilir.",
    "Konuk notu: Batgirl vejetaryen, et yemiyor.",
    "Eğlence: DJ saat 21:00'de başlar, Batman temalı şarkılar çalar.",
    "Süsleme: bahçeye Gotham silüeti yansıtılacak.",
    "Robin partiye motosikletle gelecek; otopark konağın arkasında.",
    "Menü değişikliği için son gün Cuma; şefe Alfred haber verecek.",
    "Batman konuşmasını gece yarısı yapacak.",
]
belgeler = [Document(page_content=n) for n in notlar]

class NotArama(Tool):
    name = "parti_notlari"
    description = "Alfred'in parti notlarında BM25 ile sözcük araması yapar, en uygun 2 notu döndürür."
    inputs = {"sorgu": {"type": "string", "description": "Aranacak sözcükler."}}
    output_type = "string"

    def __init__(self, belgeler, **kw):
        super().__init__(**kw)
        self.arayici = BM25Retriever.from_documents(belgeler, k=2)

    def forward(self, sorgu: str) -> str:
        return "\n".join("- " + b.page_content for b in self.arayici.invoke(sorgu))

arama = NotArama(belgeler)
soru = "Robin hangi yiyeceğe alerjik ve menüdeki hangi yemekte o var?"
print(arama.forward(soru))

# %% 2) Klasik RAG: soruyla tek arama, sonra cevap
bulunan = arama.forward(soru)
mesaj = [{"role": "user", "content": f"Yalnızca şu notlara dayanarak cevap ver:\n{bulunan}\n\nSoru: {soru}"}]
print(model(mesaj).content)

# %% 3) Getirme ajanı: aramayı ajan yönetiyor
ajan = CodeAgent(tools=[arama], model=model, max_steps=6, verbosity_level=1)
print(ajan.run(soru))
