Hermes Agent 1.1.1 + markitdown paketi yayınlandı.

Bu pakete Hermes'in yanında bizden bir ek geldi: Microsoft'un açık kaynak markitdown aracını pakete biz ekledik, Hermes'in kendi paketinde bu araç yer almamaktadır. markitdown; Word, Excel, PowerPoint, PDF, HTML ve Outlook `.msg` dosyalarını internet gerektirmeden Markdown'a çevirmektedir. Böylece şartname, rapor ve tablo gibi belgeler Hermes'in rahatça okuyabileceği bir metne dönüşmektedir. Çeviri kendi bilgisayarınızda yapılmakta, kaynak dosya değişmemektedir.

Kullanmak için sohbette `/markitdown` yazıp dosyanın yolunu verebilir ya da terminalde `markitdown "dosya.docx" -o "dosya.md"` komutunu çalıştırabilirsiniz. Araçta OCR bulunmamaktadır, bu yüzden taranmış belgeler metin vermemektedir. Bundan sonraki Hermes paketlerinde de markitdown en güncel kararlı sürümüyle yer alacaktır.

Hermes Agent 1.1.1 bir yama sürümüdür. Hermes Mobile uygulamalarının v1.1.0 gateway'ine giriş yapamaması sorunu giderildi. Sohbet sıkıştırılırken yazılan özetler daha kısa tutulmakta, sohbete eklenen video ve ses dosyaları sonraki mesajlarda da modele gönderilmektedir. Masaüstündeki dosya önizlemesinde Ctrl+F ile arama yapılabilmektedir.

Paket internetsiz çalışmaya devam etmektedir. Chromium paketin içinde geldiği için tarayıcı aracı ilk kullanımda indirme yapmamaktadır. Yerel llama.cpp motorları pakette bulunmamaktadır, modeller şirket içindeki sunuculardan gelmeye devam etmektedir. v1.0.7 paketi Windows 11'de de denendi ve sorun çıkmadı.

Güncellemek için yeni zip dosyasını alın ve SHA256 değerini paketteki kayıtla karşılaştırın. Ardından mevcut Kurulum Asistanı'nı zip dosyasının yanında çalıştırın. Asistan paket sürümünü v1.1.1 olarak göstermektedir. Kurulum sırasında ayarlar, sohbetler ve sertifika yedeklenmektedir. Yeni bir asistan sürümü gerekmedi.
