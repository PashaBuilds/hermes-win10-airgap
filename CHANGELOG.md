# Değişiklik günlüğü

<!-- airgap-changelog:start -->
## Airgap paketleri

Bu bölüm `release-notes/` altındaki Türkçe sürüm notlarından üretilmektedir. En yeni sürüm üstte yer almaktadır. Başlıktaki tarih, bu repodaki airgap paketinin yayın tarihidir.

## Hermes v1.1.2 — 28 Aralık 2026

Hermes Agent 1.1.2 bir yama sürümüdür. Upstream'in kendi notuna göre v1.1.1'den bu yana birleşen 343 PR'ı toplamaktadır (2.583 dosyada birleştirme dışı 1.128 commit). Yama sürümü olsa da v1.1.1'den çok daha geniştir. Upstream ayrıntılı derlenmiş notların v1.2.0 ile geleceğini söylemektedir.

Bu not, v1.1.1'den sonra gelen ve intranet kurulumunu ilgilendiren değişiklikleri anlatmaktadır. İnternet isteyen yeniliklere (Hermes Cloud, Microsoft Store, Docker, Linux AppImage güncellemeleri, yeni katalog girişleri) burada yer verilmedi.

### Öne çıkanlar

- **Dosyaların sürüm geçmişi masaüstünde.** Dosya önizlemesinden bir dosyanın kayıtlı sürümleri açılabilmekte, diskteki dosyayla karşılaştırılabilmekte ve onayla geri yüklenebilmektedir. Bunun için kontrol noktalarının açılması gerekmektedir, varsayılan olarak kapalıdır.
- **Model sorunu anlatmakla kalmıyor, düzeltiyor.** "Bu neden bozuk?" diye sorulduğunda modelin nedeni bulup düzeltmesi, denemesi ve sonra anlatması istenmektedir. Yeni yönerge DeepSeek, Qwen, GLM, Kimi, Mistral, GPT ve Claude gibi modellerde varsayılan olarak açıktır.
- **Yazma onayında değişiklik görünüyor.** `AGENTS.md`, `SOUL.md`, SSH ayarı ve kabuk başlangıç dosyalarına yazma onayı istenirken yapılacak değişiklik artık kartın üzerinde gösterilmektedir.
- **Hafıza değişiklikleri izlenebiliyor.** Hafıza yazma onayı açıksa (`memory.write_approval`, varsayılan kapalı) bekleyen kayıtlar masaüstünde tek pencerede incelenebilmektedir. Hafıza başka bir sohbette değişirse açık sohbetler de bunu bir sonraki mesajda öğrenmektedir.
- **Masaüstü daha hızlı açılıyor.** Hermes arka planda başlarken uygulama açılmakta, son sohbet ve sohbet listesi hemen görünmektedir. Bir sohbette uzun süren komut, diğer sohbetlerde mesaj göndermeyi bekletmemektedir. Uzun sohbetlerin açılması da hızlandırıldı.
- **Dosya düzenleyici dosyayı bozmuyor.** Masaüstünde kaydedilen dosyalarda Windows satır sonları korunmaktadır. UTF-8 olmayan dosyalar (örneğin eski Windows kodlamaları) salt okunur açılmaktadır. Önceden kaydetmek, bu dosyalardaki ASCII dışı harfleri bozuyordu.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri ve Python bağımlılıkları v1.1.1 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 kullanılmaktadır, yeni bir asistan çıkmadı.

### Şirkette bilinmesi gerekenler

- **Yayındaki test uyarısı:** Upstream bu sürümü üç otomatik testi başarısızken yayımladı. İkisi Windows'ta upstream'in kendi betiğiyle kurulumu ve kendi güncelleyicisini denemektedir. Bu paket Kurulum Asistanı ile kurulmakta ve o yolu kullanmamaktadır. Üçüncüsü Linux masaüstü testidir. Yaygınlaştırmadan önce bir bilgisayarda denenmesi önerilir.
- **Düzeltme davranışını kapatma:** Modelin sorulmadan düzeltmeye girişmesi istenmiyorsa `hermes config set agent.tool_use_enforcement false` yazılabilir. İnceleme, görüş ya da rapor istendiğinde yönerge zaten hiçbir şeyi değiştirmemesini söylemektedir.
- **Kaldırılan ayar:** v1.1.1 ile gelen `delegation.max_tasks_per_call` kaldırıldı. Tek çağrıda en fazla `delegation.max_concurrent_children` kadar alt ajan istenebilmekte (varsayılan 10), daha uzun liste reddedilmektedir. `config.yaml` içinde kalan eski ayar etkisizdir.
- **Sıkıştırma ayarları:** `compression.micro_compact` ve `compression.in_place: false` artık yok sayılmaktadır. Eski ayar dosyaları çalışmaya devam etmekte, kayda yalnızca bir uyarı düşmektedir.
- **Kontrol noktaları:** Dosya geçmişi için masaüstündeki Settings › Safety bölümünden ya da `hermes config set checkpoints.enabled true` ile açılabilir.
- **Görev tekrarı önerisi:** Upstream'in denediği bu kart yalnızca kullanım ölçümlerini paylaşan yeni kurulumlarda çıkmaktadır. Paylaşım varsayılan olarak kapalıdır, bu yüzden intranette beklenmemektedir.
- **Bilinen sorun:** Tarayıcı sürümünde başka bir makinedeki sohbet kendi penceresinde açılırsa, pencere onu sunan Hermes'e de bağlanmaktadır. Sohbet çalışmaktadır, düzeltme bir sonraki sürüme bırakıldı.
- **Ayar şeması:** 61'de kaldı. Sohbet veritabanının şema sürümü de değişmedi.
- **Windows 11:** v1.0.7 paketi Windows 11'de denendi, sorun çıkmadı. v1.1.2 orada ayrıca denenmedi.

### Küçük düzeltmeler

- **Dosya önizlemesi:** Metin ve Markdown dosyalarında uzun satırlar alt satıra geçmektedir. Hermes'in gösterdiği dosyalar için "Show in Explorer" düğmesi eklendi.
- **Masaüstü ayarları:** Sayfadan hemen çıkıldığında son yapılan ayar değişikliği artık kaybolmamaktadır.
- **Talimatlar:** Agent talimatlarını kaydetmek, `SOUL.md` içindeki daha yeni metnin üzerine sessizce yazmamaktadır.
- **Resimler:** Sohbete BMP resim eklenebilmektedir. Hermes bunu PNG'ye çevirmektedir.
- **Bağlam ölçümü:** Önbellekteki token'ları `prompt_tokens` dışında bildiren model sunucularında bağlam kullanımı artık eksik görünmemekte, sıkıştırma da geç başlamamaktadır.
- **MCP araçları:** Yazma yapan bir çağrının yanıtı kaybolursa Hermes bunu "çalışmış olabilir" diye bildirmektedir. Böylece aynı işlemin iki kez yapılma olasılığı azalmaktadır.

## Hermes v1.1.1 — 25 Aralık 2026

Hermes Agent 1.1.1 bir yama sürümüdür. Upstream'in kendi notuna göre v1.1.0'dan bu yana birleşen 45 PR'ı toplamaktadır (604 dosyada birleştirme dışı 275 commit). Sürümün ana düzeltmesi, Hermes Mobile uygulamalarının v1.1.0 gateway'ine giriş yapamaması sorunudur. Upstream ayrıntılı derlenmiş notların v1.2.0 ile geleceğini söylemektedir.

Bu not, v1.1.0'dan sonra gelen ve intranet kurulumunu ilgilendiren değişiklikleri anlatmaktadır. İnternet isteyen yeniliklere (Hermes Cloud, Microsoft Store, Docker, Linux AppImage güncellemeleri) burada yer verilmedi.

### Öne çıkanlar

- **Mobil uygulamalarla giriş düzeltildi.** v1.1.0 gateway'i giriş yanıtına mobil uygulamaların okuyamadığı bir alan eklemişti. Bu yüzden Android uygulaması giriş yapamıyor, iOS uygulaması da ilk erişim anahtarının süresi dolunca takılıyordu. Bu bilgi artık bir yanıt başlığında gönderilmektedir. Gateway v1.1.1'e güncellenince kurulu mobil uygulamalar güncelleme gerektirmeden yeniden çalışmaktadır. Masaüstü v1.1.0 da beklediği alanı almaya devam ettiği için oturumu açık kalmaktadır.
- **Sohbet özetleri daha kısa ve hızlı.** Sohbet sıkıştırılırken yazılan özetin üst sınırı yaklaşık 10.000 token'dan 4.000 token'a indirildi. `config.yaml` içinde sıkıştırma için ayrı bir düşünme düzeyi tanımlanmadıysa özet düşük düzeyde istenmektedir. Bu, yerel model sunucularında sıkıştırmanın daha kısa sürmesini sağlamaktadır.
- **Alt ajanlar sırayla çalıştırılabiliyor.** Tek çağrıda istenen alt ajanlar aynı anda çalışabilecek sayıyı aşarsa kalanlar sıraya alınabilmektedir. `config.yaml` içindeki `delegation.max_tasks_per_call` bu sırayı açmaktadır. Varsayılan değer 0'dır ve eski sınır geçerlidir.
- **Video ve ses dosyaları sonraki mesajlarda da görünüyor.** Sohbete eklenen bir video ya da ses dosyası, sonraki mesajlarda modele yeniden gönderilmektedir. Önceden ikinci mesajdan itibaren modelin önüne yalnızca bir yer tutucu çıkıyordu.
- **Önbellek kaçırmalarının nedeni gösteriliyor.** Model sunucusunun istem önbelleğini kullanmadığı durumlarda Hermes bunun olası nedenini yerel olarak açıklamaktadır. Masaüstünde önbellek göstergesine tıklayınca ayrıntılar açılmaktadır. Bu bilgi istemin içeriği saklanmadan tutulmaktadır.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri ve Python bağımlılıkları v1.1.0 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 bu zip'i de açmaktadır, yeni bir asistan gerekmemektedir.

### Şirkette bilinmesi gerekenler

- **Mobil uygulama kullanılmıyorsa:** Ana düzeltme yalnızca Hermes Mobile uygulamalarını ilgilendirmektedir. Masaüstü ve komut satırı kullanıcıları için bu sürüm küçük düzeltmeler içermektedir.
- **Bilinen uç durum:** Upstream'e göre bu güncellemeden önce giriş yapmış ve isteklerin tarayıcı kimliğini değiştiren bir vekil sunucudan geçtiği gateway'ler arası bir bağlantı, ilk yenilemede kayıtlı giriş kimliğini kaybedebilmektedir. Erişim çalışmaya devam etmektedir. Masaüstü yeniden giriş isterse o bağlantıyla bir kez daha giriş yapmak yeterlidir.
- **Ayar şeması:** 61'de kaldı. Sohbet veritabanının şeması da değişmedi.
- **Windows 11:** v1.0.7 paketi Windows 11'de denendi, sorun çıkmadı. v1.1.1 orada ayrıca denenmedi.

### Küçük düzeltmeler

- **Dosya önizlemesi:** Masaüstündeki dosya önizlemesinde Ctrl+F dosyanın içinde arama yapmakta, Ctrl+A yalnızca dosya metnini seçmektedir. Ctrl+W önizleme sekmesini kapatmaktadır.
- **Masaüstü sekmeleri:** Ctrl+Tab görünen her bölmede çalışmaktadır. Ctrl+Shift+T kapatılan yan panelleri de yeniden açmaktadır.
- **Komut satırı:** Akan yanıt, tur biterken eksiksiz ekrana yazılmaktadır.
- **Alt ajanlar:** Sırada bekleyen alt ajanlar artık çalışıyormuş gibi gösterilmemektedir. Durdurulan bir alt ajan hemen bırakılmaktadır.
- **Kontrol noktaları:** Kontrol noktası alınırken gereksiz git çağrıları kaldırıldı.

## Hermes v1.1.0 (The Marquee Release) — 24 Aralık 2026

**Sürümün adı: The Marquee Release.** Hermes Agent 1.1.0, 1.0 serisinden sonraki ilk ara sürümdür. Zamanlanmış görev önerileri ve araç bazında izin kuralları bu sürümle eklendi. Sohbet sıkıştırması ve model yanıtlarının işlenmesi de daha sağlam hale getirildi.

**Tanıtım videosu:** `hermes-v1.1.0-tanitim.mp4` dosyası release'in ekinde bulunmaktadır (149 MB) ve internetsiz izlenebilir. Kaynağı [Nous Research'ün X paylaşımıdır](https://x.com/NousResearch/status/2135839714569867529).

Bu not, v1.0.8'den sonra gelen ve intranet kurulumunu ilgilendiren değişiklikleri anlatmaktadır (arada birleştirme dışı 2.092 commit var). İnternet isteyen yeniliklere (Hermes Cloud, bağlı uygulamalar, bulut video modelleri, Hermes Light, yeni katalog girişleri) burada yer verilmedi.

### Öne çıkanlar

- **Zamanlanmış görev önerileri (yeni, varsayılan olarak açık).** Hermes, konuşmada geçen zamana bağlı işler için görev önermektedir. Öneri bir onay kartında gösterilmekte, onaysız kaydedilmemektedir. Kapatmak için `hermes config set cron.proactive false` yazabilirsiniz.
- **Araç bazında izin kuralları.** `config.yaml` içindeki `approvals.tools` ile her araca `allow`, `ask` ya da `deny` verilebilmektedir. Birden çok kural eşleşirse en katısı uygulanmaktadır. Varsayılan olarak tanımlı kural yoktur.
- **Bozuk araç çağrıları turu kilitlemiyor.** Model art arda bozuk parametre gönderirse tur, sınırlı sayıda denemeden sonra açık bir hatayla sonlanmaktadır. Önceden aynı istek yüzlerce kez yinelenebiliyordu.
- **Kopan yanıtlar düzgün birleşiyor.** Bağlantı koptuğunda yanıtın birleşme yerinde kelimeler ve kod satırları artık bölünmemektedir.
- **Sıkıştırma mesaj kaybettirmiyor.** Hermes sohbeti sıkıştırırken kapansa bile az önce yazdığınız mesaj kayıtlı kalmaktadır.
- **Uzun içerik sessizce kesilmiyor.** `read_file`, Excel sayfalarının bütün satırlarını okumaktadır. Önceden 5.000 satırda ve 256 sütunda haber vermeden duruyordu.
- **Masaüstü daha derli toplu.** Her görevin durumu ayrı satırda görünmekte, araç adımları altında katlanmaktadır. Görünüm ayarları tek sayfada toplandı. Binlerce oturumu olan kurulumlarda açılıştan sonra yaşanan donma giderildi.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri v1.0.8 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 bu zip'i de açmaktadır, yeni bir asistan gerekmemektedir.

### Şirkette bilinmesi gerekenler

- **Görev önerilerini kapatma:** `cron.proactive` ayarındaki değişiklik bir sonraki oturumda geçerli olmaktadır.
- **Görev kaydı:** Açıkça istediğiniz ve yalnızca size mesaj yazan bir görev, onay modelinin kısa incelemesinden geçerse kartsız kaydedilmektedir. Bu inceleme model sunucusuna ek bir istek göndermektedir. Betik çalıştıran, dosya yazan ya da başka yere gönderen görevler için her seferinde kart çıkmaktadır.
- **İzin kuralları:** `ask` ve `deny`, onayların kapatıldığı oturumlarda da uygulanmaktadır. Kuralı araç adıyla, joker karakterle ya da tek bir parametreyle yazabilirsiniz. `hermes approvals test` komutu, bir çağrıyı çalıştırmadan hangi kuralın karar vereceğini göstermektedir.
- **Model sunucusunun yükü:** Sohbet modelin bağlamına sığıyorsa gateway, sıkıştırma sürerken yeni mesajı yanıtlayabilmektedir. O sırada sunucuya aynı anda iki istek gidebilir. `compression.hygiene_max_turn_hold_seconds` ayarına bir değer yazarsanız eski bekleme davranışı korunmaktadır.
- **Daha uzun istekler:** Bir görevin başka bir görevden aldığı çıktının sınırı 8.000 karakterden 100.000 karaktere çıkarıldı. API sunucusuna gönderilen mesajlar da artık 65.536 karakterde kesilmemektedir.
- **Sunucuya ulaşılamazsa:** Yeniden denemeler tükendiğinde tur bitmemekte, bağlantı dönene kadar en fazla 6 saat beklemektedir. Beklemeyi Esc ile durdurabilir, `agent.offline_wait_minutes: 0` ile tamamen kapatabilirsiniz. Bu davranış v1.0.8 ile gelmişti, o sürümün notunda yer almamıştı.
- **Pakette olmayanlar:** Yerel llama.cpp motorları ve masaüstü denetiminin (`computer_use`) istediği `cua-driver` sürücüsü, önceki paketlerde olduğu gibi pakette bulunmamaktadır.
- **Ayar şeması:** 60'tan 61'e çıktı. Geçiş yalnızca bulut sesli sohbet modelinin eski varsayılanını silmekte ve kurulum sırasında kendiliğinden yapılmaktadır. Sohbet veritabanının şeması değişmedi.
- **Windows 11:** v1.0.7 paketi Windows 11'de denendi, sorun çıkmadı. v1.1.0 orada ayrıca denenmedi.

### Küçük düzeltmeler

- **Model yanıtları:** Tamamlanmış bir yanıttaki bozuk araç çağrısı artık çıktı sınırına takılmış sayılmamaktadır. Akışın sonunda gelen boş `usage` alanının önceki token sayılarını silmesi de önlendi.
- **Sıkıştırma:** Başarısız olan ya da vazgeçilen bir sıkıştırma, sistem istemini ve araç listesini değiştirmemektedir.
- **Alt ajanlar:** Sonuçlara, çalıştırılan test ve derleme komutları çıkış kodlarıyla birlikte eklendi.
- **Komut satırı:** `hermes chat` açılırken yazdığınız tek satırlık mesaj kaybolmamaktadır. İstem de ekrana daha erken gelmektedir.
- **Masaüstü sekmeleri:** Yeniden açılan sekmenin sonsuz yüklemede kalması giderildi. Seçilen model, etkin profilin taslakları, sabitlenen sohbetler ve kuyruktaki mesajlar korunmaktadır.
- **Uygulama içi tarayıcı:** Her açık sohbet kendi sayfasını kullanmaktadır. Hermes birinde çalışırken başka bir sohbete geçebilirsiniz.
- **Masaüstü ayarları:** Sık kullanılan ayarlar Gelişmiş bölümünden çıkarıldı.
- **Dosya uyarısı:** "File-mutation verifier" uyarısı ve `display.file_mutation_verifier` ayarı kaldırıldı. Ajan hataları araç sonucunda görmeye devam etmektedir.
- **API sunucusu:** `POST /v1/runs` isteğine isteğe bağlı `if_busy` alanı eklendi. Oturum meşgulken kuyruğa girmek, çalışan tura katılmak ya da onu durdurmak bu alanla seçilmektedir. Kuyruktaki bir çalıştırma da iptal edilebilmektedir.
- **Beceriler:** Kötü amaçlı bulunan becerilerin listesi paketle birlikte gelmekte ve internetsiz de geçerli olmaktadır. Hermes bu becerileri kurmamakta ve yüklememektedir.
- **Python bağımlılıkları:** `web` ve `mcp` eklentileri yine pakette yer almaktadır, bunlara `quickjs-ng` eklendi.

## Hermes v1.0.8 — 20 Aralık 2026

**Kısaca:** Hermes Agent 1.0.8 bir yama sürümüdür. Upstream'in kendi notuna göre v1.0.7'den bu yana 2.159 dosyada birleştirme dışı 2.058 commit ve birleşmiş 416 PR içerir. Upstream notu yine kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Hermes Cloud, Microsoft Store, Docker ve eklenti kataloğuna eklenen yeni girişler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Dil sunucuları artık varsayılan olarak kapalı (ayar şeması 60).** Hermes'in kod düzenlerken arkada çalıştırdığı dil sunucuları (LSP) yeni kurulumlarda kapalı gelir. Güncelleme sırasında ayar şeması 59'dan 60'a geçer ve bu geçiş dil sunucularını daha önce açık olsalar da bir kez kapatır, otomatik indirmeyi de elle indirmeye çevirir. Kurulu sunucu dosyaları ve sunucu ayarları silinmez. Yeniden açmak için `hermes config set lsp.enabled true` yazılır ve Hermes yeniden başlatılır. Açıkken de Hermes ev klasörünü, Hermes'in kendi klasörünü, önbelleğini ve ortak geçici çalışma klasörünü dizinlemez.
- **Hedefler masaüstünde yerinde düzenlenir.** `/goal` ile verilen bir hedef masaüstünde yeni bir tur başlatmadan düzenlenebilir. Hedef düğmeleri hedef kartının üzerine taşındı ve hedef metni birden çok satırla yazılabilir. Masaüstünde Durdur, Esc ya da `/stop` çalışan hedefi duraklatır. Duraklatıp devam ettirince hedefin kullanılmamış turları korunur.
- **Eski bir mesaja alıntıyla yanıt.** Masaüstünde sohbetteki eski bir mesajın üzerine gelip ona yanıt verilebilir. Mesajdan seçilen bir parça alıntı olarak eklenir. Bekleyen yanıt yazma kutusunun üstünde görünür ve Esc ile vazgeçilir.
- **Sıkıştırma için isteğe bağlı kesin süre sınırı.** Yerel bir model sunucusu uzun bir sohbeti okurken ilerleme bildirdikçe sıkıştırmanın süresi uzayabiliyordu. `config.yaml` içinde `compression.context_hard_ceiling_seconds` ayarı sıkıştırmanın en fazla ne kadar süreceğini saniye olarak belirler. Varsayılan değer 0'dır, yani sınır kapalıdır.
- **Zamanlanmış görevler, webhook'lar ve kabuk kancaları.** Zamanlanmış bir göreve `hermes cron create` ya da `hermes cron edit` komutunda `--jitter-seconds N` verilirse her çalıştırma 0 ile N saniye arasında rastgele bir süre bekleyip başlar (en fazla 3600). Aynı anda başlayan görevler model sunucusuna aynı saniyede yüklenmez. Bir göreve bağlı webhook yolu isteğe bağlı olarak farklı olayları kuyruğa alıp tek çalıştırmada birlikte işleyebilir (`hermes webhook pending` ve `hermes webhook flush`). `async_rewake: true` ile tanımlanan bir kabuk kancası arkada çalışır ve 2 koduyla bittiğinde boşta bekleyen oturumu uyandırır. Bu ayarların hiçbiri varsayılan olarak açık değildir.
- **Paket içeriği.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.7 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Hız:** Komut satırında akan yanıt her parçada baştan kopyalanmaz. Oturum aramasında ve sıkıştırılmış sohbetleri devam ettirmede gereksiz okumalar kaldırıldı.
- **Bağlantı kopunca:** Masaüstünde bağlantı yeniden kurulurken ya da sohbet yüklenirken Enter'ın neden çalışmadığı yazma kutusunda gösterilir ve mesaj silinmez. Bağlantı geri gelirken gönderilen mesajlar ve yanıtlar sohbette kalır. Tarayıcı depolaması dolduğunda sohbet ve kuyruk güncellemeleri çalışmaya devam eder.
- **Görünüm:** Kurulumda ve Ayarlar'ın Görünüm bölümünde özel bir vurgu rengi önizlenip kaydedilebilir. Arka plan görseli ve küçük resimler seçilen vurgu rengiyle renklendirilir.
- **Ayar şeması değişti.** Ayar şeması 59'dan 60'a çıktı. Kurulum betiği `hermes config migrate` adımını eskisi gibi kendisi çalıştırır, elle bir şey yapılmaz.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.7 — 18 Aralık 2026

**Kısaca:** Hermes Agent 1.0.7 bir yama sürümüdür. Upstream'in kendi notuna göre v1.0.6'dan bu yana 925 dosyada birleştirme dışı 398 commit ve birleşmiş 148 PR içerir. Upstream notu yine kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Hermes Cloud, Portal ve bulut model sağlayıcılarına özel değişiklikler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Bir sonraki mesaj önerisi (yeni).** Masaüstü, TUI ve komut satırı oturumlarında Hermes her yanıttan sonra kullanıcının yazacağı bir sonraki mesajı tahmin eder ve boş giriş kutusunda soluk metin olarak gösterir. Tab ya da Sağ ok öneriyi düzenlenebilir bir taslak olarak doldurur, Esc bir sonraki yanıta kadar kapatır. Kullanıcı adına hiçbir şey gönderilmez. Tahmin, oturumun kendi modeline giden ek bir istektir. Upstream'e göre model sunucusu son yanıtta önbellek okuması ya da yazması bildirmediyse bu istek yapılmaz. Şirket model sunucularının bunu bildirip bildirmediği bu pakette denenmedi. Ek isteği tamamen kapatmak için `config.yaml` içinde `display.prompt_suggestions: false` yazılır. Masaüstünde Ayarlar'ın Görünüm bölümünde soluk metni gizleyen ayrı bir anahtar da vardır.
- **Windows'ta bağlantı dosyaları yalnızca sahibine açık.** Masaüstünün gateway bağlantılarını ve bağlantı belirteçlerini sakladığı dosyalar Windows'ta yalnızca o kullanıcının erişebileceği dosya izinleriyle (DACL) yazılır. Daha önce Windows'ta bu dosyalar bulundukları klasörün izinlerini devralıyordu.
- **413 hatasından sonra oturum korunur.** v1.0.6'daki düzeltmenin devamıdır. Model sunucusu isteği boyut sınırı yüzünden (HTTP 413) reddettiğinde sohbeti sıkıştırma adımı yarıda kalsa ya da zaman aşımına uğrasa da Hermes artık yeni bir oturum açmaz. Durdur düğmesi görsel küçültme denemelerini de bitirir, arkadan bir istek daha gitmez.
- **Yanıt sürerken sohbetten dal açılabilir.** Bir yanıt devam ederken sohbeti dallandırmak artık reddedilmez. Yeni dal, son tamamlanmış yanıta kadar olan geçmişi alır.
- **Masaüstü daha akıcı.** Pencere açılırken artık bir an beyaz ekran görünmez. Sohbet açarken ve oturumlar arasında geçerken arayüzün gereksiz yere yeniden yerleşim hesaplaması kaldırıldı.
- **Paket içeriği.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki Node.js 26.12.1'den 26.15.1'e yükseldi. Upstream bu yükseltmeyi Node.js'nin `JSON.parse` bellek bozulması güvenlik düzeltmesi için yaptı. Diğer araçların sürümleri v1.0.6 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Yapıştırılan dosyalar:** Masaüstünde yapıştırılan dosyalar hazırlanması bitene kadar taslakla birlikte kalır. Yapıştırılan video dosyaları artık kaybolmaz ve açık olan sohbete eklenir.
- **Arayüz:** Sohbetin sonunda "en alta in" düğmesinin dokunmatik yüzeyde bir an görünüp kaybolması giderildi. Başka sekmeye geçildiğinde açık kalan model seçici menüsü artık ekranın sol üstüne kaymaz. Kenar çubuğundaki sohbet sayıları gizli oturumları saymaz.
- **Ayar şeması değişmedi.** Ayar şeması 59'da kaldı. Kurulum betiği `hermes config migrate` adımını eskisi gibi çalıştırır.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.6 — 17 Aralık 2026

**Kısaca:** Hermes Agent 1.0.6 bir yama sürümüdür. Upstream'in kendi notuna göre v1.0.5'ten bu yana 511 dosyada birleştirme dışı 246 commit içerir. Upstream notu yine kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Upstream notunun ana maddesi olan Hermes Cloud mobil bildirim düzeltmesi ile bulut model sağlayıcılarına özel değişiklikler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Dosya düzenlemeleri satır sonlarını korur.** Ajanın yama ile yaptığı bir düzenleme, dokunmadığı satırların satır sonlarını da değiştirebiliyordu. Örneğin ilk 4 KB'ında tek bir CRLF bulunan LF dosyası baştan sona CRLF oluyordu. Artık dokunulmayan satırlar kendi satır sonunu korur, değişen satır yerine geçtiği satırın satır sonunu alır. `write_file` ile dosyanın tamamını yeniden yazma eskisi gibidir.
- **Büyük görselli istek sohbeti sıfırlamaz.** Model sunucusu isteği boyut sınırı yüzünden (HTTP 413) reddettiğinde Hermes görselleri küçültmeden sohbeti sıkıştırmayı deniyor, sonunda sağlam bir sohbeti boş bir oturuma sıfırlayabiliyordu. Artık önce satır içi görselleri küçültür ve oturumu sıfırlamaya karşı korur.
- **Çökmeden sonra bir kez uyarı.** Masaüstü penceresi çöktüğünde ya da önceki çalışma normal kapanmadan bittiğinde masaüstü bunu bir sonraki açılışta bir kez bildirir. Uyarı ne olduğunu söyler, kesin bilmediği bir nedeni yazmaz ve kayıtları açma seçeneği sunar. Hiçbir şey kendiliğinden bir yere gönderilmez.
- **Gateway yanıt vermediğinde düz bir cümle.** Masaüstü, TUI, web yan paneli ve `hermes` komut satırı önceden `request timed out after 30s: session.resume` gibi teknik metinler gösteriyordu. Artık ne olduğunu tek bir düz cümleyle söyler. Teknik metin bildirimin ayrıntısında ve kayıtlarda kalır.
- **Disk dolduğunda masaüstü yanıt vermeye devam eder.** Disk dolunca masaüstü istekleri sonsuza dek beklemez, başarısız istekleri durmadan yeniden denemez. Aynı disk için birden çok sohbet hata verse de tek bir uyarı görünür. Ajan tarafı dosya kaydını duraklatır ve yeniden denemeleri seyreltir.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.5 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Arşivlenen sohbeti geri alma:** Masaüstünde bir sohbet arşivlenince çıkan bildirimde birkaç saniye Undo düğmesi durur. Ctrl+Z de son arşivlemeyi geri alır, ancak bir yazı alanındayken çalışmaz.
- **Python oturumu:** `execute_code` ile açılan Python oturumu, terminalde başka bir klasöre geçildiğinde değişkenlerini ve durumunu korur.
- **Kilitli ayarlar:** Yönetilen bir kurulumda ya da yöneticinin sabitlediği bir ortam değişkeninde panelden yapılan kaydetme önceden başarılı görünüp yazılmıyordu. Artık açıkça reddedilir.
- **Ayar şeması değişmedi.** Ayar şeması 59'da kaldı. Kurulum betiği `hermes config migrate` adımını eskisi gibi çalıştırır.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.5 — 16 Aralık 2026

**Kısaca:** Hermes Agent 1.0.5 bir yama sürümüdür. Upstream'in kendi notuna göre v1.0.4'ten bu yana birleşen 358 PR'ı (birleştirme dışı 1.413 commit) bu kararlı sürümde topladı. Upstream notu yine kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Hermes Cloud, bulut video ve görsel üretimi, sesli sohbet, abonelik kotaları ve eklenti kataloğuna eklenen yeni girişler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Uzun sohbet en yeni yanıtı ekranda tutar.** Önceden uzun bir sohbette bir tur bitince görünüm yukarıda kalabiliyor, en yeni yanıt ekranın yüzlerce piksel altına kayıyordu. Artık sohbet en alttaki yanıtı izlemeye devam eder. Yukarı kaydırarak eski bir yeri okumak yine mümkündür, görünüm o zaman yerinde kalır.
- **Yeni bir rutin duraklatılmış olarak kaydedilebilir.** Masaüstündeki rutin penceresinde rutini duraklatılmış kaydetme seçeneği var. Rutin sayfası açılır, rutin ancak Resume ile çalışmaya başlar. Böylece zamanı yakın bir rutin, siz bakmadan çalışmaz.
- **Markdown önizlemesinde Export menüsü.** Masaüstünde açılan bir `.md` önizlemesi Markdown, Word ve PDF olarak dışa aktarılabilir. Menü önce Hermes'in çalıştığı bilgisayarın hangi biçimleri yazabildiğini sorar. Yazamadığı biçim, nedeniyle birlikte gri görünür (ör. LibreOffice yoksa). Paket LibreOffice içermez.
- **Uzak makinede kapatma ve yeniden başlatma onay ister.** `ssh` ile uzak bir makineye gönderilen kapatma ya da yeniden başlatma komutu (ör. `ssh pc 'sudo systemctl poweroff'`) önceden onay sorulmadan çalışıyordu. Artık yerel kapatma kurallarıyla aynı şekilde onay ister.
- **Kayıtlı SSH makineleri.** Yeni `hermes machines` komutu SSH makinelerini ekler, listeler ve dener. Masaüstünde Settings → Machines altında da görünürler. Ajana erişim izni verilen makinede ajan araç çalıştırabilir.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.4 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Kenar menüsü ayarı:** Settings → Appearance altına yeni bir anahtar geldi. Kapatılınca imleç pencere kenarında durduğunda gizli yan panel kendiliğinden açılmaz. Varsayılanı açıktır. Kısayollar ve başlık çubuğu düğmeleri eskisi gibi çalışır.
- **Tamamlanma sesi:** Bir tur bitince çalan sesin düzeyi artık ayarlanabilir ve kaydedilir. Varsayılan düzey eskisiyle aynıdır.
- **Sağ tık menüsü:** Masaüstündeki sağ tık menülerinde güncelleme olsun olmasın her zaman duran "Update Hermes" satırı kaldırıldı. Bu paket zip ve kurulum betiğiyle güncellendiği için bu satırın burada bir işlevi yoktu.
- **Eklentiler ve otomatik incelemeler:** Python eklentileri yeni bir kancayla otomatik arka plan incelemesinde beceri düzenlemelerini atlatabilir. Bu kanca kullanan bir eklenti kurulmadıkça davranış değişmez.
- **Ayar şeması değişmedi.** Ayar şeması 59'da kaldı. Kurulum betiği `hermes config migrate` adımını eskisi gibi çalıştırır.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.4 — 15 Aralık 2026

**Kısaca:** Hermes Agent 1.0.4 bir yama sürümüdür. Upstream, v1.0.3'ten bu yana birleşen yaklaşık 146 PR'ı (480 commit) bu kararlı sürümde topladı. Upstream'in kendi sürüm notu kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Sesli sohbet, dikte, bulut sağlayıcılarına giriş ve bulut hizmetleriyle ilgili değişiklikler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Model listeleri artık arka planda zamanlayıcıyla indirilmez.** Önceden çalışan her gateway, model kataloğunu ve OpenRouter model listesini 20 dakikada bir yeniden indirmeye çalışıyordu. Bu zamanlayıcı kaldırıldı. Liste artık model seçici açıldığında, eskimişse yenilenir. Yenileme başarısız olursa 300 saniye beklenir, her açılışta yeniden denenmez. İnternetsiz makinede boşa giden arka plan istekleri bu yüzden azalır.
- **`/goal` hedefleri daha uzun sürer.** Bir hedefin varsayılan tur bütçesi 20'den 250'ye çıktı. `config.yaml` içinde açıkça yazılmış `goals.max_turns` değeri yine geçerlidir, başlamış hedefler kendi bütçeleriyle devam eder. Bütçesi biten bir hedef `/goal continue [N]` ile N tur daha sürer. Masaüstündeki hedef kartında bunun için bir düğme vardır. Uzun hedefler şirket model sunucusuna daha çok istek gönderir.
- **Takılı kalmış hedefler tek tıkla kapatılır.** Bitmiş ya da oturum boştayken 6 saattir tur almamış bir hedefin kartında "Dismiss goal" düğmesi çıkar.
- **Yazma alanı eski istemleri tamamlar.** Masaüstünde daha önce gönderilmiş bir istemin başı yazılınca devamı soluk metin olarak görünür. Sağ ok ya da End tuşu onu alır. Öneriler bu sohbetten ve profilin komut satırıyla ortak istem geçmişinden (`.hermes_history`) gelir.
- **Eklenti otomatik güncellemesi varsayılan olarak açık.** Gateway'in günlük eklenti kontrolü artık bulduğu güncellemeleri kendisi uygular. Bu kontrol internete çıkar. İnternetsiz makinede kontrol başarısız olur, kayda bir uyarı düşer ve hiçbir şey uygulanmaz. Kapatmak isteyen `hermes plugins auto-update off` komutunu ya da `plugins.auto_apply: false` ayarını kullanır. `plugins.auto_update_check_hours: 0` kontrolü tamamen kapatır.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.3 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Ayar yazımı:** `config.yaml` yazımı artık süreçler arası bir kilitle ve sürüm karşılaştırmasıyla yapılır. Masaüstü, komut satırı ve terminal arayüzü aynı anda ayar yazınca biri ötekinin değişikliğini sessizce ezmez.
- **Ayar geçişi:** Ayar şeması 58'den 59'a çıktı. Bu adım yalnız internet isteyen bir sesli sohbet modelinin adını günceller. Kurulum betiği `hermes config migrate` adımını eskisi gibi çalıştırır.
- **Bu bilgisayarda uzaktan çalıştırma:** Uzak bir ajanın bu bilgisayarda komut çalıştırması artık ajan başına tek bir Açık/Kapalı anahtarıdır ve varsayılanı Açık'tır. Her işlem için ayrı onay kartı kalktı, ajanın normal komut onayları geçerlidir. Anahtar ajanın Özet sayfasında "This computer" satırındadır.
- **İndirme güvenliği:** Yeni `security.require_https_downloads: true` ayarı, paket yöneticisinin düz http ile çalışan yerel bir npm aynasını kullanmasını engeller. Varsayılanı kapalıdır.
- **Windows güncelleme uyarısı:** Upstream notundaki "v1.0.3'ten güncelledikten sonra Hermes'i Başlat menüsünden yeniden açın" uyarısı uygulama içi güncelleyici içindir. Bu paket zip ve kurulum betiğiyle kurulduğu için bu uyarı burada geçerli değildir.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.3 — 13 Aralık 2026

**Kısaca:** Hermes Agent 1.0.3 bir yama sürümüdür. Upstream, v1.0.2'den bu yana birleşen yaklaşık 372 PR'ı bu kararlı sürümde topladı. Upstream'in kendi sürüm notu kısadır ve ayrıntılı derlenmiş notların v1.1.0 ile geleceğini söyler. Bu yüzden aşağıdaki özet, upstream notunda ve commit kayıtlarında geçen ve intranet kurulumunu ilgilendiren maddelerden yazıldı. Sesli sohbet motorları, bulut sağlayıcıları ve bulut hizmetleriyle ilgili değişiklikler internet istediği için bu notta yer almaz.

### Öne çıkanlar

- **Masaüstü uygulaması daha akıcı çalışır.** Kenar çubuğundaki bir tıklama artık yalnız yeri değişen satırları yeniden çizer. Değişmeyen bir kenar çubuğu yenilemesi kayıtlı sohbet listesini baştan yazmaz. Bir sohbet akarken öğe dizini bütün kaydını sürekli yeniden yazmaz. Yazma alanında her tuş vuruşu daha az iş yapar.
- **Kod blokları daha hızlı renklendirilir.** Masaüstü, kod renklendirmesi için Shiki yerine küçük bir WebAssembly lexer kullanır.
- **Sohbet sıkıştırma özeti önceden hazırlanır.** Hermes bir sonraki sıkıştırma (compaction) özetini artık varsayılan olarak önceden hazırlar. Elle verilen `/compress` komutu CLI, TUI ve masaüstünde bu hazır özeti kullanır. Hazır özet sohbet kapansa da korunur, `/new` ve `/reset` onu siler. Özet konuşma kaydını büyütecekse kullanılmaz.
- **Bekleyen hedefler kendiliğinden devam eder.** `/goal` ile verilen bir hedef kullanıcıdan yanıt beklerken engelini kendisi yeniden kontrol eder. Engel kalktıysa hedef kendiliğinden devam eder. Duraklatılan bir hedefin bildirimi, devam ettirmek için `/goal resume` komutunu gösterir.
- **Güncellenen eklentiler çalışırken yeniden yüklenir.** Bir eklenti güncellenince platform adaptörü ve dashboard API'si Hermes çalışırken yeniden yüklenir (hot-reload).
- **Model seçim ekranında arama kutusu var.** Masaüstündeki model seçim ekranına bir arama kutusu eklendi. Listede olmayan bir metin özel model adı olarak okunur, model adı olamayacak metinler atlanır.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Komut satırı:** Tek seferlik `hermes` çalıştırmaları yalnız oturumlar için hafif bir gateway başlatır ve sürüm bilgisini açılış yolunun dışında çözer, böylece daha hızlı başlar.
- **`/compress` sonrası görünüm:** Masaüstü, sıkıştırmadan sonra canlı gelen yanıtı kayıtlı kopyasıyla doğru eşleştirir. Önceki yanıt kendi isteğinin altında kalır ve tekrarlanan istekler birbirine karışmaz.
- **Hedef kontrolleri:** Engel kontrolleri belirlenen bütçe içinde kalır ve daha yeni bir hedefi hiçbir zaman geri almaz.
- **Windows mağaza uygulaması uyarısı:** Upstream notundaki mağaza uygulaması güncelleme uyarısı bu paketi ilgilendirmez, çünkü airgap paketi zip ve kurulum betiğiyle kurulur.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.2 — 11 Aralık 2026

**Kısaca:** Hermes Agent 1.0.2 bir yama sürümüdür. v1.0.1'den bu yana yaklaşık 57 commit vardır. Değişikliklerin çoğu masaüstünde sohbetler arası geçişte, komut satırındaki yanıt kaydırmada ve `hermes import` ile yedekten geri yüklemede toplanır. Paketin dayandığı upstream derleme dosyaları değişmedi, bu yüzden paket içeriği v1.0.1 ile aynı kurala göre hazırlandı. Aşağıdaki özet, upstream commit kayıtlarında intranet kurulumunu ilgilendiren maddelerden yazıldı.

### Öne çıkanlar

- **Masaüstünde sohbetler arası geçiş temizlendi.** Başka bir sohbete geçince ekran titremez, yazma alanı kapanıp yeniden açılmaz ve kaydırma yeri zıplamaz. Açık kalan öneri pencereleri geçişte kapanır. Yeni sohbet yüklenirken taslak düzenlenebilir kalır, gönderme ve model düğmeleri yükleme bitince açılır.
- **Komut satırı yanıtları kelimelerin arasından kaydırılır.** Klasik ve modern görünümde uzun yanıt satırları pencere genişliğinde kelime sınırından bölünür. Önceden terminal satırı son sütunda keserdi ve kelime ikiye bölünürdü. Kod blokları, girintili kod, tablolar ve bağlantılar bütün yazılır. Liste adımındaki kod bloğu da bölünmez, böylece kopyalanan komut bozulmaz. Eski davranışı isteyen `display.answer_wrap: terminal` ayarını kullanır.
- **`hermes import` geri yüklemesi daha sıkı denetlenir.** Yedekteki bellek sağlayıcısı dosyaları yalnız bu makinede kurulu sağlayıcıların bildirdiği yollara yazılır. Bu yolların dışındaki dosya yazılmaz, içe aktarmanın uyarılarında listelenir. `--keep-host` geri alma noktası, içe aktarmanın değiştirdiği her dosyanın aslını tutar. Geri alma o dosyaları eski hâline döndürür.
- **Yeni makinede iki aşamalı içe aktarma netleşti.** İlk içe aktarma yedekteki bellek sağlayıcısı eklentilerini kurar. Bu eklentilerin Hermes klasörü dışındaki dosyaları ikinci çalıştırmada gelir. İçe aktarma artık hangi sağlayıcı yüzünden tekrar çalışması gerektiğini ve işi bitiren komutu yazar. Bu durumda gateway servisini başlatmaz, böylece ikinci çalıştırma engellenmez.
- **Paket içeriği değişmedi.** Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

### Küçük düzeltmeler ve iyileştirmeler

- **Düşünce satırı:** Bazı sağlayıcılarda "Thought" satırı açılınca boş görünüyordu. Masaüstü artık düşünce metnini gösterir ve içi boş bir satır çizmez. Bir yanıtta birden fazla düşünce bloğu varsa hepsi görünür.
- **Kenar çubuğu:** Yeni görünümde bölge menüsündeki Küçült komutu sohbet kenar çubuğunu, ayırıcıyı sürüklemiş gibi tamamen gizler. Kenar çubuğu Sohbetler düğmesiyle veya Ctrl+B ile geri gelir.
- **Ayarlar:** Yedekleme ve Aktarma ile Eklenti Ayarları ekranları diğer ayar kartlarıyla aynı düzende görünür. Ayarlar ana sayfası Yedekleme ve Aktarma ekranını listeler.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.1 — 11 Aralık 2026

**Kısaca:** Hermes Agent 1.0.1 bir yama sürümüdür. Upstream bu pencereyi 11 Aralık 2026 tarihinde yayımlanan notta ölçer. v1.0.0'dan bu yana yaklaşık 1.481 commit, 3.044 değişen dosya, 311 birleşmiş değişiklik ve 179 kapanan konu vardır. Ayrıntılı derlenmiş notların tamamı v1.1.0 ile gelecek. Aşağıdaki özet, resmî notta intranet kurulumunu ilgilendiren maddelerden ve paketleme kararının kaynak kaydından yazıldı.

### Öne çıkanlar

- **Bu pakette Chromium hazır gelir.** Tarayıcı aracı ilk işte indirme yapmaz. `browser_exec` paketteki Chromium'u kullanır. Windows resmî paketinde Chromium imzalı kopya olarak da durur. Bu airgap paketi onu payload içinde tutar. `chrome.exe` yoksa derleme durur.
- **Yerel llama.cpp motorları bu pakette yer almaz.** Upstream, motorları masaüstü paketinin dışına aldı. İndirme, birisi yerel motor kurulumunu başlattığında olur. Sohbet, masaüstü açılışı ve şirket model sunucusuna giden istekler motor indirmez. Motor kurulumu model dosyasını da ayrıca ister. v1.0.0 paketinde de bu motorlar yoktu. Şirket içi model yolu aynı kaldı.
- **MCP kurulumu tek durum ekranında toplanır.** Masaüstü, terminal arayüzü ve klasik komut satırı bir MCP kurulumunun durumunu aynı yerde gösterir. Kurulum kapatılabilir veya kaldırılabilir.
- **Modeller sayfası ve kenar çubuğu sadeleşti.** Ayarlar altındaki Modeller sayfası tek yerde toplanır. Sayfada bir ajan seçici vardır. Sohbet kenar çubuğunda ince görünüm ve satır görünümü vardır. İkisi de Görünüm ayarından seçilir.
- **Sohbet bekleme durumu o anki işi yazar.** Masaüstü sohbetindeki bekleme göstergesi, eski kare nabız yerine o anki durumu yazar.
- **Gateway dinleyici portu sabitlenebilir.** `gateway.api_port` yerel dinleyicinin portunu sabitler. Değer 0 ise port her açılışta seçilir.
- **Oturum listesi ve kaldığı yerden okuma hızlandı.** Terminal gateway'de oturum listesi ve devam okuması hızlandı.
- **Python bağımlılıkları paketin içinde kalır.** Masaüstü venv'i yine `web` ve `mcp` eklentileriyle kurulur. Kilit kapsamındaki tekerlek önbelleği payload'a girer. Bu kapsamdaki yeniden kurulum ağ istemez.

### Küçük düzeltmeler ve iyileştirmeler

- **Yerel HTML önizlemesi kendi klasöründe kalır.** Masaüstü, yerel bir HTML önizlemesinin dosya yüklemesini o klasörle sınırlar. Başka bir sekmenin açmadığı yüklemeyi reddeder.
- **Gönderilmemiş taslak satırı silinebilir.** Kenar çubuğundaki gönderilmemiş adsız sohbet satırı silinebilir.
- **Kurulum Asistanı aynı kaldı.** Paket şeması, kurulum sözleşmesi ve `Hermes Agent.exe` adı değişmedi. Mevcut Hermes Kurulum Asistanı v1.0.4 bu zip'i açar. Yeni bir asistan sürümü gerekmedi.

## Hermes v1.0.0 — 8 Aralık 2026

**Kısaca:** Hermes Agent 1.0.0 ilk kararlı sürümdür. Ürün resmî olarak beta döneminden çıktı. v1.0.0 büyük bir sürümdür. Upstream bu sürüme Olympus adını verdi. v0.23.0'dan bu yana yaklaşık 22.110 commit ve 5.345 birleşmiş değişiklik toplandı. Dosya değişimi yaklaşık 18.380 dosyadır. Upstream, v0.23.1 ile v0.23.6 arasındaki yama sürümlerini bu notlarda tek tek belgeler. Bu depodaki yama paketlerinin kendi Türkçe notları, sürüm açıklamasının önceki sürümler bölümünde durur. Aşağıdaki özet resmî sürüm notlarından ve Chromium kararının commit kaydından yazıldı.

### Öne çıkanlar

- **Masaüstü ve web uygulamasının düzeni yenilendi.** Sol tarafta tek bir gezinme şeridi var. Sohbetler, ajanlar, bağlantılar, yetenekler, kitaplık, rutinler ve ayarlar buradadır. Kenar çubuğu makineye, ajana ve projeye göre gruplanır. Her ajanın bir özet sayfası vardır. Sayfalar bölünmüş görünümde açılır. Bu düzen varsayılandır. Eski düzen Ayarlar altındaki Görünüm bölümünden açılır. Sohbetler ve ayarlar iki düzende de durur.
- **Bu pakette Chromium hazır gelir.** Upstream, Chromium'u mühürlü masaüstü paketinden çıkardı. İlk tarayıcı işi yaklaşık 200 MB indirir. İndirme, tarayıcı aracı Chromium'u çalıştırmadan önce olur. İnterneti olmayan makine bu indirmeyi yapamaz. Bu airgap paketi aynı sabitlenmiş Chromium derlemesini payload içine geri koyar. `browser_exec` onu diskte bulur ve indirmez. Tarayıcı aracı hâlâ yerel Chromium kullanır. Ayrı bir agent-browser paketi v0.22.6'da kalkmıştı.
- **Hermes açık kalacak şekilde davranır.** Upstream'in kendi kurulumları yeni kurulumda oturum açılışında arka plan servisini açar. Kanal eklemek için gateway'in tamamını yeniden başlatmak gerekmez. Güncelleme, süren iş bitene kadar bekler. Bu airgap paketinin kurulum betiği açılış görevini ayrıca kurmaz. Başlat menüsü ve masaüstü kısayolu eskisi gibi yazılır.
- **Önbellek kendi süresini yönetir.** Sohbetin önbelleği, yeniden göndermekten ucuz olduğu sürece sıcak tutulur. Boşta kalan sohbet, önbellek dolmadan sıkıştırılır. Durum çubuğu ve `/usage` kalan süreyi gösterir. Varsayılan ayar `prompt_caching.cache_ttl: auto` değeridir. Upstream, istem önbelleği iyileştirmeleriyle API harcamasının yaklaşık yüzde 15 azaldığını bildiriyor. Şirket içindeki tasarruf, iç model sunucusunun istem önbelleğini destekleyip desteklemediğine bağlıdır.
- **Alt ajanlar çökmeden sonra sürdürülebilir.** Yeniden başlatma, çökme veya kullanım limiti kesilen yardımcı ajan kendi sohbetinde ve klasöründe devam eder. `delegation.auto_resume` bunu kendiliğinden yapar. Alt ajanlarda sabit adım tavanı kalktı. Tavanı geri getirmek için `delegation.max_iterations` yazılır.
- **MCP tek ekrandan yönetilir.** `/mcp` komutu veya `hermes mcp` her sunucuyu, araç anahtarını, yeniden bağlamayı ve oturum açmayı gösterir. Kopan sunucu kendiliğinden yeniden bağlanır. Hiç başlamayan sunucu giderek daha seyrek dener.
- **Grup sohbetleri ve gelen kutusu genişledi.** Grup sohbeti gateway üzerinde yürür. Masaüstü kapalıyken de sürer. Başka makinelerdeki botlar aynı odaya oturabilir. Çalışan sohbete bot eklenir veya çıkarılır. Geçmiş silinmez. Masaüstünden kurulan zamanlanmış işlerin sonucu yeni gelen kutusuna düşer. Bitmiş bir sonuca cevap yazmak onu normal sohbete çevirir.
- **Kurulum tek soru sorar.** `hermes setup` beş ekran yerine modelin nasıl çalışacağını sorar. İstenmeyen bir arka plan servisi kurulmaz.
- **Kimsenin izlemediği tur kod gönderemez.** Rutin, uyanma veya arka plan işi olarak başlayan tur birleştirme, sürüm yayınlama ve `main` dalına itmeyi reddeder. `/yolo` yalnızca yönetici tarafından ve yalnızca özel sohbette açılır. Bu davranış varsayılan olarak açıktır.

### Küçük düzeltmeler ve iyileştirmeler

- **Komut adları sadeleşti.** `/reload-mcp` ve `/reload-skills` artık `/reload mcp` ve `/reload skills` olarak yazılır. Ayrıntı komutu `/verbose` olarak kaldı. Eski sohbete dönüş `/resume` ile yapılır. `/loop`, `/heartbeat` komutunun yerini aldı. Eski adlar yeni yazımı söyler.
- **Dosya araçları genişledi.** `read_file` günlüğün sonunu okur ve klasörü listeler. `search_files` aramanın eksiksiz olduğunu söyler. Python düzenlemeleri ty ile, TypeScript düzenlemeleri tsrs ile yaklaşık 20 milisaniyede denetlenir.
- **Esc Esc sohbeti yerinde tarar.** İkinci Esc son istemi gösterir. Ok tuşları eski istemler arasında gezer. Enter, seçilen istemi kutuya geri koyar. Gönderene kadar silinmez. Bu davranış komut satırında ve terminal arayüzünde vardır.
- **Webhook imzası değişti.** Yalnızca gövdeyi imzalayan eski `X-Webhook-Signature` başlığı artık 401 döner. Yeni gönderenler `X-Webhook-Signature-V2` ve `X-Webhook-Timestamp` kullanmalıdır.
- **Panel sohbetleri gateway'e geçti.** `dashboard.sessions` boşsa panel ve `hermes serve` sohbetleri profilin gateway'inde çalışır. Eski davranış için `dashboard.sessions: legacy` yazılır. İki komut da bunu kullanım dışı diye bildirir.
- **Güncelleme yarım kalmaz.** Başarısız bir `hermes update` ya tamamen uygulanır ya da tamamen geri alınır. Okunabilir `state.db` dosyasının üzerine yazılmaz.
- **Resmî masaüstü indirmesi küçüldü.** Upstream paketleri Chromium'u taşımadığı için yaklaşık 200 MB hafifledi. Bu airgap zip'i o indirmeyi intranet tarafına bırakmamak için Chromium'u içinde tutar. Paket boyutu bu yüzden v0.23.6 ile aynı mertebede kalır.

## Hermes v0.23.6 — 2 Aralık 2026

**Kısaca:** v0.23.6 bir yama sürümüdür. Zamanlanmış işlerin sonucu gelen kutusuna düşer. `/mute` tek bir sohbeti sessize alır. Durum çubuğu önbelleğin sıcak mı soğuk mu olduğunu gösterir.

### Öne çıkanlar

- **Zamanlanmış işler için cron Inbox geldi.** Masaüstü ve web uygulamasında zamanlanmış iş sonuçları için bir gelen kutusu vardır. Bu sonuçlara yerinde devam edilir.
- **`/loop` komutu `--forever` ve `--later` seçeneklerini kazandı.** Döngü bu iki seçenekle uzatılır veya ertelenir.
- **Sohbet bazlı `/mute` geldi.** `/mute` artık tek bir sohbeti sessize alır.
- **`/usage` ve durum çubukları önbellek durumunu gösteriyor.** Bu yüzeyler, istem önbelleğinin canlı mı yoksa soğuk mu olduğunu ve kalan süreyi gösterir.

### Küçük düzeltmeler ve iyileştirmeler

- **Slash komutları sadeleşti.** Ayrıntı komutu olarak `/verbose` kaldı. Birkaç komut da üst komutlarının altına alındı.
- **llm-wiki:** llm-wiki becerisi için isteğe bağlı yazımlı-graf kipi eklendi.
- **Hız:** Eklenti ve paket yöneticisi geçişleri hızlandı.

## Hermes v0.23.5 — 28 Kasım 2026

**Kısaca:** v0.23.5 bir yama sürümüdür. Değişiklikler gateway, eklentiler ve dosya araçları üzerinde yoğunlaşır.

### Öne çıkanlar

- **Boşta kalan sohbetler arka planda sıkıştırılıyor.** Gateway, bir süredir kullanılmayan sohbetleri her kanalda ve her bağlantı yolunda arka planda sıkıştırır. Boşta geçen süre sohbet geçmişine bakılarak ölçülür. Uzun sohbetlerin bağlamı kendiliğinden toparlanır.
- **`read_file` daha becerikli hâle geldi.** Araç, negatif bir offset verildiğinde dosyanın sonunu okur. Bir klasör verildiğinde içindekileri boyutlarıyla listeler. `execute_code` hücrelerine ayrıştırılabilir sonuçlar verir. Bir log dosyasının son satırlarına bakmak tek adımda yapılır.
- **`search_files` aramanın eksiksiz olup olmadığını söylüyor.** Bir içerik araması bütün sonucu verdiğinde araç bunu açıkça belirtir. Hangi aramanın yapıldığını da anlatır. Model aynı aramayı gereksiz yere tekrarlamaz.
- **Varsayılan eklentiler için süresi sınırlı bir ön kontrol geldi.** Masaüstü ve komut satırı, yerel gateway başlamadan önce varsayılan eklentiler için süresi sınırlı bir ön kontrol çalıştırır. Masaüstünde bu süre 120 saniyedir. Ağ yokken ve önbellek eskiyken açılış engellenmez. Başarısız bir varsayılan eklenti kurulumu her bekleme süresinde yalnızca bir kez denenir.
- **Profil yeniden adlandırıldığında eklentiler doğru profilde kalıyor.** Bir profil yeniden adlandırıldığında, taşındığında ya da silindiğinde eklenti işleri doğru profile bağlı kalır.
- **Gateway yeniden başlatmaları daha sağlam çalışıyor.** Ayar değiştiğinde tek bir platform adaptörü, gateway'in tamamı yeniden başlatılmadan açılır ya da kapanır. Başarısız bir `/restart` sonraki yeniden başlatmaları engellemez. Tamamlanmayan bir durdurma kapanma bekçisini devre dışı bırakmaz. Eklentisi eksik olan bir platform gateway'in açılmasını geciktirmez.
- **Eklentiler için yeni API yüzeyleri açıldı.** Eklentiler çalışan turu Hermes'in mi başlattığını ve oturumun nasıl oluşturulduğunu okur. Adı verilmiş bir işi zamanlayabilir ve gateway'in sessizlik yardımcılarını kullanabilir.
- **Komut satırı ve terminal arayüzü OSC 7577 protokolünü destekliyor.** Terminal, Hermes'i kapandıktan sonra aynı oturumda yeniden açabilir.
- **İstem önbelleği daha verimli kullanılıyor.** Bir isteğin istemi cevap üretilirken de sıcak tutulur. Başarısız bir canlı tutma çağrısı önbelleğe dokunmuş sayılmaz. Uzun cevaplarda önbellek daha geç soğur.

### Küçük düzeltmeler ve iyileştirmeler

- **Windows:** Paket yöneticisi kopyalama, silme, önbellek ve kurtarma yollarını Windows'ta uzun yol biçimiyle yazar. İndirme eşzamanlılığı ve yeniden deneme ayarları korunur.
- **Dashboard:** `hermes dashboard password`, çok satırlı değerler içeren bir `.env` dosyasında atamaları bütün olarak siler. UTF-8 olmayan bir `.env` dosyası, `config.yaml` yazılmadan önce reddedilir.
- **hermes doctor:** PATH satırlarını değerlendiren mantık düzeltildi. Komut, tek bir komut için PATH ayarlayan satırları ya da `PYTHONPATH=` satırlarını yanlışlıkla PATH ayarı saymaz.
- **Oturum arama:** `session_search` sıfır sonuç ya da kendi aramalarının yankısı yerine gerçek geçmişi döndürür. Tarihe göre sıralama da düzeltildi.
- **Profiller:** Dışa aktarılan bir profildeki bağlantılar göreli yazılır. Arşiv başka bir makinede içe aktarılır. İçe aktarılan profilin `.env` dosyası yalnızca sahibine açıktır.
- **Komut satırı:** Oturum ve eklenti seçicilerinde ok tuşları yeniden çalışır.

## Hermes v0.23.4 — 24 Kasım 2026

**Kısaca:** v0.23.4 bir yama sürümüdür. Eski backend gateway'e taşınır. Masaüstü daha akıcı çizilir. Kurumsal güvenlik ayarları merkezi yapılandırmadan okunur.

### Öne çıkanlar

- **Eski backend'i gateway'e taşımak kolaylaştı.** `hermes gateway migrate --backends` eski serve ya da dashboard backend'ini gateway'e taşır. Komut önce bir plan ve ön kontrol çıkarır. `--dry-run` ile deneme yapılır. Sorun çıkarsa geri alma desteklenir. Dashboard'un Sistem sayfasına da bu taşıma için bir kart eklendi. `hermes update` güncellemeden sonra hâlâ eski bir backend çalışıyorsa bunu adıyla bildirir.
- **Eklenti ayarları terminalden düzenlenebiliyor.** `hermes plugins config` bir eklentinin ayarlarını terminalden değiştirir. Terminalden bir eklenti kurulduğunda Hermes yeni ayarları listeler ve düzenlemeyi önerir.
- **Masaüstünde sandbox izinleri onay kartıyla soruluyor.** Bir sandbox bir klasöre ya da bir siteye erişmek istediğinde masaüstü uygulaması bunu bir onay kartıyla sorar.
- **Masaüstü daha akıcı çalışıyor.** Akan cevapların ve sohbet geçmişinin çizimi hızlandı. Uzun cevaplar her parçada mesajın tamamını yeniden işlemez. Profil değiştirme yavaş sürdüğünde kademeli bir gösterge çıkar. Başarısız olursa tekrar denenir.
- **Gateway hangi istemcinin konuştuğunu biliyor.** Masaüstü ve web uygulaması gateway'e bağlanırken kendilerini tanıtır. Her tur, onu gönderen istemciyle işaretlenir. Eklentiler bu bilgiyi okur.
- **Dashboard şifresi terminal sormadan ayarlanabiliyor.** `hermes dashboard password` etkileşimli bir istem olmadan giriş şifresini belirler.
- **Beceri açıklama uzunluğu ayarlanabiliyor.** `skills.index_desc_limit` ayarı beceri dizinindeki açıklamaların uzunluğunu belirler. Hatalı bir değer varsayılan 60'a döner.
- **Güvenlik ayarları merkezi yönetimi dikkate alıyor.** Güvenlik ve adres güvenliği ayarları yönetilen kapsamdaki yapılandırmadan da okunur. Merkezi olarak verilen güvenlik ayarları atlanmaz.

### Küçük düzeltmeler ve iyileştirmeler

- **Windows:** Dashboard ve gateway, `wmic` olmayan Windows sistemlerinde de backend'i bulur. Elle başlatılmış bir backend yeniden başlatıldığında kendi çalışma klasöründe açılır. Farklı büyük-küçük harfle yazılmış bir `.env` dosyası açıkça reddedilir. Başarısız bir profil içe aktarma geride dosya bırakmaz.
- **Kayıtlı giriş bilgileri:** Şifre ve giriş bilgisi doldurma akışı sıkılaştırıldı. Şifre ve kart bilgileri tuş vuruşu olarak gönderilmez. Her doldurma doğrulanmış sayfa oturumuna bağlanır. Parantez içinde ülke kodu olan telefon numaraları doğru kaydedilir.
- **Kanban:** Modeli belirtilmemiş kartlar, yerel ya da kendi sunucunuzda çalışan bir modele gidecekse ertelenir. Kartın modeli komut satırıyla aynı mantıkla seçilir.
- **Zamanlanmış görevler:** Bozuk ya da kod biçiminde yazılmış bir `[SILENT]` işareti sohbete düşmez.
- **Bellek:** Kapalı bir bellek sağlayıcısı listelenirken yüklenmez. Panel, park edilmiş bir sağlayıcının neden yüklenmediğini daha açık anlatır.
- **Sertifikalar:** Dışa aktarılmış bir `SSL_CERT_FILE` sertifika paketi korunur. Özel sertifika kullanan kurumsal ağlarda bu paket işe yarar.
- **Terminal araçları:** Kaydedilen terminal önizlemesi çıktının son kısmını da gösterir.

## Hermes v0.23.3 — 20 Kasım 2026

**Kısaca:** v0.23.3 bir yama sürümüdür. Resmî masaüstü kurulum paketi bu sürümde değişmedi. Bu airgap paketi v0.23.3 kaynağından derlendi. Paketteki `hermes.exe` v0.23.3 bildirir.

### Öne çıkanlar

- **İstem önbelleğinin yaşam döngüsü tek yerden yönetiliyor.** Uzun araç çalıştırmaları boyunca önbellek sıcak tutulur. Boşta kalan sohbetler bir saatlik süre dolmadan sıkıştırılır. `prompt_caching.cache_ttl` ayarının varsayılanı `auto` oldu.
- **Sıkıştırmada araç sonuçları arşivleniyor.** Sohbet sıkıştırılırken atılan araç sonuçları arşivlenir.
- **Proaktif temizlik varsayılan olarak açık.** Eski araç sonuçlarını proaktif olarak budayan özellik varsayılan olarak açıktır.
- **İlk kurulum tek soruya indi.** Komut satırının ilk çalıştırma kurulumu tek soruyla tamamlanır.
- **Bot sohbetinde yeni şerit.** Bot sohbetinin yazma alanının üstünde takım arkadaşlarının beklendiğini söyleyen bir şerit vardır.
- **Depolama katmanı.** Depolama bir kalıcılık arayüzünün arkasına ayrıldı. SQLite arka ucu bu arayüzün altında çalışır.

### Güvenlik güncellemeleri

- Bağımlılık güvenlik güncellemeleri yapıldı. `oauthlib`, `opentelemetry` ve `tornado` yenilendi.

### Güncelleme notu

- Bu airgap paketinde güncelleme, zip içindeki kurulum betikleriyle yapılır.

## Hermes v0.23.2 — 17 Kasım 2026

**Kısaca:** v0.23.2 bir yama sürümüdür. Resmî masaüstü kurulum paketi bu sürümde değişmedi. Bu airgap paketi v0.23.2 kaynağından derlendi. Paketteki `hermes.exe` v0.23.2 bildirir.

### Öne çıkanlar

- **Kalıcı alt ajanlar.** Gateway yeniden başlasa veya çökse bile alt ajanlar kendi sohbetlerinde sürdürülür.
- **Oturum başına bir istem önbelleği saati.** Her oturum kendi istem önbelleği saatini kullanır.
- **Yeni komutlar.** `hermes fallback check` yedek zincirinin hazır olup olmadığını kontrol eder. `hermes update --force` gateway'leri boşalmayı beklemeden durdurur.
- **Zamanlanmış iş seçenekleri.** Zamanlanmış işlerde cevap sarmalayıcısı kapatılır. Her çalıştırmada yeni bir konu açılır.
- **Eklenti arayüzü genişledi.** `ctx.fork_session`, `ctx.redact_text()` ve `ctx.register_idle_task` eklendi. Modül taşınmalarında güncellemelerin çalışması için uyumluluk katmanları geldi.

### Küçük düzeltmeler ve iyileştirmeler

- **Masaüstü ve özel sağlayıcı:** Eski bir `custom` sağlayıcısıyla açılmış sohbetler güncellemeden sonra yeniden mesaj gönderir. Bu yol, şirket içi model sunucusuna bağlı sohbetleri de kapsar.
- **Yayın akışı:** Yapılacaklar veya bellek çağrısının yanında akan bir masaüstü ya da terminal yanıtı artık durur. Durdur düğmesi açık kalmaz.
- **Masaüstü yazı:** Uygulama açılırken ve son sohbet sürdürülürken yazılanlar kaybolmaz. Yeniden bağlandıktan sonra yanıt bir kez ve eksiksiz görünür.

## Hermes v0.23.1 — 10 Kasım 2026

**Kısaca:** v0.23.1 bir yama sürümüdür. Grup sohbetleri gateway üzerinde yürür. Esc ile önceki mesaja dönülür. Uygulama içi tarayıcı kayıtlı girişleri doldurur.

### Öne çıkanlar

- **Esc ile geri sarma.** Terminal arayüzünde ve klasik komut satırında Esc ile önceki mesaja dönülür.
- **Grup sohbetleri masaüstü kapalıyken de çalışıyor.** Grup sohbeti bir gateway üzerinde yürür. Başka bilgisayarlardaki botlar odaya alınır.
- **Kayıtlı gateway bağlantıları ortak.** Masaüstü ve web uygulaması aynı kayıtlı gateway bağlantılarını paylaşır. Silinen bir bağlantı yeniden başlatmadan sonra geri gelmez. Kayıtlı SSH terminalleri SSH üzerinden açılır ve bağlantılar test edilir.
- **Uygulama içi tarayıcıda gerçek profil.** Uygulama içi tarayıcı gerçek tarayıcı profiliyle oturum açar. Kayıtlı girişler adres çubuğundan doldurulur.
- **Yeni komutlar.** Yerel istemciler için `hermes gateway attach` eklendi. `hermes clipboard image --json` panodaki görüntüyü verir.
- **Eklenti arayüzü genişledi.** Oturuma özel ortam değerleri, eklenti JSON-RPC yöntemleri ve olayları, `llm.oneshot` yardımcı görevleri eklendi. Sıkıştırmada `conversation_id` değişmez. Gateway'de `on_session_open` ve `post_curator_run` kancaları vardır.

### Küçük düzeltmeler ve iyileştirmeler

- **Performans:** Sohbet geçmişi ve devir okumaları hızlandı. Tek seferlik çalıştırmalar otomatik oturum başlığı çağrısını atlar.
- **Onaylar:** Eğik çizgi onayları ve netleştirme soruları yalnızca isteyen kişiden yanıt kabul eder. `approvers: []` gerçek göndereni bağlar.
- **Oturumlar ve profiller:** Yeniden adlandırılan profillerin sohbetleri devam eder. Taşınan profil deposu oturumlarını korur.
- **Araçlar:** Hiç yanıt vermeyen bir `check_fn` gateway'in ilk turunu kilitlemez. `type` adlı araç şeması anahtarı isteği çökertmez.
- **Güncelleme:** Bırakılan paketlerin klasörleri temizlenir. Başlangıç dosyası eksik hedefe güncelleme reddedilir. Gateway başlatma dosyaları önce yeniden yazılır.
- **Günlük:** Vekil adresleri kimlik bilgileri olmadan günlüğe yazılır.
- **Ses:** Yerel konuşma tanıma için PyAV 18.1.0 ve faster-whisper 1.2.1 sabitlendi.
- **Masaüstü:** Yolunda `#` geçen medya dosyaları tanınır. `/model` komutu doğru model değişikliğinden geçer. Grup sohbetinde Yanıtla imleci mesaj kutusuna koyar.

## Hermes v0.23.0 — 6 Kasım 2026

**Kısaca:** v0.23.0 büyük bir sürümdür. Upstream, v0.22.1 ile v0.22.7 arasındaki yamaları da topladı. Odak, tek gateway etrafında toplanan masaüstü ve web deneyimi, grup sohbetleri ve daha hafif uzun ömürlü çalıştırmadır.

### Öne çıkanlar

- **Masaüstü tarayıcı sekmesinde de açılıyor.** Gateway kendi web uygulamasını sunar. Aynı sohbetler, grup sohbetleri, eklentiler ve ayarlar yerel ağdaki bir tarayıcıda açılır. Bu yol varsayılan olarak kapalıdır.
- **Her konuşmanın sahibi tek gateway.** Komut satırı, terminal arayüzü, masaüstü, düzenleyiciler ve zamanlanmış işler aynı oturumu paylaşır. Çift yazma ve kayıp mesaj riski azalır.
- **Terminalde görüntü.** Yapıştırılan veya araçların aldığı ekran görüntüleri komut satırı ve terminal arayüzünde çizilir.
- **Konuşma geri sarılıyor.** Esc tuşuna iki kez basılır veya `/rewind` yazılır. Önceki mesaj düzenlenip yeniden gönderilir. İstenirse o noktadan yeni oturum çatallanır.
- **Birden fazla makine tek pencerede.** Yerel ve SSH ile bağlanan gateway'ler aynı anda bağlı kalır. Grup sohbeti farklı makinelerdeki botları bir araya getirir.
- **Grup sohbetleri kendi kendine yürüyor.** Lider yönlendirmesi, zamanlanmış işin odaya yazması, oda amacı ve ortak notlar vardır. Botların birbirini sonsuz döngüde çağırması engellenir.
- **Ücretli araçlarda fiyat ve harcama limiti.** Onay isteminde çağrı fiyatı ve sohbet toplamı görünür. Limit aşımında Hermes sorar.
- **Alt ajan seçimi eklentiyle yapılır.** Varsayılan temsil ya da `advanced-delegation` seçilir. Komut `/delegation` şeklindedir.
- **Çalıştırma daha hafif.** Zamanlanmış işlerin istem önbelleği tutulur. Tek seferlik çağrılar kısalır. Uzun yaşayan gateway kapalı oturumların belleğini bırakır.
- **Tanıtım videosu pakette.** v0.23.0 tanıtım videosu zip içindedir. Dosya `docs/video/NousResearch-hermes-v0.23.0.mp4` yolundadır. Yanında `docs/video/KAYNAK.txt` durur.

### İndirme ve kurulum

- **Paket:** `HermesAirgapBundle_v0.23.0_Win10_Desktop.zip` dosyası Windows 10 x64 için internetsiz kurulum paketidir.
- **Bütünlük:** Zip'in yanındaki `.sha256` dosyasıyla aktarımdan sonra SHA256 değerini kontrol edebilirsiniz.

## Hermes v0.22.7 — 4 Kasım 2026

**Kısaca:** v0.22.7 bir yama sürümüdür. Grup sohbetlerine lider yönlendirmesi, oda amacı ve zamanlanmış iş yazması geldi.

### Öne çıkanlar

- **Grup sohbetlerinde lider yönlendirmesi geldi.** Masaüstü grup sohbetinde isteğe bağlı lider yönlendirmesi açılır. Odanın başlığında Lead rozeti görünür.
- **Zamanlanmış işler grup sohbetine yazabiliyor.** Zamanlanmış işler grup sohbeti odalarına mesaj gönderir.
- **Oda amacı ve ortak notlar eklendi.** Grup odalarına amaç ve paylaşılan notlar konur.
- **Grup odası düzeni sadeleşti.** Üyeler tek sohbet sütununda toplanır. Her üyenin anlık durumu görünür.
- **Sabitlenmiş Kanban panoları sekme oldu.** Sık kullanılan Kanban panoları hızlı geçiş sekmeleri olarak sabitlenir.
- **Diyagramlar çiziliyor.** Mermaid diyagramları ve TeX etiketleri işlenir.
- **Güncelleme hatası daha okunaklı.** Masaüstündeki güncelleme hata kutusu, başarısız güncellemenin çıktısını gösterir.
- **Web erişimi ilerlemeyi gösteriyor.** Başlatma adımında hangi aşamada olunduğu ve çalışan bir saat görünür.

### Küçük düzeltmeler ve iyileştirmeler

- **Dashboard güvenliği:** CORS ve WebSocket yükseltmeleri yalnızca belgelenmiş loopback kökenlerine güvenir. Sabit geliştirme portlarına güven kaldırıldı.
- **MCP:** stdio çocuk süreçleri, etkin profilin `HERMES_HOME` değerini alır. Aynı adlı sunucu her profilde ayrı çocuk olarak açılır.
- **Profiller:** Zorla kurulumda profil dizinleri korunur.
- **Araç tanımları:** Canlı oturumdaki araç listesi, bir `check_fn` geri döndüğünde donuk kalır.
- **Onay kuralları:** Onaylanmış bir kural kimlik bilgisi yüklemesini gizlemez. Varyasyon seçicileri daha doğru taranır.
- **Hızlı giriş:** Eski gateway sürümleriyle hızlı giriş çalışmaya devam eder.
- **Oturum:** Gözatma keşfi için varsayılan on oturum sınırı ayrı tutulur.

## Hermes v0.22.6 — 3 Kasım 2026

**Kısaca:** v0.22.6 bir yama sürümüdür. Web uygulaması gateway'in kendi portundan sunulur. Zamanlanmış işler durdurulur. Sohbet sıkıştırması önceden hazırlanır.

### Öne çıkanlar

- **Web uygulaması geldi.** Hermes tarayıcıdan da kullanılır. Web uygulaması gateway'in kendi portundan sunulur. Masaüstündeki Web Erişimi ayarı uygulamayı yerel ağda açar. Masaüstü eklentileri tarayıcı sekmesinde de çalışır.
- **Model sabitlemesi geçmişi silmeden kaldırılıyor.** `/model reset` bir sohbete sabitlenmiş modeli sohbet geçmişini kaybetmeden temizler.
- **Beceriler kilitlenebiliyor.** Bir beceri, ajanın kendi kendine değiştirmesine karşı kilitlenir. Bu işlem masaüstündeki Yetenekler ekranından yapılır.
- **Zamanlanmış işler daha kontrollü çalışıyor.** `hermes cron cancel` çalışan bir işi durdurur. Her iş için kaçırılan çalıştırmada ne yapılacağı seçilir. Masaüstündeki düzenleyiciye Durdur düğmesi eklendi.
- **Sohbet sıkıştırma önceden hazırlanıyor.** `compression.prepare_ahead` sıkıştırmayı gerektiği anda değil önceden hazırlar.
- **Alt ajan seçimleri hatırlanıyor.** `/delegation` ile yapılan seçimler bir sonraki oturuma taşınır.
- **Güvenlik seçenekleri eklendi.** Kasa anahtarı isteğe bağlı olarak işletim sisteminin anahtar zincirinde saklanır. `pre_llm_call` kancası bir isteği model çağrılmadan önce durdurur.
- **Masaüstünde kullanım kolaylıkları geldi.** Grup sohbetleri yeniden adlandırılır, dağıtılır ve içlerinde kişiler anılır. Ek yapıştırılır. Her profil, içinde sohbet olmasa bile kenar çubuğunda ayrı bir bölüm olarak görünür.

### Küçük düzeltmeler ve iyileştirmeler

- **Masaüstü ekleri:** Yerel masaüstünde her boyuttan dosya yeniden eklenir.
- **Windows:** Hermes kapanırken tarayıcı yardımcı süreçlerini yeniden düzgün kapatır.
- **Bildirimler:** Uygulama arka plandayken gelen bildirimde görev çubuğundaki simge yanıp söner.
- **Hata kartları:** Masaüstündeki hata kartları önem derecesini, tek bir önerilen eylemi ve kopyalanabilir ayrıntıları gösterir.
- **Masaüstü terminali:** Her terminal sekmesi, açıldığı gateway'e bağlı kalır.

## Hermes v0.22.5 — 26 Ekim 2026

**Kısaca:** v0.22.5 bir yama sürümüdür. Alt ajanlar farklı arka uçlara yönlendirilir. `hermes update` daha temkinli çalışır. Masaüstü Electron 44'e yükseldi.

### Öne çıkanlar

- **Alt ajanlar farklı arka uçlara yönlendiriliyor.** Alt ajanların hangi modelde ya da hangi profilde çalışacağı bir eşleme veya profil kuralıyla belirlenir. Bu ayar oturum bazında değiştirilir. Masaüstüne mod, model ve profil seçimi eklendi.
- **`hermes update` daha temkinli çalışıyor.** Güncelleyici, kendi reddettiği bir kararlı sürümü önermez ve bekletir. Windows'ta Python sürümü yeniden sabitlendiğinde `hermes update` eski başlatıcıda takılı kalmaz. `.git` klasörü bozulmuş kurulumlarda duraklatılmış gateway'ler güncellemeden sonra yeniden çalışır.
- **Bazı özellikler çekirdekten eklentilere taşındı.** `hermes mcp serve`, Singularity terminal arka ucu ve `hermes import-agent` çekirdekten çıktı. Bunlar ayrı eklentiler olarak gelir. Kurulum sırasında makinede başka bir ajan bulunursa Hermes içe aktarma eklentisini önerir.
- **Masaüstünde kullanım kolaylıkları geldi.** Sohbetler kenar çubuğunda sürüklenerek sabitlenir ya da sabitleme kaldırılır. Uygulama Electron 44'e yükseldi. Uygulama sesleri kapatılır. Sessiz bildirim desteklenir.
- **Eklenti komutları seçim isteyebiliyor.** Eklentilerin eğik çizgi komutları kullanıcıya seçenek sunar ve birini seçtirir.
- **Güvenlik güncellemeleri yapıldı.** Pillow 13'e geçildi. certifi, aiohttp, oauthlib, simple-git ve vite bilinen güvenlik açıkları nedeniyle güncellendi.

### Küçük düzeltmeler ve iyileştirmeler

- **Sohbet:** Çalışma klasörü silinmiş bir sohbet klasörün bulunamadığını açıkça söyler. `/compress` ve `/btw` eksik klasörün adını verir.
- **Masaüstü grup sohbetleri:** Hangi botun o an çalıştığı yeniden görünür.
- **MCP:** Webhook tabanlı bir MCP olay istemcisi eklendi. Hermes, MCP bağlantısında kendini gerçek sürüm numarasıyla tanıtır.
- **Hız sınırı:** Hız sınırına takılıp yeniden denenen bir çağrı artık aynı çağrının tekrarlandığı uyarısına yol açmaz.
- **Dashboard:** Araç seti, kanal ve terminal arka ucu seçimleri hedef profilin kendi ayarlarına göre doğrulanır.
<!-- airgap-changelog:end -->

<!-- factory-changelog:start -->
## Factory ve kurulum asistanı

## Kurulum Asistanı v1.0.4 — 2026-12-09
- **Kopyala düğmesi:** "Hermes şu an açık" penceresindeki kopyala düğmesi artık okunur. Yazısı "Komutu kopyala"dır. Tıklanınca kısa süre "Kopyalandı" yazar. Düğme listenin altında kesilmez.
- **Tamam düğmesi:** Mavi düğmenin yazısı beyazdır. İptal ile aynı boydadır.
- **Komut:** Kopyalanan PowerShell tek satırdır. Süreç numaraları `$ids` dizisindedir. Satır kaydıran ters tırnak yoktur.
- **Kapsam:** Liste ve komut yalnızca `%LOCALAPPDATA%\hermes` altındaki programları hedefler. Makinedeki diğer Python süreçleri kapanmaz. Çok sayıda süreç kaydırılabilir listede ve bir sayaçla gösterilir.

## Kurulum Asistanı v1.0.3 — 2026-12-04
- **Açık süreç uyarısı:** Hermes açıkken çıkan pencerede, tespit edilen süreçleri kapatan kopyalanabilir bir PowerShell komutu gösteriliyor. Komut salt okunur, eşit aralıklı bir metin kutusunda duruyor; **Komutu kopyala** düğmesi panoya kopyalıyor ve kısa bir "Kopyalandı" bildirimi veriyor.
- **Güvenlik:** Komut `Get-Process -Id ...` ile yalnızca listedeki PID'leri alıyor ve `ProcessName` süzgeciyle yalnızca asistanın gördüğü süreç adlarını (ör. `python`, `bash`) hedefliyor. Böylece PID yeniden kullanılırsa alakasız bir süreç kapatılmıyor. Asistan süreçleri kendisi kapatmıyor; komutu kullanıcı PowerShell'de çalıştırıyor.
- **Kayıt:** Aynı komut kurulum kaydına da yazılıyor. Tamam hâlâ süreçleri yeniden kontrol ediyor, İptal kurulumu durduruyor.
- **Testler:** Komut üretimi boş, tek, birden fazla ve uzun (satır kaydırmalı) PID listeleri için birim testleriyle doğrulanıyor.

## Kurulum Asistanı v1.0.2 — 2026-11-27
- **Sahada görülen sorun:** "Kurulum / güncellemeyi atla" işaretliyken asistan güncelleme yapmadı. Buna rağmen kurulum adımında yeşil tik ve "Hermes hazır" gösterdi; Hermes 0.23.0'da kaldı.
- **Yeni davranış:**
  - **Onay sorusu:** Paket daha yeniyse atlamadan önce "Paket daha yeni (vX). Yine de atlansın mı?" diye soruluyor. Varsayılan cevap "Hayır, güncelle".
  - **Paket sayfası:** "⚠ Güncelleme YAPILMAYACAK" uyarısı gösteriliyor.
  - **Adım rengi:** Atlanan kurulum adımı yeşil değil; turuncu (!) ya da gri (–) görünüyor.
  - **Özet sayfası:** "Hermes hazır" yerine turuncu "Güncelleme atlandı: kurulu vX, paket vY" çıkıyor. Yanında **Geri dön ve güncellemeyi yap** düğmesi var.
- **Koruma:** Kurulum betiği 0 ile bitip `hermes --version` paket sürümünü göstermezse bu artık hata sayılıyor; kayıt dosyası gösteriliyor. Kayda "Kurulum adımı: ÇALIŞACAK/ATLANDI" satırı yazılıyor.
- **Sertifika özeti:** Tamamlanan işler geçmiş zamanla yazılıyor (ör. "company-ca.pem oluşturuldu").
- **Testler:** Windows e2e testine, sahadaki durumu birebir tekrarlayan bir atla senaryosu eklendi. 3 yeni birim testi eklendi.

## Kurulum Asistanı v1.0.1 — 2026-11-26
- **Sertifika bir kez kurulur:** Asistan açılışta mevcut kurulumu tanıyor. Kontrol ettikleri: `company-ca.pem`, `company-ca-bundle.pem`, dört kullanıcı değişkeni, Windows deposu ve eski betikle yapılmış kurulum.
- **Zaten kuruluysa:** Adım atlanıyor; dosya istenmiyor ve onay penceresi açılmıyor.
- **Eksik varsa:** Mevcut sertifikadan sessizce tamamlanıyor.
- **Süre kontrolü:** 30 gün içinde dolacak sertifika için uyarı veriliyor. Süresi dolmuşsa yeni dosya isteniyor.
- **Güncellemeden sonra:** certifi listesi değiştiyse CA paketi sessizce tazeleniyor.
- **Testler:** 17 yeni birim testi eklendi. Windows e2e testine ikinci bir çalıştırma eklendi (zaten kurulu durumu; onay penceresi açılmamalı).

## Kurulum Asistanı v1.0.0 — 2026-11-26
- **Yeni:** `installer-app/` altına `HermesKurulumAsistani.exe` eklendi. İntranet PC için Türkçe, pencereli kurulum ve güncelleme sihirbazı. Adımları: paket ve SHA256 kontrolü, ZIP'i açma, paketin kendi `InstallOrUpdateHermesAirgapped` betiğini `Auto CleanVenv` ile çalıştırma (canlı ilerleme ve kayıt dosyasıyla), şirket sertifikasının kurulması (kullanıcı düzeyinde ortam değişkenleri, CA paketi ve isteğe bağlı CurrentUser deposu; yönetici yetkisi gerekmez), isteğe bağlı `hermes model` → Custom endpoint ayarı (Hermes'in kendi koduyla), özet ekranı ve geri alma.
- **Yeni workflow:** `installer-app.yml` exe'yi Windows'ta derler, test eder, açılış testinden geçirir ve artifact olarak yükler. Airgap paket release'lerine dokunmaz.

## Release notları — 2026-10-27
- **Türkçe sürüm özeti:** Her airgap release'inin açıklaması artık o Hermes sürümünde bir önceki sürüme göre gelenleri anlatan Türkçe bir özetle başlıyor; aynı metin `SURUM-NOTLARI-<sürüm>.md` olarak release'e ekleniyor (`.github/scripts/release_notes.py`, ayrıntı: `release-notes/README.md`).
- **Yeni workflow:** `release-notes.yml` zip'e dokunmadan var olan bir release'in yalnızca özetini yeniliyor.

## Factory v4.8.2 — 2026-12-08 (güncel)
- **Chromium:** Hermes v1.0.0, Chromium'u mühürlü masaüstü paketinden çıkardı. Tarayıcı aracı onu ilk kullanımda indiriyor. İnternetsiz kurulum indiremez. Worker aynı PM paketini payload'a geri koyuyor. `chrome.exe` yoksa factory paketi reddediyor.
- **Kontrol:** `tests/check_worker.py` seçimin izin listesiyle örtüşmesini ve ilk kullanım kümesinin tam olarak `chromium` olmasını istiyor. Küme kayarsa derleme duruyor.

## Factory v4.8.1 — 2026-10-23
- **Düzeltme:** ASCII dışı dosya adı kontrolünde `-notmatch` yerine `-cnotmatch` kullanılıyor. Windows PowerShell 5.1, tr-TR yerel ayarda `I` harfini `ı` yaptığı için `LICENSE.electron.txt` yanlışlıkla reddediliyordu.
- **Gözlem:** desktop.py `--win msix` verdiği için MSIX yan ürün olarak oluşuyor. Pakete girmiyor; yorumlar buna göre düzeltildi.
- **Sonuç:** v0.22.4 paketi üretildi ve intranette `Auto CleanVenv` ile **sorunsuz kuruldu** (23–26.10).

## Factory v4.8 — 2026-10-23
- **Sürüm seçimi:** `-VersionRef latest` varsayılan oldu (GitHub `releases/latest`). Checkout yoksa factory `jobs\<sürüm>_Slim\src` altına klonluyor.
- **WinError 5 düzeltmesi:** Hazırlıktan önce eski `apps\desktop\build\agent-payload` ve `apps\desktop\release` klasörleri salt okunur bayrağı temizlenerek siliniyor (`attrib -R`, `Remove-Item -Force`, robocopy yedeği).
- **Önbellek:** Masaüstü indirme önbelleği sürümler arasında paylaşılıyor (`C:\H4\desktop-cache` ya da en yeni `jobs\*\desktop-cache`).
- **Upstream:** v0.22.4 farkları kontrol edildi, worker v0.22.4 kaynağına karşı test edildi.

## Factory v4.7 — 2026-10-22
- **Yeni script:** `BuildHermesDesktopWin10.ps1/.bat` minimal Windows 10 masaüstü paketini üretiyor.
  - `helpers/desktop_minimal_worker.py`, upstream'in araç seçimini (`_bundle_package_names`) ve venv extras'ını (`web+mcp`) değiştiriyor.
  - Araç izin listesi: python, uv, node, npm, ffmpeg, ripgrep, git, chromium, agent-browser.
  - Paketleme `desktop.py --prepared … -- --dir` ile yapılıyor; tek runtime `app\resources\agent-payload`.
  - Pakette tüm dosyaların SHA256'sını içeren `app-manifest.tsv` ve `BUNDLE.json` (şema 5, `legacy-auto-cleanvenv-win10-desktop`) var.
  - Yasaklı bir araç pakette kalırsa paketleme reddediliyor.
- **Yeni installer** (`templates/DesktopInstallOrUpdateHermesAirgapped.ps1`):
  - Modlar: `Auto|Install|Update|Pilot|Rollback`; `CleanVenv` kabul ediliyor.
  - Akış: yedek, geçici kopya, her dosyanın doğrulanması, CLI testi, geçiş; ardından PATH, shim, `StartHermesDesktop.bat` (`hermes` klasörü + masaüstü), Başlat menüsü kısayolu ve `config migrate`.
  - Hata olursa otomatik geri yükleme yapılıyor.
- **Bağımsız PS 5.1 incelemesinden sonra düzeltilenler:**
  - Rollback artık `switching` ve `failed-partial` durumlarını da kabul ediyor; taşınacak yollar durum dosyasına taşımadan önce yazılıyor.
  - Rollback önce bütün yedekleri kontrol ediyor; eksik varsa hiçbir şeye dokunmuyor.
  - Otomatik geri yükleme, yeni uygulamayı yalnızca gerçekten etkinleştirildiyse kenara alıyor.
  - Durum dosyası UTF-8 okunuyor ve atomik yazılıyor.
  - Rollback'te PATH seçici geri yükleniyor; başlatıcılar `%LOCALAPPDATA%` ile yazılıyor.
  - Fazladan dosya kontrolü ve MOTW temizliği eklendi; Sysnative PowerShell kullanılıyor; taşıma işlemleri tekrar deneniyor.
- **Ne zaman çalışır:** Tek başına çalışmaz; v4.6 checkout'u gerekir (v4.8'de kaldırıldı).

## Masaüstü delta kiti v1.0 — 2026-10-22
- **Amaç:** Factory'deki `win-unpacked` klasörünü, intranete zaten taşınmış native payload ile dosya dosya karşılaştırıp yalnızca farkı taşımak (265 MB).
- **Intranet tarafı:** Uygulamayı yeniden kuruyor, 43.005 dosyayı doğruluyor ve izole bir profille başlatıyor. MSIX'siz masaüstü uygulamasının Windows 10'da çalıştığını kanıtladı.
- **Düzeltme:** Simülasyonda strict mode'daki `.Count` hatası bulundu ve düzeltildi.

## CLI Pilot v1.2 — 2026-10-22
- **Düzeltme:** v1.1'deki `-BundleRoot "%~dp0"` hatası; sondaki `\"` yola tırnak ekliyordu. Klasör artık ortam değişkeniyle aktarılıyor ve 5 aday yol deneniyor.
- **Düzeltme:** PS 5.1'deki `2>&1` + `Stop` hatası. stdout ve stderr Process API ile ayrı yakalanıyor, zaman aşımı var.
- **Eklenenler:**
  - `PYTHONUTF8`; pilot yolu artık üretim yolundan kısa.
  - ZIP SHA256 ve tam çıkarma kontrolü; yol uzunluğu, disk ve LongPaths raporu.
  - `doctor` (bilgi amaçlı) ve mevcut kurulumun önce/sonra parmak izi.
- **Sonuç:** Üretim PC'de `PILOT_OK`.

## Önceki sürümler (devralınan, 21.10.2026'ya kadar)
- Factory v3 → v4.6 ve Pilot v1 / v1.1: ayrıntılar `docs/04-kronoloji.md` ve `archive/handoff-2026-10-21/` içinde.
<!-- factory-changelog:end -->
