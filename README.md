E-Ticaret Müşteri Geri Kazanım (Win-back) Ajanı:
Bu proje, e-ticaret platformlarında çeşitli nedenlerle küsen veya alışverişi bırakan (churn) müşterileri geri kazanmak için otonom kararlar alan ve kişiselleştirilmiş iletişim süreçlerini yöneten bir Agentic AI iş akışıdır.

Sıradan chatbotların aksine, bu sistem müşteri değerini (LTV) ve şikayet geçmişini analiz ederek şirket politikaları çerçevesinde otonom kararlar alır ve bu kararları etik/ticari denetime tabi tutar.

🧠 Algoritmik Yapı ve Tasarım Desenleri
Proje mimarisi, Anthropic'in "Workflows" rehberinde tanımlanan iki temel tasarım deseni üzerine kurulmuştur:

1. Prompt Chaining (İstem Zincirleme)
İş akışı, tek bir büyük istem yerine, her biri bir önceki adımın çıktısını girdi olarak alan mantıksal adımlara bölünmüştür:

Analiz ve Strateji Ajanı: Müşteri verilerini ve şikayetini "Şirket Anayasası" (Company Policy) ile karşılaştırarak stratejik bir karar alır.

İletişim (Generation) Ajanı: Alınan stratejik kararı, empatik ve profesyonel bir e-posta taslağına dönüştürür.

2. Evaluator-Optimizer (Değerlendirici-İyileştirici)
Sistemin en kritik bileşeni, oluşturulan çıktının doğruluğunu ve güvenliğini denetleyen "Auditor" (Denetçi) katmanıdır:

Denetim Döngüsü: Oluşturulan e-posta taslağı, bir "Şirket Avukatı/Denetçisi" rolündeki ajan tarafından şirket politikalarına uyumluluk (tazminat limitleri, yasaklı ifadeler vb.) açısından kontrol edilir.

Güvenlik: Eğer taslak politikaları ihlal ediyorsa sistem "REDDEDİLDİ" durumu döndürerek hatalı iletişimin dış dünyaya sızmasını engeller.

🛠️ Kullanılan Teknolojiler ve Modeller
Python: Projenin temel geliştirme dili.

OpenAI API (GPT-4o & GPT-4o-mini): Karar verme ve denetim süreçleri için yüksek muhakeme yeteneğine sahip modeller.

Python-dotenv: API anahtarları gibi hassas verilerin yönetimi için.

🚀 Kurulum ve Kullanım
1- Gerekli kütüphaneleri yükleyin:
    pip install openai python-dotenv
2- .env dosyanızı oluşturun ve API anahtarınızı ekleyin:
    OPENAI_API_KEY=your_api_key_here
3- Projeyi çalıştırın:
    python "Win-back method.py"

📊 Örnek Senaryolar
Proje içerisinde farklı müşteri segmentleri (VIP, Standart) ve farklı şikayet türleri (Keyfi iade, Gecikme) için otonom olarak üretilen test senaryoları ve denetim çıktıları bulunmaktadır.
  
