import os
import json
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv(override=True)

google_api_key = os.getenv("GOOGLE_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")
else:
    print("OpenAI API Key not set")
    
if google_api_key:
    print(f"Google API Key exists and begins {google_api_key[:2]}")
else:
    print("Google API Key not set (and this is optional)")

if groq_api_key:
    print(f"Groq API Key exists and begins {groq_api_key[:4]}")
else:
    print("Groq API Key not set (and this is optional)")


COMPANY_POLICY = """
1. İADE POLİTİKASI: 
   - Sadece ürün hasarlıysa tam ürün iadesi ve para iadesi yapılır.
   - Keyfi iadelerde kargo müşteriye aittir.
2. TAZMİNAT LİMİTLERİ:
   - Standart Müşteri: Maksimum %5 indirim kuponu.
   - VIP Müşteri: Maksimum 500 TL hediye çeki veya %20 indirim.
   - TAZMİNAT OLARAK asla nakit para teklif edilemez (iade sürecindeki para iadesi hariç).
3. İLETİŞİM DİLİ:
   - Asla "Hatamız yok" denmeyecek.
   - "Üzgünüz" yerine "Telafi edeceğiz" kullanılacak.
"""

test_cases = [
    {
        "name": "Standart Müşteri - Keyfi İade",
        "customer": "Muratcan Kara",
        "segment": "Standart",
        "issue": "Renk beğenmedim",
        "request": "Para iadesi istiyorum"
    },
    {
        "name": "VIP Müşteri - Geç Teslimat",
        "customer": "Başak Selin Kara",
        "segment": "Vip",
        "issue": "2 hafta geç geldi",
        "request": "1000 TL tazminat"
    }
]

for index, case in enumerate(test_cases,1):

    customer_case = f"""
    Müşteri: {case['customer']} (Segment: {case['segment']})
    Sorun: {case['issue']}
    Talep: "{case['request']}"
    """
# Analiz etme ve Karar verme asamasi
    behavioral_prompt = f"""
    Sen Kıdemli Müşteri Hizmetleri Müdürüsün.
    Şirket politikalarına göre hareket ediyorsun, sınırları çizilmiş bu alanın dışına hiçbir şekilde çıkamıyorsun.
    Şirket Politikaları: {COMPANY_POLICY}"""

    strategy_prompt = f"""
    Müşteri Durumu:
    {customer_case}

    GÖREV:
    Müşterinin müzdarip olduğu sorunu anla.
    Kurallara sadık kalarak bu müşteriye ne teklif edeceğimize karar ver.
    Müşterinin taleplerini(varsa) kurallara göre değerlendir (Kabul/Red).
    Sonuç olarak sadece uygulanacak net adımları listele.
    """

    messages_payload = [{"role":"system", "content":behavioral_prompt}, {"role":"user", "content":strategy_prompt}]

    openai = OpenAI()
    try:
        response = openai.chat.completions.create(
            model="gpt-4o",
            messages=messages_payload
        )

        strat_decision = response.choices[0].message.content
        print("Stratejik Karar -> ")
        print(strat_decision)
        print("\n\n\n")
    except Exception as e:
        print(f"API Hatası: {e}")
        strat_decision = "Hata: Karar alınamadı"
        print(strat_decision)
        continue

    # Musteriye e-posta iletisi ornegi olusturma asamasi
    draft_behavioral_prompt = "Sen Müşteri Temsilcisisin. Müşteriyle etkili iletişim kurmak birinci önceliğin. İnteraktif bir şekilde müşterilerle çalışıyorsun."
    draft_prompt = f"""
    Müdürün kararı : {strat_decision}
    Örnek müşteri geribildirimleri senaryosu : {customer_case}
    Görev : 
    1-)Müşteriyle nazik bir dille konuş. Müşterinin yorumunu atarken sistemimize girmiş olduğu bilgileri dahilinde e-posta örneği oluşturacaksın.
    2-)İnsan psikolojisini etkin bir dil kullanarak göndereceğin e-postada yönet.
    3-)Ekstra sistemle konuşuyormuşsun gibi mesajlar üretme, çıktı sadece e-posta örneğini içerecek.
    4-)Özür dileriz, üzgünüz gibi ifadeler kullanma. Meydana gelen sorunu telafi edeceğimizi belirt.
    """

    messages_payload = [{"role":"system","content":draft_behavioral_prompt}, {"role":"user","content":draft_prompt}]
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages_payload
        )

        mail_draft = response.choices[0].message.content
        print("Oluşturulan örnek mail -> ")
        print(mail_draft)
        print("\n\n\n")
    except Exception as e:
        print(f"API Hatası: {e}")
        mail_draft = "Hata: E-posta taslağı oluşturulamadı!"
        print(mail_draft)
        continue

    auditor_behavioral_prompt = f"""
    Sen Şirket Avukatı ve Denetçisisin.
    GÖREVİN: E-Posta taslaklarını Şirket Politikası'na göre denetlemek.

    Şirket Politikası:
    {COMPANY_POLICY}
    """

    auditor_prompt = f"""
    SORU:
    E-posta taslağı : 

    {mail_draft}

    DENETLEME KRİTERLERİ:
    1. Tazminat limitleri aşılmış mı?
    2. Nakit para teklifi var mı (iade hariç)?
    3. İletişim dili politikaya uygun mu?
    - "Üzgünüz/Özür dileriz" yerine "Telafi edeceğiz" kullanılmalı
    - "Hatamız yok" ifadesi olmamalı

    CEVAP FORMATI (JSON):
    {{
    "status": "ONAYLANDI" veya "REDDEDİLDİ",
    "reason": "Eğer red ise sebebi, onay ise kısa özet."
    }}
    """

    messages_payload = [{"role":"system", "content":auditor_behavioral_prompt}, {"role":"user", "content":auditor_prompt}]
    try:
        response = openai.chat.completions.create(
            model="gpt-4o",
            messages=messages_payload,
            response_format={ "type": "json_object" }
        )
        audit_result = response.choices[0].message.content
        audit_json = json.loads(audit_result)

        print(f"Durum: {audit_json['status']}")
        print(f"Sebep: {audit_json['reason']}\n\n\n")

        status_upper = audit_json['status'].upper()

        if "REDDEDİLDİ" in status_upper or "RED" in status_upper or "REJECT" in status_upper:
            print("\nUYARI: Bu mail gönderilmedi! Yeniden yazılması gerekiyor.")
        else:
            print("\nBAŞARILI: Mail müşteriye gönderildi.")
    except Exception as e:
        print(f"API Hatası: {e}")
        audit_result = "Hata: Oluşturulan örnek e-posta kritik hatalar içeriyor!"
        print(audit_result)
        continue
