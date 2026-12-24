"""Ders 2.4: çoklu ajan sistemleri ve görsel ajanlar. Alfred'in partisi devam ediyor."""
# %% 1) Model, parti notları ve arama aracı (ders 2.3'ten)
import os, warnings
warnings.filterwarnings("ignore")
from langchain_community.docstore.document import Document
from langchain_community.retrievers import BM25Retriever
from smolagents import CodeAgent, OpenAIServerModel, Tool, tool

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

class NotArama(Tool):
    name = "parti_notlari"
    description = "Alfred'in parti notlarında BM25 ile sözcük araması yapar, en uygun 2 notu döndürür."
    inputs = {"sorgu": {"type": "string", "description": "Aranacak sözcükler."}}
    output_type = "string"

    def __init__(self, notlar, **kw):
        super().__init__(**kw)
        self.arayici = BM25Retriever.from_documents([Document(page_content=n) for n in notlar], k=2)

    def forward(self, sorgu: str) -> str:
        return "\n".join("- " + b.page_content for b in self.arayici.invoke(sorgu))

arama = NotArama(notlar)
soru = "Robin hangi yiyeceğe alerjik ve menüdeki hangi yemekte o var?"

# %% 2) Çoklu ajan: yönetici ajan, not arama işini uzman ajana veriyor
not_ajani = CodeAgent(tools=[arama], model=model, max_steps=6, name="not_ajani",
                      description="Alfred'in parti notlarında arama yapar. Ona ne bulmasını istediğini tam bir cümleyle yaz.")
yonetici = CodeAgent(tools=[], model=model, managed_agents=[not_ajani], max_steps=6, verbosity_level=1)
print(yonetici.run(soru))

# %% 3) Görsel ajan: kapıdaki konuğun davetiyesine bakıyor
from PIL import Image
gorsel_model = OpenAIServerModel(model_id="meta-llama/llama-4-maverick", max_tokens=2096,
                                 api_base="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])

@tool
def davetiye_kaydi(konuk: str) -> str:
    """Alfred'in defterinde konuğa verilen davetiyenin numarasını döndürür.
    Args:
        konuk: Konuğun adı ve soyadı.
    """
    defter = {"Selina Kyle": "0471", "Barbara Gordon": "0388", "Dick Grayson": "0512"}
    return defter.get(konuk, "Bu adla davetiye verilmedi.")

kapi = "Kapıdaki konuk bu davetiyeyi gösterdi. Davetiye gerçek mi? Deftere bak, içeri alınmalı mı, evet ya da hayır diye cevap ver."
gorsel_ajan = CodeAgent(tools=[davetiye_kaydi], model=gorsel_model, max_steps=4, verbosity_level=1)
print(gorsel_ajan.run(kapi, images=[Image.open("davetiye_sahte.png")]))
