## Hermes Agent v1.0.0 → v1.0.1: bu sürümde neler var?

_Upstream yayın tarihi: 11 Aralık 2026 · karşılaştırma: önceki airgap paketi v1.0.0_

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

### İndirme ve kurulum

- **Paket:** `HermesAirgapBundle_v1.0.1_Win10_Desktop.zip` (Windows 10 x64, internetsiz kurulum).
- **Bütünlük:** Zip'in yanındaki `.sha256` dosyasıyla aktarımdan sonra SHA256 değerini kontrol edebilirsiniz.
- **Kurulum:** Zip'i intranetteki makinede `C:\H4Transfer` altına açın, `HermesAirgapBundle_v1.0.1_Win10_Desktop` klasöründe önce `InstallOrUpdateHermesAirgapped.bat Pilot`, ardından `InstallOrUpdateHermesAirgapped.bat Auto CleanVenv` komutunu çalıştırın. Kurulum önceki sürümü yedekler; sorun olursa `RollbackHermesAirgapped.bat` son kurulumu geri alır.


## Önceki sürümler

### Hermes v1.0.0 — 8 Aralık 2026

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

### Hermes v0.23.6 — 2 Aralık 2026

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

### Hermes v0.23.5 — 28 Kasım 2026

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

### Hermes v0.23.4 — 24 Kasım 2026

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

### Hermes v0.23.3 — 20 Kasım 2026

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

### Hermes v0.23.2 — 17 Kasım 2026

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

### Hermes v0.23.1 — 10 Kasım 2026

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

### Hermes v0.23.0 — 6 Kasım 2026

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
- **Kurulum:** Zip'i `C:\H4Transfer` altına açın. Klasörde önce `InstallOrUpdateHermesAirgapped.bat Pilot`, ardından `InstallOrUpdateHermesAirgapped.bat Auto CleanVenv` çalıştırın.

### Hermes v0.22.7 — 4 Kasım 2026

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

### Hermes v0.22.6 — 3 Kasım 2026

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

### Hermes v0.22.5 — 26 Ekim 2026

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

_Tüm geçmiş notların repo kopyası: [CHANGELOG.md](https://github.com/PashaBuilds/hermes-win10-airgap/blob/main/CHANGELOG.md)._

