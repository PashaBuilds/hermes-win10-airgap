# Değişiklik günlüğü

<!-- airgap-changelog:start -->
## Airgap paketleri

Bu bölüm `release-notes/` altındaki Türkçe sürüm notlarından üretilir. En yeni sürüm üsttedir. Başlıktaki tarih, bu repodaki airgap paketinin yayın tarihidir.

## Hermes v1.0.0 — 8 Aralık 2026

**Kısaca:** Hermes Agent 1.0.0 ilk kararlı sürümdür. Ürün resmî olarak beta döneminden çıktı. v1.0.0 büyük bir sürümdür. Upstream bu sürüme Olympus adını verdi. v0.23.0'dan bu yana yaklaşık 22.110 commit ve 5.345 birleşmiş değişiklik toplandı. Dosya değişimi yaklaşık 18.380 dosyadır. Upstream, v0.23.1 ile v0.23.6 arasındaki yama sürümlerini bu notlarda tek tek belgeler. Bu depodaki yama paketlerinin kendi Türkçe notları, sürüm açıklamasının önceki sürümler bölümünde durur. Aşağıdaki özet resmî sürüm notlarından ve Chromium kararının commit kaydından yazıldı.

### Öne çıkanlar

- **Masaüstü ve web uygulamasının düzeni yenilendi.** Sol tarafta tek bir gezinme şeridi var. Sohbetler, ajanlar, bağlantılar, yetenekler, kitaplık, rutinler ve ayarlar buradadır. Kenar çubuğu makineye, ajana ve projeye göre gruplanır. Her ajanın bir özet sayfası vardır. Sayfalar bölünmüş görünümde açılır. Bu düzen varsayılandır. Eski düzen Ayarlar altındaki Görünüm bölümünden açılır. Sohbetler ve ayarlar iki düzende de durur.
- **Bu pakette Chromium hazır gelir.** Upstream, Chromium'u mühürlü masaüstü paketinden çıkardı. İlk tarayıcı işi yaklaşık 200 MB indirir. İndirme, tarayıcı aracı Chromium'u çalıştırmadan önce olur. İnterneti olmayan makine bu indirmeyi yapamaz. Bu airgap paketi aynı sabitlenmiş Chromium derlemesini payload içine geri koyar. `browser_exec` onu diskte bulur ve indirmez. Tarayıcı aracı hâlâ yerel Chromium kullanır. Ayrı bir agent-browser paketi v0.22.6'da kalkmıştı.
- **Hermes açık kalacak şekilde davranır.** Upstream'in kendi kurulumları yeni kurulumda oturum açılışında arka plan servisini açar. Kanal eklemek için gateway'in tamamını yeniden başlatmak gerekmez. Güncelleme, süren iş bitene kadar bekler. Bu airgap paketinin kurulum betiği açılış görevini ayrıca kurmaz. Başlat menüsü ve masaüstü kısayolu eskisi gibi yazılır.
- **Önbellek kendi süresini yönetir.** Sohbetin önbelleği, yeniden göndermekten ucuz olduğu sürece sıcak tutulur. Boşta kalan sohbet, önbellek dolmadan sıkıştırılır. Durum çubuğu ve `/usage` kalan süreyi gösterir. Varsayılan ayar `prompt_caching.cache_ttl: auto` değeridir. Upstream, istem önbelleği iyileştirmeleriyle API harcamasının yaklaşık yüzde 15 azaldığını bildiriyor. Şirket içindeki tasarruf, iç model sunucusunun istem önbelleğini destekleyip desteklemediğine bağlıdır.
- **Alt ajanlar çökmeden sonra sürdürülebilir.** Yeniden başlatma, çökme veya kullanım limiti kesilen yardımcı ajan kendi sohbetinde ve klasöründe devam eder. `delegation.auto_resume` bunu kendiliğinden yapar. Alt ajanlarda sabit adım tavanı kalktı. Tavanı geri getirmek için `delegation.max_iterations` yazılır.
- **MCP tek ekrandan yönetilir.** `/mcp` komutu veya `hermes mcp` her sunucuyu, araç anahtarını, yeniden bağlamayı ve oturum açmayı gösterir. Kopan sunucu kendiliğinden yeniden bağlanır. Hiç başlamayan sunucu giderek daha seyrek dener. Google, Microsoft Entra ve monday oturumları bu akışta tamamlanır.
- **Grup sohbetleri ve gelen kutusu genişledi.** Grup sohbeti gateway üzerinde yürür. Masaüstü kapalıyken de sürer. Başka makinelerdeki botlar aynı odaya oturabilir. Çalışan sohbete bot eklenir veya çıkarılır. Geçmiş silinmez. Masaüstünden kurulan zamanlanmış işlerin sonucu yeni gelen kutusuna düşer. Bitmiş bir sonuca cevap yazmak onu normal sohbete çevirir.
- **Kurulum tek soru sorar.** `hermes setup` beş ekran yerine modelin nasıl çalışacağını sorar. Ücretsiz model seçilirse hesap ve anahtar istenmez. İstenmeyen bir arka plan servisi kurulmaz.
- **Yeni modeller seçicidedir.** Gemini 4 Neon, Hydrogen ve Carbon modelleri vardır. GPT-6.2 Astra ve Sol modelleri vardır. Claude Mythos 5.2, hızlı kip ve 1 milyon bağlam ile listelenir.
- **Eklenti kataloğu yaklaşık üçe katlandı.** Kayıtlı eklenti sayısı 1.051'den 2.918'e çıktı. Doğrulanmış satıcı eklentisi sayısı 9'dan 20'ye çıktı. Resmî mobil bağlayıcı her profile kurulur ve telefon eşlenene kadar boşta bekler.
- **Kimsenin izlemediği tur kod gönderemez.** Rutin, uyanma veya arka plan işi olarak başlayan tur birleştirme, sürüm yayınlama ve `main` dalına itmeyi reddeder. `/yolo` yalnızca yönetici tarafından ve yalnızca özel sohbette açılır. Bu davranış varsayılan olarak açıktır.

### Küçük düzeltmeler ve iyileştirmeler

- **Komut adları sadeleşti.** `/reload-mcp` ve `/reload-skills` artık `/reload mcp` ve `/reload skills` olarak yazılır. Ayrıntı komutu `/verbose` olarak kaldı. Eski sohbete dönüş `/resume` ile yapılır. `/loop`, `/heartbeat` komutunun yerini aldı. Eski adlar yeni yazımı söyler.
- **Dosya araçları genişledi.** `read_file` günlüğün sonunu okur ve klasörü listeler. `search_files` aramanın eksiksiz olduğunu söyler. Python düzenlemeleri ty ile, TypeScript düzenlemeleri tsrs ile yaklaşık 20 milisaniyede denetlenir.
- **Esc Esc sohbeti yerinde tarar.** İkinci Esc son istemi gösterir. Ok tuşları eski istemler arasında gezer. Enter, seçilen istemi kutuya geri koyar. Gönderene kadar silinmez. Bu davranış komut satırında ve terminal arayüzünde vardır.
- **Webhook imzası değişti.** Yalnızca gövdeyi imzalayan eski `X-Webhook-Signature` başlığı artık 401 döner. Yeni gönderenler `X-Webhook-Signature-V2` ve `X-Webhook-Timestamp` kullanmalıdır. Kod barındırma servisinin kendi imza başlığı ve Linear imza başlığı çalışmaya devam eder.
- **Bazı kanallar eklentiye taşındı.** Feishu, Lark, Weixin, QQ Bot, DingTalk, WeCom ve Yuanbao çekirdekten çıktı. Bunları kullanan mevcut evler eklentiyi aynı ayarlarla alır. ByteRover ve RetainDB bellek sağlayıcıları da eklentiye taşındı.
- **Panel sohbetleri gateway'e geçti.** `dashboard.sessions` boşsa panel ve `hermes serve` sohbetleri profilin gateway'inde çalışır. Eski davranış için `dashboard.sessions: legacy` yazılır. İki komut da bunu kullanım dışı diye bildirir.
- **Güncelleme yarım kalmaz.** Başarısız bir `hermes update` ya tamamen uygulanır ya da tamamen geri alınır. Okunabilir `state.db` dosyasının üzerine yazılmaz.
- **Resmî masaüstü indirmesi küçüldü.** Upstream paketleri Chromium'u taşımadığı için yaklaşık 200 MB hafifledi. Bu airgap zip'i o indirmeyi intranet tarafına bırakmamak için Chromium'u içinde tutar. Paket boyutu bu yüzden v0.23.6 ile aynı mertebede kalır.

## Hermes v0.23.6 — 2 Aralık 2026

**Kısaca:** v0.23.6 bir yama sürümü. Upstream, v0.23.5'ten bu yana birleşen yaklaşık 586 PR'ı (2.533 merge olmayan commit, 4.998 dosya) tek bir stabil sürümde topladı. Bu paket GitHub sürümü (CLI ve kurulum paketleri), Microsoft Store uygulaması, Docker ve Hermes Cloud için yayımlandı. Upstream bu sürüm için de yalnızca kısa bir açıklama yayımladı ve ayrıntılı resmî notları v0.24.0 ile birlikte vereceğini söylüyor; o notlar v0.23.0'den bu yana her şeyi kapsayacak. Bu yüzden aşağıdaki özet, upstream'in kısa açıklamasına dayanıyor; bazı maddelerin ayrıntısı v0.24.0 notlarında netleşecek.

### Öne çıkanlar

- **Feishu, Lark, QQ Bot, DingTalk ve Weixin çekirdekten çıkıp eklenti oldu.** Bu dört kanal artık çekirdekte değil, eklenti olarak çalışıyor. Bunları kullanan mevcut kurulumlar eklentiyi otomatik alıyor. Feishu varsayılan olarak kuruluyor ve yapılandırılana kadar boşta bekliyor.
- **ByteRover ve RetainDB bellek sağlayıcıları kaldırıldı.** Bu iki bellek sağlayıcısı artık yok.
- **Zamanlanmış işler için cron Inbox geldi.** Desktop ve Web'de zamanlanmış iş sonuçları için bir cron Inbox var. Bu sonuçlara yerinde devam edilebiliyor.
- **`/loop` komutu `--forever` ve `--later` seçeneklerini kazandı.** Upstream bu seçenekleri v0.23.5 sonrası pencerede sayıyor; ayrıntıyı v0.24.0 notlarına bırakıyor.
- **Sohbet bazlı `/mute` geldi.** `/mute` artık sohbet bazlı bir anahtar olarak çalışıyor.
- **`/usage` ve durum çubukları önbellek durumunu gösteriyor.** Bu yüzeyler, prompt önbelleğinin canlı mı yoksa soğuk mu olduğunu ve kalan süreyi gösteriyor.
- **Nous Portal oturumu dolmadan uyarı geliyor.** Ana kanal, Nous Portal oturumunun süresinin dolmasına yaklaştığında uyarı veriyor.

### Küçük düzeltmeler ve iyileştirmeler

- **Slash komutları sadeleşti.** Ayrıntı komutu olarak `/verbose` kaldı. Birkaç komut da üst komutlarının altına alındı.
- **Matrix:** İsteğe bağlı olarak, gateway kapalıyken gelen mesajlar sonradan yakalanabiliyor.
- **CLI sağlayıcıları:** agent-CLI sağlayıcıları, bir profil altında birkaç oturumu havuzlayabiliyor.
- **Pencere planı seçicileri:** Model seçicilerinde maliyet çarpanları görünüyor.
- **WhatsApp Web:** WhatsApp Web derlemesi `config.yaml` içinde sabitlendi.
- **llm-wiki:** llm-wiki becerisi için isteğe bağlı yazımlı-graf (typed-graph) kipi eklendi.
- **Hız ve katalog:** Eklenti ve paket yöneticisi geçişleri hızlandı. Kataloğa da geniş bir yeni eklenti grubu eklendi.

## Hermes v0.23.5 — 28 Kasım 2026

**Kısaca:** v0.23.5 bir yama sürümü. Upstream, v0.23.4'ten bu yana birleşen yaklaşık 338 PR'ı (1.262 commit, 1.146 dosya) tek bir stabil sürümde topladı. Upstream bu sürüm için de yalnızca kısa bir açıklama yayımladı ve ayrıntılı resmî notları v0.24.0 ile birlikte vereceğini söylüyor. Bu yüzden aşağıdaki özet, upstream'in kısa açıklamasına ve commit başlıklarına dayanıyor; bazı maddelerin ayrıntısı v0.24.0 notlarında netleşecek. Bu sürümde değişikliklerin çoğu gateway, eklentiler ve dosya araçları üzerinde yoğunlaşıyor.

### Öne çıkanlar

- **Boşta kalan sohbetler arka planda sıkıştırılıyor.** Gateway, bir süredir kullanılmayan sohbetleri artık her kanalda ve her bağlantı yolunda (route) arka planda sıkıştırıyor (compaction). Boşta geçen süre de artık sohbet geçmişine bakılarak ölçülüyor. Böylece uzun sohbetlerin bağlamı kendiliğinden toparlanıyor.
- **`read_file` daha becerikli hâle geldi.** Araç, negatif bir offset verildiğinde dosyanın sonunu okuyabiliyor (tail). Bir klasör verildiğinde de içindekileri boyutlarıyla birlikte listeliyor. `execute_code` hücrelerine ise doğrudan ayrıştırılabilir sonuçlar veriyor. Bir log dosyasının son satırlarına bakmak artık tek adımda yapılabiliyor.
- **`search_files` aramanın eksiksiz olup olmadığını söylüyor.** Bir içerik araması bütün sonucu verdiğinde (gizli dosyalar dahil) araç bunu açıkça belirtiyor. Hangi aramanın yapıldığını da anlatıyor. Bu sayede model aynı aramayı gereksiz yere tekrarlamıyor.
- **Varsayılan eklentiler için süresi sınırlı bir ön kontrol geldi.** Desktop, Docker ve CLI, yerel gateway başlamadan önce varsayılan eklentiler için süresi sınırlı bir ön kontrol (preflight) çalıştırıyor; Desktop'ta bu süre 120 saniye. Commit notlarına göre bu kontrol, ağ yokken ve önbellek eskiyken açılışı engellemiyor (offline stale-cache fail-open). Başarısız bir varsayılan eklenti kurulumu da her bekleme süresinde (backoff) yalnızca bir kez deneniyor. Bu davranış internetsiz kurulumlar için önem taşıyor.
- **Profil yeniden adlandırıldığında eklentiler doğru profilde kalıyor.** Upstream, bir profil yeniden adlandırıldığında, taşındığında ya da silindiğinde eklenti işlerinin doğru profile bağlı kalması için uzun bir düzeltme serisi yaptı. Birden fazla profille çalışan kullanıcılar bu düzeltmelerden doğrudan yararlanıyor.
- **Gateway yeniden başlatmaları ve platform değişiklikleri daha sağlam çalışıyor.** Ayar değiştiğinde tek bir platform adaptörü, gateway'in tamamı yeniden başlatılmadan canlı olarak başlatılabiliyor ya da durdurulabiliyor. Başarısız bir `/restart` artık sonraki yeniden başlatmaları engellemiyor. Tamamlanmayan bir durdurma işlemi de kapanma bekçisini (shutdown watchdog) devre dışı bırakmıyor. Eklentisi eksik olan bir platform ise gateway'in açılmasını geciktirmiyor.
- **Eklentiler için yeni API yüzeyleri açıldı.** Eklentiler artık çalışan turu Hermes'in mi başlattığını ve oturumun nasıl oluşturulduğunu (alt ajan ya da fork) okuyabiliyor. Cron üzerinden adı verilmiş bir işi zamanlayabiliyor ve gateway'in sessizlik yardımcılarını kullanabiliyor. Eklentilerin OAuth kayıtları da yönlendirme adresini (redirect URI) sabitleyebiliyor.
- **Solstice sağlayıcısı yenilendi.** Solstice, çıkarım için durumsuz (stateless) Interactions API'ye taşındı. Model listesi daraltıldı ve her model için ayrı düşünme seviyeleri gönderiliyor.
- **CLI ve TUI, OSC 7577 protokolünü destekliyor.** CLI ve TUI artık OSC 7577 program sürdürme (resume) protokolünü tanıyor. Upstream bu özelliğin ayrıntısını v0.24.0 notlarına bıraktı.
- **Prompt cache daha verimli kullanılıyor.** Bir isteğin prompt'u artık cevap üretilirken de sıcak tutuluyor. Başarısız bir keep-alive çağrısı da önbelleğe dokunmuş sayılmıyor. Bu değişiklikler uzun cevaplarda önbelleğin soğumasını önlemeyi amaçlıyor.
- **Eklenti kataloğu büyüdü.** Kataloğa onlarca yeni topluluk eklentisi eklendi. Bunlar arasında yerel Dash ve Zeal dokümantasyon setlerinde ağ olmadan arama yapan `offline-docsets`, Calibre e-kitap kütüphanesini salt okunur tarayan `calibre-library`, `vaultwarden-secret-source` ve `linux-notify` yer alıyor.

### Küçük düzeltmeler ve iyileştirmeler

- **Windows:** Paket yöneticisi, kopyalama, silme, önbellek ve kurtarma yollarını Windows'ta uzun yol biçimiyle yazıyor. uv indirmesi yavaş bir bağlantıda zaman aşımına düşerse Hermes yol gösteren bir ipucu veriyor. İndirme eşzamanlılığı ve yeniden deneme ayarları da artık korunuyor.
- **Dashboard:** `hermes dashboard password`, çok satırlı değerler içeren bir `.env` dosyasında atamaları bütün olarak siliyor. UTF-8 olmayan bir `.env` dosyası, `config.yaml` yazılmadan önce reddediliyor. Başka bir host'ta başlatılan oturum açma işlemi yapılandırılmış genel adreste tamamlanıyor.
- **hermes doctor:** PATH satırlarını değerlendiren mantık bir dizi düzeltme aldı. Komut artık tek bir komut için PATH ayarlayan satırları ya da `PYTHONPATH=` satırlarını yanlışlıkla PATH ayarı saymıyor.
- **Oturum arama:** `session_search` artık sıfır sonuç ya da kendi aramalarının yankısı yerine gerçek geçmişi döndürüyor. Tarihe göre sıralama da düzeltildi.
- **Kullanım limitleri:** Dolan bir plan penceresi her yüzeyde hız sınırı olarak gösteriliyor. Claude plan penceresi dolduğunda Hermes ilk 429 hatasında başka bir kimlik bilgisine geçiyor.
- **Profiller:** Dışa aktarılan bir profildeki bağlantılar göreli olarak yazılıyor, böylece arşiv başka bir makinede içe aktarılabiliyor. İçe aktarılan profilin `.env` dosyası yalnızca sahibine açık oluyor.
- **CLI:** Oturum ve eklenti seçicilerinde ok tuşları yeniden çalışıyor.
- **Paket içeriği:** WhatsApp köprüsü artık mühürlü pakete (sealed payload) dahil ediliyor.
- **Docker:** İmaj yükseltmesi artık imajın kendi eklerini yeniden kurarak veri hacmini doldurmuyor.

## Hermes v0.23.4 — 24 Kasım 2026

**Kısaca:** v0.23.4 bir yama sürümü. Upstream, v0.23.3'ten bu yana birleşen yaklaşık 229 PR'ı (1.122 commit, 1.316 dosya) tek bir stabil sürümde topladı. Upstream bu sürüm için yalnızca kısa bir açıklama yayımladı ve ayrıntılı resmî notları v0.24.0 ile birlikte vereceğini söylüyor. Bu yüzden aşağıdaki özet, upstream'in kısa açıklamasına ve commit başlıklarına dayanıyor; bazı maddelerin ayrıntısı v0.24.0 notlarında netleşecek.

### Öne çıkanlar

- **Gemini 4 modelleri geldi.** Gemini 4 Hydrogen, Neon ve Carbon modelleri Nous Portal, OpenRouter ve Vertex üzerinden seçilebiliyor. Gemini 4 Neon için ayrıca çok yüksek bir düşünme seviyesi (xhigh) eklendi.
- **Eski backend'i gateway'e taşımak kolaylaştı.** Yeni `hermes gateway migrate --backends` komutu, eski serve ya da dashboard backend'ini gateway'e taşıyor. Komut önce bir plan ve ön kontrol çıkarıyor, `--dry-run` ile deneme yapmanıza izin veriyor, sorun çıkarsa geri almayı (rollback) destekliyor. Dashboard'un System sayfasına da bu taşıma için bir kart eklendi. `hermes update` güncellemeden sonra hâlâ eski bir backend çalışıyorsa bunu adıyla bildiriyor.
- **Eklenti ayarları terminalden düzenlenebiliyor.** `hermes plugins config` komutu bir eklentinin ayarlarını doğrudan terminalden değiştirmenizi sağlıyor. Terminalden bir eklenti kurduğunuzda Hermes yeni eklentinin ayarlarını listeliyor ve düzenlemeyi öneriyor.
- **Desktop'ta sandbox izinleri onay kartıyla soruluyor.** Bir sandbox bir klasöre ya da bir siteye erişmek istediğinde Desktop uygulaması bunu bir onay kartıyla size soruyor.
- **Desktop daha akıcı çalışıyor.** Upstream, akan (streaming) cevapların ve sohbet geçmişinin (transcript) çizimi üzerinde uzun bir performans çalışması yaptı. Uzun cevaplar artık her parçada mesajın tamamını yeniden işlemiyor, bu da arayüzü hafifletiyor. Profil değiştirme yavaş sürdüğünde artık kademeli bir gösterge çıkıyor ve başarısız olursa tekrar denenebiliyor.
- **Gateway hangi istemcinin konuştuğunu biliyor.** Desktop ve Webapp gibi istemciler gateway'e bağlanırken kendilerini tanıtıyor. Her tur, onu gönderen istemciyle işaretleniyor ve eklentiler bu bilgiyi okuyabiliyor.
- **Dashboard şifresi TTY olmadan ayarlanabiliyor.** `hermes dashboard password` komutu artık etkileşimli bir terminal istemeden giriş şifresini belirleyebiliyor.
- **Skill açıklama uzunluğu ayarlanabiliyor.** `skills.index_desc_limit` ayarıyla skill dizinindeki açıklamaların uzunluğunu belirleyebiliyorsunuz. Hatalı bir değer girilirse Hermes hata vermek yerine varsayılan 60'a dönüyor.
- **Güvenlik ayarları merkezi yönetimi dikkate alıyor.** Güvenlik ve URL güvenliği ayarları artık yönetilen kapsamdaki (managed scope) yapılandırmadan da okunuyor. Kurumsal ortamda merkezi olarak verilen güvenlik ayarları böylece atlanmıyor.
- **Eklenti kataloğu büyüdü.** Katalog'a çok sayıda yeni topluluk eklentisi eklendi; bunlar arasında birkaç yeni memory sağlayıcısı da bulunuyor.

### Küçük düzeltmeler ve iyileştirmeler

- **Windows:** Dashboard ve gateway, `wmic` olmayan Windows sistemlerinde de backend'i bulabiliyor. Elle başlatılmış bir backend yeniden başlatıldığında kendi çalışma klasöründe açılıyor. Farklı büyük-küçük harfle yazılmış bir `.env` dosyası artık sessizce kullanılmıyor, açıkça reddediliyor. Başarısız bir profil içe aktarma işlemi geride dosya bırakmıyor.
- **Vault (kayıtlı giriş bilgileri):** Şifre ve giriş bilgisi doldurma akışı çok sayıda güvenlik düzeltmesi aldı. Şifre ve kart bilgileri artık tuş vuruşu olarak gönderilmiyor ve her doldurma işlemi doğrulanmış sayfa oturumuna bağlanıyor. Parantez içinde ülke kodu olan telefon numaraları da doğru kaydediliyor.
- **Kanban:** Modeli belirtilmemiş kartlar, yerel ya da kendi sunucunuzda çalışan (self-hosted) bir modele gidecekse doğru şekilde erteleniyor. Kartın modeli artık CLI ile aynı mantıkla seçiliyor.
- **Zamanlanmış görevler (cron):** Hazır gelen sabah brifingi, Google kurulumu olmayan kullanıcılarda artık hata vermiyor. Bozuk ya da kod biçiminde yazılmış bir `[SILENT]` işareti artık sohbete düşmüyor.
- **Memory:** Kapalı bir memory sağlayıcısı listelenirken artık yüklenmiyor. Panel, park edilmiş bir sağlayıcının neden yüklenmediğini daha açık anlatıyor.
- **Telegram:** `python-telegram-bot` sonradan kurulduğunda taslak (draft) akışı ilk çalıştırmadan itibaren çalışıyor.
- **Sertifikalar:** Dışa aktarılmış bir `SSL_CERT_FILE` sertifika paketi artık korunuyor; bu, özel sertifika kullanan kurumsal ağlarda işe yarıyor.
- **Terminal araçları:** Kaydedilen terminal önizlemesi artık çıktının son kısmını da gösteriyor.

## Hermes v0.23.3 — 20 Kasım 2026

**Kısaca:** v0.23.3 bir yama sürümü. Upstream, v0.23.2'den bu yana birleşen yaklaşık 370 PR'ı (1.657 merge olmayan commit, 3.948 dosya, +222.379 / −96.154; 60 kapatılan issue) tek bir stabil sürümde topladı. Bu etiket GitHub sürümü (CLI ve kurulum paketleri), Microsoft Store uygulaması, Docker ve Hermes Cloud için yayımlandı. Bu penceredeki ayrıntılı resmî notları v0.24.0 ile birlikte yayımlayacağını söylüyor (v0.23.0'dan itibaren her şeyi kapsayacak); bu yüzden aşağıdaki özet yalnızca upstream'in bu sürüm için yazdığı kısa açıklamaya dayanıyor.

Upstream, resmî Desktop kurulum paketinin (`.exe` / `.dmg`) bu sürümde değişmediğini, bir sonraki paketli sürümle güncelleneceğini yazıyor. Bu airgap paketi ise v0.23.3 kaynağından factory ile derlendi; paketteki `hermes.exe` v0.23.3 bildirdi.

### Öne çıkanlar

- **Prompt-cache yaşam döngüsü denetleyicisi.** Tek bir denetleyici prompt-cache'i yönetiyor: uzun araç çalıştırmaları boyunca cache'i sıcak tutuyor, boşta kalan sohbetleri 1 saatlik cache süresi dolmadan sıkıştırıyor, Nous Portal'da tam 1 saatlik yaşam döngüsünü kullanıyor. `prompt_caching.cache_ttl` ayarının varsayılanı artık `auto`.
- **Sıkıştırmada araç sonuçları arşivleniyor.** Sohbet sıkıştırılırken atılan araç sonuçları artık arşivleniyor.
- **Proaktif temizlik varsayılan olarak açık.** Eski araç sonuçlarını proaktif olarak budayan özellik artık varsayılan olarak açık geliyor.
- **İlk kurulum tek soruya indi.** CLI'nin ilk çalıştırma kurulumu tek soruyla tamamlanıyor ve ücretsiz katman da seçenekler arasında.
- **Yeni modeller.** GPT-6.2 Astra ve Sol (Pro sürümleri dahil) OpenRouter ve Nous Portal üzerinden destekleniyor.
- **Bot Chat'te yeni şerit.** Bot Chat yazma alanının üstünde "Waiting on teammates" (takım arkadaşları bekleniyor) şeridi var.
- **Linux AppImage.** Ajan yükü, her derleme için sabit bir kopyadan çalıştırılıyor; bu değişiklik Windows airgap paketini etkilemez.
- **Depolama katmanı.** Depolama katmanı bir kalıcılık arayüzünün arkasına ayrıldı; SQLite arka ucu bu arayüzün altında çalışıyor.
- **Eklenti kataloğu.** Eklenti kataloğuna büyük bir yeni giriş grubu eklendi.

### Güvenlik güncellemeleri

- Bağımlılık güvenlik güncellemeleri: `oauthlib`, `opentelemetry` ve `tornado`.

### Güncelleme notu

- Upstream'e göre Microsoft Store uygulaması Store üzerinden, CLI `hermes update` ile, Docker ve Hermes Cloud ise `nousresearch/hermes-agent:stable` (veya `:latest`) ile güncelleniyor. Bu airgap paketinde güncelleme, zip'teki kurulum betikleriyle yapılır.

## Hermes v0.23.2 — 17 Kasım 2026

**Kısaca:** v0.23.2 bir yama sürümü. Upstream, v0.23.1'den bu yana birleşen yaklaşık 1.989 PR'ı (7.918 merge olmayan commit, 5.211 dosya, +239.733 / −22.788; 940 kapatılan issue) tek bir stabil sürümde topladı. Bu etiket GitHub sürümü (CLI ve kurulum paketleri), Microsoft Store uygulaması, Docker ve Hermes Cloud için yayımlandı. Ayrıntılı resmî notları v0.24.0 ile birlikte yayımlayacağını söylüyor; bu yüzden aşağıdaki özet yalnızca upstream'in bu sürüm için yazdığı kısa açıklamaya dayanıyor.

Upstream, resmî Desktop kurulum paketinin (`.exe` / `.dmg`) bu sürümde değişmediğini, bir sonraki paketli sürümle güncelleneceğini yazıyor. Bu airgap paketi ise v0.23.2 kaynağından factory ile derlendi; paketteki `hermes.exe` v0.23.2 bildirdi.

### Öne çıkanlar

- **Kalıcı alt ajanlar.** Gateway yeniden başlasa veya çökse bile dayanan, kendi sohbetlerinde sürdürülebilen alt ajanlar eklendi.
- **Oturum başına bir prompt-cache saati.** Her oturum kendi prompt-cache saatini kullanıyor.
- **Yeni komutlar.** `hermes fallback check` yedek zincirinin hazır olup olmadığını kontrol ediyor; `hermes update --force` gateway'leri boşalmayı beklemeden durduruyor.
- **Telegram ve Discord giriş kodları.** `browser_vault` için tek kullanımlık kodlar Telegram ve Discord'dan girilebiliyor. İsteğe bağlı paylaşılan Telegram DM konuları da eklendi.
- **Model ve API güncellemeleri.** Gemini 3 ve sonrası (Gemini 4 Carbon dahil) için varsayılan olarak Gemini Interactions API kullanılıyor; Claude Mythos 5.2 için fast mode var.
- **Zamanlanmış iş seçenekleri.** Cron işlerinde `wrap_response` ve her çalıştırmada yeni bir thread açma seçenekleri eklendi.
- **Eklenti API'si genişledi.** Yeni API'ler: `ctx.fork_session`, `ctx.redact_text()`, `ctx.register_idle_task`. Modül taşınmalarında güncellemelerin çalışması için uyumluluk katmanları da geldi.
- **Katalog ve macOS paketi.** Eklenti kataloğuna büyük bir yeni giriş grubu eklendi. macOS paketi inceldi ve Chromium'u ilk kullanımda kuruyor; bu değişiklik Windows airgap paketini etkilemez.

### Küçük düzeltmeler ve iyileştirmeler

- **Desktop / özel sağlayıcı:** Ağustos yapımında çıplak `custom` sağlayıcısıyla açılmış sohbetler, güncellemeden sonra yeniden mesaj gönderebiliyor (#156545).
- **Yayın akışı:** Todo veya bellek çağrısının yanında akan bir Desktop ya da TUI yanıtı artık duruyor; Durdur düğmesi açık kalmıyor (#156553).
- **Telegram ve benzeri sohbetler:** Akış ortasında çökünce yinelenen "Recovered reply" görünmüyor; sözcük içinde kalan bir anahtar öneki (`program_id`) zamanında gösteriliyor (#156546).
- **Desktop yazı:** Uygulama açılırken ve son sohbeti sürdürürken yazılanlar kaybolmuyor veya bozulmuyor (#156615, #156642). Yeniden bağlandıktan sonra yanıt bir kez ve eksiksiz, ekler dahil görünüyor (#156611).
- **Webapp:** Bu kurulum Nous Portal'a girişli değilken Hermes Cloud ajanlarını açmak, Webapp girişine yönlendirmek yerine Nous Portal'a girilmesini söylüyor (#156652).
- **CLI:** Başlangıçtaki güncelleme denetimi GitHub'u beklerken CLI'dan çıkınca `git` süreç olarak açık kalmıyor (#156616).

## Hermes v0.23.1 — 10 Kasım 2026

**Kısaca:** v0.23.1 bir yama sürümü. Upstream, v0.23.0'dan bu yana birleşen yaklaşık 618 PR'ı (2.578 commit, 2.781 dosya) tek bir stabil sürümde topladı. Ayrıntılı resmî notları v0.24.0 ile birlikte yayımlayacağını söylüyor; bu yüzden aşağıdaki özet upstream'in bu sürüm için yazdığı kısa açıklamaya ve birleşen PR başlıklarına dayanıyor.

### Öne çıkanlar

- **Eklenti kataloğu yeniden okunabiliyor.** 9 Kasım'dan beri yayımlanan `plugin-catalog.json` 2 MiB sınırını aştığı için istemciler sessizce paketle gelen eski kataloğa düşüyordu; sınır 16 MiB'a çıkarıldı (#151860). İnternetsiz kurulumda canlı katalog zaten erişilemediği için bu düzeltmenin intranette doğrudan etkisi sınırlıdır.
- **Esc ile geri sarma.** TUI ve klasik CLI'da Esc ile önceki mesaja dönülüyor; eski geri sarma (rewind) liste seçicisinin yerini alıyor.
- **Grup sohbetleri Desktop olmadan da çalışıyor.** Group Chats artık Desktop açık olmadan bir gateway üzerinde yürüyebiliyor ve başka bilgisayarlardaki botları odaya alabiliyor.
- **Kayıtlı gateway bağlantıları ortak.** Desktop ve Webapp aynı kayıtlı gateway bağlantılarını paylaşıyor; silinen bir bağlantı yeniden başlatmadan sonra geri gelmiyor. Webapp'te kayıtlı SSH terminalleri SSH üzerinden açılıyor ve bağlantılar test edilebiliyor.
- **Uygulama içi tarayıcıda gerçek profil.** Uygulama içi tarayıcı gerçek tarayıcı profilinizle oturum açabiliyor ve kayıtlı girişleri adres çubuğundan doldurabiliyor.
- **Yeni komutlar.** Yerel istemciler için `hermes gateway attach`, ayrıca `hermes clipboard image --json`.
- **Eklenti API'si genişledi.** Oturuma özel ortam değerleri, eklenti JSON-RPC yöntemleri ve olayları, `llm.oneshot` yardımcı görevleri, sıkıştırmada değişmeyen `conversation_id`, gateway'de `on_session_open` ve `post_curator_run` kancaları.
- **Yeni model ve katalog girişleri.** Model listesine Claude Fable 5.2 eklendi; eklenti kataloğuna çok sayıda yeni topluluk eklentisi girdi.

### Küçük düzeltmeler ve iyileştirmeler

- **Performans:** Transcript ve handoff okumaları hızlandı; tek seferlik çalıştırmalar otomatik oturum başlığı çağrısını atlıyor.
- **Onaylar:** Slash onayları ve netleştirme soruları yalnızca isteyen kişiden yanıt kabul ediyor; `approvers: []` gerçek göndereni bağlıyor.
- **Oturumlar ve profiller:** Yeniden adlandırılan profillerin yerel ve API sohbetleri devam ettirilebiliyor; taşınan profil deposu oturumlarını koruyor.
- **Araçlar:** Hiç yanıt vermeyen bir `check_fn` gateway'in ilk turunu artık kilitlemiyor; `type` adlı araç şeması anahtarı isteği çökertmiyor.
- **Güncelleme:** Bırakılan paketlerin klasörleri temizleniyor; başlangıç dosyası eksik hedefe güncelleme reddediliyor; gateway başlatma dosyaları önce yeniden yazılıyor.
- **Güvenlik/günlük:** Proxy adresleri kimlik bilgileri olmadan günlüğe yazılıyor; yabancı Portal JWT'si 503 yerine 401 döndürüyor.
- **Ses:** Yerel konuşma tanıma için PyAV 18.1.0 ve faster-whisper 1.2.1 sabitlendi (PyAV 19 hatası).
- **Telegram:** Konular, albümler, yeniden bağlanma, biçimlendirme ve düğme yanıtlarında çok sayıda düzeltme.
- **Desktop:** Yolunda `#` geçen medya dosyaları tanınıyor; `/model X --provider Y` doğru model değişikliğinden geçiyor; grup sohbetinde Yanıtla imleci mesaj kutusuna koyuyor.

## Hermes v0.23.0 — 6 Kasım 2026

## Hermes Agent v0.22.7 → v0.23.0: bu sürümde neler var?

_Upstream yayın tarihi: 5 Kasım 2026 · karşılaştırma: önceki airgap paketi v0.22.7_

**Kısaca:** v0.23.0 "The Hearth Release". Upstream, v0.22.1–v0.22.7 yamalarını da toplayıp belgeledi. Odak: tek gateway etrafında toplanan Desktop/Webapp deneyimi, grup sohbetleri, eklenti ve harcama kontrolleri, daha hafif uzun ömürlü çalıştırma.

### Öne çıkanlar

- **Desktop artık tarayıcı sekmesinde.** Gateway kendi Webapp'ini sunuyor; aynı sohbetler, Group Chats, eklentiler ve ayarlar ağınızdaki veya girişli bir public URL'deki herhangi bir tarayıcıda açılıyor (`webapp.enabled` / Web Access; varsayılan kapalı).
- **Her konuşmanın sahibi tek gateway.** CLI, TUI, Desktop, editörler, botlar ve cron artık aynı oturumu paylaşıyor; çift yazma / kayıp mesaj riski azalıyor.
- **Terminalde görüntü.** Yapıştırılan veya araçların aldığı ekran görüntüleri CLI/TUI içinde çiziliyor (kitty, Ghostty, iTerm2, WezTerm, Konsole vb.).
- **Konuşmayı geri sarma.** Esc×2 veya `/rewind` ile önceki mesaja dönüp düzenleyip yeniden gönderebiliyor veya o noktadan yeni oturum çatallayabiliyorsunuz.
- **Birden fazla makine tek Desktop penceresinde.** Yerel ve SSH/uzaktan gateway'ler aynı anda bağlı kalıyor; Group Chat farklı makinelerdeki botları karıştırabiliyor.
- **Kendi kendine yürüyen Group Chats.** Lider / otomatik yönlendirme, cron'un odaya yazması, oda amacı ve ortak notlar, botların birbirini sonsuz ping'lemesi engeli.
- **Eklentiler kendini güncelliyor.** `hermes plugins update`, isteğe bağlı Auto-update; katalog ~600'den 1050+ girişi; Verified katmanı.
- **Ücretli araçlarda fiyat ve harcama limiti.** Onay isteminde çağrı fiyatı ve sohbet toplamı görünüyor; limit aşımında (YOLO dahil) soruyor.
- **Yeni resmi eklentiler, daha ince çekirdek.** Meshy, ElevenLabs Music/SFX, X Chat, REA, bubblewrap; Camofox / mcp-serve / Singularity çekirdekten eklentiye taşındı.
- **Delegation eklentiyle seçiliyor.** Varsayılan veya `advanced-delegation` (`/delegation`).
- **Daha hafif ve hızlı.** Cron prompt cache, tek seferlik çağrılarda ~1570 token azalma, uzun yaşayan gateway'lerde kapalı oturum belleğinin bırakılması.
- **Tanıtım videosu pakette.** Nous Research'ün v0.23.0 Hearth tanıtım videosu zip içinde: `docs/video/NousResearch-hermes-v0.23.0.mp4` (~17 MB, 1080p, ~107 sn). Kaynak: https://x.com/NousResearch/status/2118479744979079669 — yanında `docs/video/KAYNAK.txt`.

### İndirme ve kurulum

- **Paket:** `HermesAirgapBundle_v0.23.0_Win10_Desktop.zip` (Windows 10 x64, internetsiz kurulum). İndirme: https://github.com/PashaBuilds/hermes-win10-airgap/releases/tag/hermes-v0.23.0
- **Bütünlük:** Zip'in yanındaki `.sha256` dosyasıyla aktarımdan sonra SHA256 değerini kontrol edebilirsiniz.
- **Kurulum:** Zip'i `C:\H4Transfer` altına açın, klasörde önce `InstallOrUpdateHermesAirgapped.bat Pilot`, ardından `InstallOrUpdateHermesAirgapped.bat Auto CleanVenv`.
- Upstream: https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0
- Karşılaştırma: https://github.com/NousResearch/hermes-agent/compare/v0.22.7...v0.23.0

## Hermes v0.22.7 — 4 Kasım 2026

**Kısaca:** v0.22.7 bir yama sürümü. Upstream, v0.22.6'dan bu yana birleşen yaklaşık 174 PR'ı (581 commit, 554 dosya) tek bir stabil sürümde topladı. Ayrıntılı resmî notları v0.23.0 ile birlikte yayımlayacağını söylüyor; bu yüzden aşağıdaki özet upstream'in bu sürüm için yazdığı kısa açıklamaya ve commit listesine dayanıyor.

### Öne çıkanlar

- **Grup sohbetlerinde lider yönlendirmesi geldi.** Desktop Group Chats'te isteğe bağlı lead routing açılabiliyor; odanın başlığında Lead rozeti görünüyor.
- **Zamanlanmış işler grup sohbetine yazabiliyor.** Cron işleri artık Group Chats odalarına mesaj gönderebiliyor.
- **Oda amacı ve ortak notlar eklendi.** Grup odalarına amaç (purpose) ve paylaşılan notlar konabiliyor.
- **Grup odası düzeni sadeleşti.** Üyeler tek sohbet sütununda toplanıyor; her üyenin anlık durumu görünüyor.
- **Sabitlenmiş Kanban panoları sekme oldu.** Sık kullandığınız Kanban panolarını hızlı geçiş sekmeleri olarak sabitleyebiliyorsunuz.
- **Diyagramlar Pele üzerinden çiziliyor.** Mermaid diyagramları ve `$$TeX$$` etiketleri Pele ile işleniyor; TeX etiketleri KaTeX ile diziliyor.
- **Güncelleme hatası daha okunaklı.** Desktop'taki güncelleme hata kutusu, başarısız güncellemenin çıktısını ve bir rapor bağlantısını gösteriyor.
- **Web Access ilerlemeyi gösteriyor.** Start adımında hangi aşamada olduğunuz ve çalışan bir saat görünüyor.
- **Team Gateway'de Telegram bağlanabiliyor.** Telegram, paylaşılan bota bir hesap bağlanarak Team Gateway üzerinde kurulabiliyor.
- **Slack konu sessizliği seçeneği geldi.** İsteğe bağlı `thread_followup_silence` ayarı, hitap edilmeyen konu (thread) yanıtlarını sessize alıyor.
- **Daybreak anahtarı eklendi.** Katalogdaki ChatGPT abonelik modelleri için Daybreak anahtarı açılabiliyor; yalnızca sahibin yerel yüzeylerinde çalışıyor.
- **Eklenti kataloğu genişledi.** Kataloğa yeni topluluk eklentileri eklendi.

### Küçük düzeltmeler ve iyileştirmeler

- **Dashboard güvenliği:** CORS ve WebSocket yükseltmeleri yalnızca belgelenmiş loopback origin'lere güveniyor; sabit geliştirme portlarına güven kaldırıldı.
- **MCP:** stdio çocuk süreçleri, etkin profilin `HERMES_HOME` değerini alıyor; aynı adlı sunucu her profilde ayrı çocuk olarak açılıyor.
- **Relay:** Geçici bir connector arızasından sonra bağlantı yeniden toparlanıyor; kayıp medya onayları belirsiz olarak işaretleniyor.
- **Kurulum:** Edge TTS için ses seçimi sunuluyor; mevcut Edge sesleri korunuyor.
- **Profiller:** Zorla kurulumda profil dizinleri korunuyor.
- **Araç tanımları:** Canlı oturumdaki `tools[]` listesi, bir `check_fn` geri döndüğünde donuk kalıyor.
- **Claude:** Claude Mythos ailesi zorunlu düşünme (mandatory-thinking) olarak işleniyor.
- **Onay kuralları:** Onaylanmış bir kural artık kimlik bilgisi yüklemesini gizlemiyor; varyasyon seçicileri daha doğru taranıyor.
- **Quick Entry:** Eski gateway sürümleriyle Quick Entry çalışmaya devam ediyor.
- **Oturum:** Browse keşfi için varsayılan on oturum sınırı ayrı tutuluyor.

## Hermes v0.22.6 — 3 Kasım 2026

**Kısaca:** v0.22.6 bir yama sürümü. Upstream, v0.22.5'ten bu yana birleşen yaklaşık 776 PR'ı (3.448 commit, 4.316 dosya) tek bir stabil sürümde topladı. Ayrıntılı resmî notları v0.23.0 ile birlikte yayımlayacağını söylüyor; bu yüzden aşağıdaki özet upstream'in bu sürüm için yazdığı kısa açıklamaya ve commit listesine dayanıyor.

### Öne çıkanlar

- **Webapp geldi.** Hermes'i artık tarayıcıdan da kullanabiliyorsunuz; Webapp, gateway'in kendi portundan sunuluyor (`hermes webapp`). Desktop'taki yeni Web Access ayar ekranı, Webapp'i yerel ağınızda ya da Nous girişiyle korunan kendi adresinizde açmanızı sağlıyor. Desktop eklentileri de tarayıcı sekmesinde çalışıyor.
- **Model sabitlemesi geçmişi silmeden kaldırılabiliyor.** `/model reset` komutu, bir sohbete sabitlenmiş modeli sohbet geçmişini kaybetmeden temizliyor.
- **Skill'ler kilitlenebiliyor.** Bir skill'i ajanın kendi kendine değiştirmesine karşı kilitleyebiliyorsunuz; bunu Desktop'taki Capabilities ekranından yapabiliyorsunuz.
- **Zamanlanmış işler (cron) daha kontrollü çalışıyor.** `hermes cron cancel` ile çalışan bir işi durdurabiliyorsunuz. Her iş için kaçırılan çalıştırmalarda ne yapılacağını seçebiliyorsunuz; Desktop'taki cron düzenleyicisine de bir Durdur düğmesi eklendi.
- **Sohbet sıkıştırma önceden hazırlanabiliyor.** İsteğe bağlı `compression.prepare_ahead` ayarı, sıkıştırmayı gerektiği anda değil önceden hazırlıyor.
- **Alt ajan (delegation) seçimleri hatırlanıyor.** `/delegation` ile yaptığınız seçimler bir sonraki oturuma taşınıyor.
- **Güvenlik tarafında yeni seçenekler var.** Vault anahtarını isteğe bağlı olarak işletim sisteminin anahtar zincirinde (keychain) saklayabiliyorsunuz. Yeni `pre_llm_call` hook'u, bir isteği model çağrılmadan önce durdurabiliyor. Eklenti kataloğundaki `requires_hermes` şartı artık kurulumda ve güncellemede gerçekten denetleniyor.
- **Desktop uygulamasında kullanım kolaylıkları geldi.** Grup sohbetlerini yeniden adlandırabiliyor, dağıtabiliyor, içlerinde kişileri anabiliyor ve ek yapıştırabiliyorsunuz. Her profil, içinde sohbet olmasa bile kenar çubuğunda ayrı bir bölüm olarak görünüyor.
- **Geçiş ve entegrasyonlar genişledi.** `hermes migrate` ve kurulum, Grok Bot ve OpenBot kullanıcılarını Hermes'e taşıyabiliyor. `text_to_speech` aracında ajan ElevenLabs seslerini kendisi seçebiliyor. Telegram video notları ve Slack konu (thread) bağlamındaki emoji tepkileri destekleniyor. Paket yöneticisi yarıda kalan indirmeleri kaldığı yerden sürdürüyor.

### Küçük düzeltmeler ve iyileştirmeler

- **Desktop ekleri:** Native Desktop'ta her boyuttan dosya yeniden eklenebiliyor.
- **Windows:** Hermes kapanırken tarayıcı yardımcı süreçlerini (harness daemon) yeniden düzgün kapatıyor.
- **Bildirimler:** Uygulama arka plandayken gelen bildirimde görev çubuğundaki simge yanıp sönüyor.
- **Hata kartları:** Desktop'taki hata kartları önem derecesini, tek bir önerilen eylemi ve kopyalanabilir ayrıntıları gösteriyor.
- **Desktop terminali:** Her terminal sekmesi, açıldığı gateway'e bağlı kalıyor.
- **Eklenti kataloğu:** Kataloğa çok sayıda yeni topluluk eklentisi ve tema eklendi.

## Hermes v0.22.5 — 26 Ekim 2026

**Kısaca:** v0.22.5 bir yama sürümü. Upstream, v0.22.4'ten bu yana birleşen yaklaşık 81 PR'ı (231 commit, 804 dosya) tek bir stabil sürümde topladı. Ayrıntılı resmî notları v0.23.0 ile birlikte yayımlayacağını söylüyor; bu yüzden aşağıdaki özet upstream'in bu sürüm için yazdığı kısa açıklamaya ve commit listesine dayanıyor.

### Öne çıkanlar

- **Nous ile oturum açma yenilendi.** Her Nous girişi artık sade cihaz girişiyle (device login) yapılıyor. Ücretsiz misafir oturumu, giriş yaptıktan sonra hesabınıza devrediliyor ve giriş sonucu kimin oturum açtığını gösteriyor. Connector'lar da sayfa açılır açılmaz misafir oturumu başlatmak yerine giriş yapmayı öneriyor.
- **Alt ajanlar (delegation) farklı arka uçlara yönlendirilebiliyor.** Alt ajanların hangi modelde ya da hangi profilde çalışacağını bir model eşlemesi veya profil kuralıyla belirleyebiliyorsunuz; bu ayar oturum bazında değiştirilebiliyor. Desktop'a bunun için mod seçimi, model ve profil rotalarını içeren bir ayar ekranı geldi. Eklenti kataloğuna da resmî `advanced-delegation` eklentisi eklendi.
- **Zaman pencereli planlar destekleniyor.** Kullanım hakkı belirli zaman pencerelerinde yenilenen planlar için plan göstergesi ve limit kartları eklendi. Limit dolduğunda model değiştirerek işe devam etme akışı da geldi.
- **`hermes update` daha temkinli çalışıyor.** Güncelleyici, kendi reddettiği bir stabil sürümü artık önermiyor, bekletiyor. Windows'ta Python sürümü yeniden sabitlendiğinde (repin) `hermes update` artık eski başlatıcıda takılı kalmıyor. `.git` klasörü bozulmuş kurulumlarda duraklatılmış gateway'ler güncellemeden sonra yeniden çalışıyor.
- **Bazı özellikler çekirdekten eklentilere taşındı.** `hermes mcp serve` (Hermes'i MCP sunucusu olarak çalıştırma), Singularity terminal arka ucu, `hermes import-agent` ve OpenClaw'dan geçiş artık çekirdekte yer almıyor; ayrı eklentiler (`mcp-serve`, `singularity`, `agent-importers`) olarak geliyor. Kurulum sırasında makinede başka bir ajan bulunursa Hermes içe aktarma eklentisini öneriyor.
- **Desktop uygulamasında kullanım kolaylıkları geldi.** Sohbetleri kenar çubuğunda sürükleyerek sabitleyebiliyor ya da sabitlemeyi kaldırabiliyorsunuz. Eklentiler tek tıkla kuruluyor ve kurulum penceresinde seviye (tier) rozetleri görünüyor. Uygulama Electron 44'e yükseltildi; uygulama sesleri için kapatma seçeneği ve sessiz bildirim desteği de eklendi.
- **Eklenti komutları sizden seçim isteyebiliyor.** Eklentilerin slash komutları artık kullanıcıya seçenek sunup birini seçmesini isteyebiliyor.
- **Güvenlik güncellemeleri yapıldı.** Pillow 13'e geçildi. certifi, aiohttp, oauthlib, simple-git, vite ve başka birçok bağımlılık bilinen güvenlik açıkları nedeniyle güncellendi.

### Küçük düzeltmeler ve iyileştirmeler

- **Sohbet:** Çalışma klasörü silinmiş bir sohbet artık "model request failed" yerine klasörün bulunamadığını açıkça söylüyor; `/compress` ve `/btw` de eksik klasörün adını veriyor.
- **Claude:** Claude DirectSDK ile gelen uzun cevaplar artık takılma zamanlayıcısı (stall timer) yüzünden yarıda kesilmiyor.
- **Desktop grup sohbetleri:** Hangi botun o an çalıştığı yeniden görünüyor.
- **Yeni kurulum:** Temiz bir kurulumda karşılama akışı ve ücretsiz deneme yeniden çalışıyor.
- **MCP:** Deneysel olarak webhook tabanlı bir MCP olay (events) istemcisi eklendi. Hermes, MCP bağlantısında kendini gerçek sürüm numarasıyla tanıtıyor.
- **Seslendirme:** Edge TTS'te görülen 403 hatası, edge-tts 7.3.1 sürümüne geçilerek giderildi.
- **Hız sınırı:** Hız sınırına takılıp yeniden denenen bir çağrı artık "aynı çağrı tekrarlandı" uyarısına yol açmıyor.
- **Dashboard:** Araç seti, kanal ve terminal arka ucu seçimleri artık hedef profilin kendi ayarlarına göre doğrulanıyor.
<!-- airgap-changelog:end -->

<!-- factory-changelog:start -->
## Factory ve kurulum asistanı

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
