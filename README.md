# Yapay Zekâ Ajanları Kursu: Türkçe

Hugging Face'in ücretsiz [AI Agents Course](https://huggingface.co/learn/agents-course) kursunun
Türkçe, uygulamalı anlatımı. Her dersin YouTube videosu ve Colab defteri bu depoda.
Kursun akışı aynen takip ediliyor; seriyi bitiren kursun iki sertifikasını da alabilecek durumda olur.

| Ders | Konu | Defter |
|---|---|---|
| 1.1 | Ajan nedir? Hesap, token ve ajanlığın dört seviyesi | [`1.1-ajan-nedir/1.1_ajan_nedir.ipynb`](1.1-ajan-nedir/1.1_ajan_nedir.ipynb) |
| 1.2 | Dil modeli nasıl yazar? Token, EOS, sohbet şablonu, sistem mesajı | [`1.2-llm-mesajlar/1.2_dil_modeli.ipynb`](1.2-llm-mesajlar/1.2_dil_modeli.ipynb) |
| 1.3 | Araçlar: tarif, `@tool` dekoratörü, modelin aracı metinle çağırması | [`1.3-araclar/1.3_araclar.ipynb`](1.3-araclar/1.3_araclar.ipynb) |
| 1.4 | Düşünce → Eylem → Gözlem: ReAct döngüsünü kendi kodumuzla kurmak | [`1.4-dongu/1.4_dongu.ipynb`](1.4-dongu/1.4_dongu.ipynb) |
| 1.5 | Sahte ajan kütüphanesi: gözlemi model mi yazıyor, araç mı? | [`1.5-sahte-ajan/1.5_sahte_ajan.ipynb`](1.5-sahte-ajan/1.5_sahte_ajan.ipynb) |
| 1.6 | smolagents ile ilk ajan: saat aracı + kendi aracımız, Space ve sertifika | [`1.6-ilk-ajan/1.6_ilk_ajan.ipynb`](1.6-ilk-ajan/1.6_ilk_ajan.ipynb) |
| 2.1 | smolagents neden, kod ajanları: menü aracı, kod mu JSON mu, saat dilimi ve izinli modüller | [`2.1-kod-ajani/2.1_kod_ajani.ipynb`](2.1-kod-ajani/2.1_kod_ajani.ipynb) |
| 2.2 | Araçlar ve araç çağıran ajanlar: @tool, Tool sınıfı, ToolCallingAgent ile CodeAgent karşılaştırması | [`2.2-arac-ajani/2.2_arac_ajani.ipynb`](2.2-arac-ajani/2.2_arac_ajani.ipynb) |
| 2.3 | Getirme ajanları (ajan destekli RAG): BM25 arama aracı, klasik RAG ile getirme ajanı karşılaştırması, Türkçe ekler | [`2.3-getirme-ajani/2.3_getirme_ajani.ipynb`](2.3-getirme-ajani/2.3_getirme_ajani.ipynb) |
| 2.4 | Çoklu ajan (yönetici + uzman, managed_agents) ve görsel ajan (davetiye kontrolü, images) | [`2.4-coklu-ajan/2.4_coklu_ajan.ipynb`](2.4-coklu-ajan/2.4_coklu_ajan.ipynb) |

## Başlarken

1. Ücretsiz bir [Hugging Face](https://huggingface.co) hesabı açın.
2. **Settings → Access Tokens** sayfasından **Read** yetkili bir token oluşturun.
3. Defteri Colab'da açın, soldaki anahtar simgesinden tokenı `HF_TOKEN` adıyla kaydedin.
   Kendi bilgisayarınızda Jupyter ile çalıştıracaksanız tokenı `HF_TOKEN` ortam değişkeni olarak verin.

Yeni dersler gün aşırı eklenir.

## Kaynak ve lisans

Ders içeriği [huggingface/agents-course](https://github.com/huggingface/agents-course) kursundan
uyarlanmıştır (Apache-2.0). Türkçe açıklamalar ve örnek kodlar da Apache-2.0 ile yayımlanır; bkz. `LICENSE`.
