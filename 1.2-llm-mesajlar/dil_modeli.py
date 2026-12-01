"""Ders 1.2: dil modeli token token yazar; sohbet de aslında tek bir metindir."""
# %% 1) Token: model kelimeyle değil, parçalarla çalışır
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

ad = "HuggingFaceTB/SmolLM2-135M-Instruct"
tok = AutoTokenizer.from_pretrained(ad)
for cumle in ["interesting", "Kahve yapabilir misin?", "Can you make coffee?"]:
    parcalar = tok.tokenize(cumle)
    print(f"{len(parcalar):2} token | {cumle} -> {parcalar}")
print("Sözlük boyutu:", len(tok), "| bitiş tokenı (EOS):", tok.eos_token)

# %% 2) Sıradaki token: model her adımda tek bir token seçer
model = AutoModelForCausalLM.from_pretrained(ad)
metin = "The capital of France is"
girdi = tok(metin, return_tensors="pt")
with torch.no_grad():
    olasilik = model(**girdi).logits[0, -1].softmax(-1)
en_iyi = olasilik.topk(5)
for p, i in zip(en_iyi.values, en_iyi.indices):
    print(f"{p.item():6.1%}  {tok.decode(i)!r}")

# %% 3) Otoregresif döngü: seçilen token girdiye eklenir, EOS gelene kadar
mesajlar = [{"role": "user", "content": "What is the capital of France?"}]
ids = tok.apply_chat_template(mesajlar, add_generation_prompt=True, return_tensors="pt", return_dict=True)["input_ids"]
for adim in range(30):
    with torch.no_grad():
        sonraki = model(ids).logits[0, -1].argmax()
    ids = torch.cat([ids, sonraki.view(1, 1)], dim=1)
    print(adim + 1, repr(tok.decode(sonraki)))
    if sonraki.item() == tok.eos_token_id:
        break

# %% 4) Sohbet şablonu: mesaj listesi modele tek bir metin olarak gider
sohbet = [
    {"role": "system", "content": "Sen yardımsever bir asistansın."},
    {"role": "user", "content": "Siparişimle ilgili yardım lazım."},
    {"role": "assistant", "content": "Tabii, sipariş numaranızı yazar mısınız?"},
    {"role": "user", "content": "SIPARIS-123"},
]
print(tok.apply_chat_template(sohbet, tokenize=False, add_generation_prompt=True))
diger = AutoTokenizer.from_pretrained("microsoft/Phi-3.5-mini-instruct")
print(diger.apply_chat_template(sohbet, tokenize=False, add_generation_prompt=True))

# %% 5) Sistem mesajı davranışı belirler
import os
from huggingface_hub import InferenceClient
istemci = InferenceClient(model="moonshotai/Kimi-K2.5", token=os.environ["HF_TOKEN"])
for etiket, sistem in [("kibar", "Sen kibar ve yardımsever bir müşteri temsilcisisin. Tek cümleyle cevap ver."),
                       ("asi", "Sen asi bir müşteri temsilcisisin, kullanıcının isteğine uymazsın. Tek cümleyle cevap ver.")]:
    cevap = istemci.chat.completions.create(
        messages=[{"role": "system", "content": sistem},
                  {"role": "user", "content": "Siparişim nerede?"}],
        max_tokens=100, extra_body={"thinking": {"type": "disabled"}})
    print(etiket, "->", cevap.choices[0].message.content.strip())
