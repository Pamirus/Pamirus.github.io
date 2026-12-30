<!--
Bu dosyayı düzenleyip kaydet (GitHub'da: Commit changes). https://pamirus.github.io/tr/cv/ sayfası
ve PDF'i birkaç dakika içinde buradan yeniden yazılır.
"### Başlık | sağdaki yazı" satırı bir iş ya da projedir; tamamı *yıldız* içindeki satır küçük gri yazıdır.
İngilizce CV cv-en.md dosyasında: bir değişiklik ikisine de yazılır.
-->

# Pamir Fesçioğlu

Elektrik-elektronik mühendisi. C++, Qt ve QML, Linux. İstanbul.

- pamirfescioglu@gmail.com
- +90 546 465 32 87
- [linkedin.com/in/zekipamir](https://www.linkedin.com/in/zekipamir)
- [github.com/Pamirus](https://github.com/Pamirus)
- [pamirus.github.io](https://pamirus.github.io/tr/)

Dört yıldır C++ ve Qt (Widgets ve QML) ile çalışan bir mühendisim. Çoğunlukla Linux üzerinde, grafik arayüzü olan, çok thread'li ve ağ üzerinden haberleşen masaüstü ve gömülü yazılımlar geliştiriyorum. Biri 40 milyon satırı aşan büyük C++ kod tabanlarında özellik geliştirdim, refactoring yaptım, birim testleri yazdım ve CI otomasyonunda çalıştım. Yüksek lisans derslerim görüntü işleme, derin öğrenme ve sayısal işaret işleme üzerine. İlgi alanlarım otonom platformlar, yer kontrol yazılımları ve faydalı yük kontrolü; Qt ve QML ile yazdığım yer kontrol istasyonu prototipi [mini-gcs](https://github.com/Pamirus/mini-gcs) bu ilgiden doğdu.

## Deneyim

### Elektrik-Elektronik Mühendisi (Yazılım Geliştirme) | Haziran 2024 – devam ediyor

*Antsis Elektronik, Gebze, Kocaeli*

- Saha cihazlarını kontrol eden ve izleyen masaüstü yazılımlarının C++17, Qt 5 ve Qt 6 ile geliştirilmesi ve bakımı: ortak bir kütüphane ve ondan fazla uygulama.
- Qt 5 ile Qt 6'yı yan yana destekleyen kod tabanının qmake'ten CMake'e, iki derleme de aynı çıktıyı verecek biçimde taşınması; derlemelerin ccache ve lld ile kısaltılması; sınıfların PIMPL yapısına geçirilmesi.
- Seri port ve HID üzerinden ikili protokollerle (çerçeveleme, onay, yeniden gönderme) cihaz haberleşmesi; bağlantı kopması ve yeniden bağlanma hatalarının giderilmesi; gerçek donanımın yerine kullanılan bir sanal cihaz; firmware güncelleme akışı.
- Saha verisini sürümler arasında okunabilir tutan sürümlü bir ikili dosya biçimi; checksum testleriyle kilitlendi, gerçek iş verisiyle doğrulandı.
- Hızlı veri akışlarının Qwt ile canlı çizilmesi; yavaş bağlantılarda uzaktan izleme sağlayan WebSocket sunucusunda geri basınç ve zaman aşımı hatalarının giderilmesi; MQTT ve REST ile veri aktarımı.
- ctest ile çalışan Qt Test paketleri; ThreadSanitizer ile bulunan veri yarışları; Gherkin senaryolarıyla yazılmış otomatik uçtan uca arayüz testleri.
- MSYS2 ile Windows kurulum paketleri, Linux .deb paketleri, GitLab'de sürümler ve sürüm notları.

*C++17, Qt 5 ve 6, CMake, qmake, Qwt, HID, UART, SQLite, MQTT, GitLab CI, Docker, MSYS2*

### Yazılım Mühendisi | Ağustos 2022 – Aralık 2023

*ICterra Bilgi ve İletişim Teknolojileri, İstanbul*

- Kurumsal VoIP masa telefonlarının ve kontrol sistemlerinin C++ ve Qt arayüzünün Linux üzerinde geliştirilmesi.
- 40 milyon satırı aşan bir C++ kod tabanında nesne yönelimli tasarım, refactoring ve birim testleri.
- VoIP ve SIP için soket programlamaya dayanan yazılım bileşenleri.
- Jenkins ve FitNesse ile sürekli entegrasyonun yürütülmesi; uluslararası ekiplerle İngilizce çalışma.

*C++11, Qt 4.8, Linux, SIP, Jenkins, Git, FitNesse*

## Projeler

### [mini-gcs](https://github.com/Pamirus/mini-gcs) | Qt 6, QML, C++20

UDP üzerinden haberleşen bir yer kontrol istasyonu prototipi ve ayrı bir İHA simülatörü. Yapay ufuk ve telemetri, harita üzerinde görev planlama, tarama rotası ve geofence, uçuş kaydı ve yeniden oynatma. CRC16, sıra numarası, onay ve yeniden gönderme içeren ikili protokol; %30 paket kaybıyla test edildi. Ağ kendi thread'inde; gerçek UDP üzerinde entegrasyon testi de içeren Qt Test paketleri; GitHub Actions ile CI.

### [pixelforge](https://github.com/Pamirus/pixelforge) | C++20, CMake

Komut satırında çalışan fotoğraf filtreleri; düz C'den C++20'ye, her biri git etiketiyle işaretli aşamalarla (v0-v12) yeniden yazıldı ve her aşama aynı 4K fotoğrafta ölçüldü. Son aşamada, ölçümler ve assembly ile bulunan darboğazlar giderildi ve altı filtre bir önceki sürüme göre 2,4 ile 9,9 kat arasında hızlandı: parlaklık 8 bit aritmetikle 4,5 kat, bulanıklaştırma (yarıçap 2) kayan toplamla 7,8 kat, yatay çevirme NEON komutlarıyla 8,6 kat. Altı thread'li histogramda thread başına sayaçlar 2,9 kat hız kazandırdı, atomik sayaçlar ise işi 33 kata kadar yavaşlattı. Google Benchmark, vektörleştirme raporları ve assembly, GoogleTest, adres, tanımsız davranış ve thread sanitizer'ları; Ubuntu'da GCC, macOS'ta Clang ile CI.

### [mini-job-scheduler](https://github.com/Pamirus/mini-job-scheduler) | C++14, CMake

Konsolda çalışan iş zamanlayıcı: thread güvenli öncelik kuyruğu, işçi thread'ler, PIMPL ve Command deseni.

### [flappy-bird](https://github.com/Pamirus/flappy-bird) | Qt 5 Widgets

QPainter ile çizilen 2D oyun: zamanlayıcıyla yürüyen animasyon ve çarpışma algılama.

## Yetkinlikler

- **Diller:** C++ (C++98'den C++20'ye), C, Java, Python (temel)
- **Qt ve derleme:** Qt 5 ve 6 (Widgets, QML ve Qt Quick, model/view, Qt Test), Qwt, CMake, qmake, ccache, lld
- **Sistem:** Linux (Ubuntu, Debian), POSIX, çok thread'li programlama, soketler, seri port ve HID cihazları, hem Windows hem Linux için yazılım
- **Ağ:** UDP ve TCP, ikili protokol tasarımı (çerçeveleme, CRC, onay ve yeniden gönderme), WebSocket, MQTT, REST, SIP ve VoIP
- **Tasarım:** Nesne yönelimli tasarım, tasarım desenleri ve deyimleri (Command, Observer, PIMPL), veri yapıları ve algoritmalar
- **Test:** Qt Test, GoogleTest, ctest, FitNesse, Gherkin ile uçtan uca testler, ThreadSanitizer, AddressSanitizer, clang-tidy
- **Araçlar:** Git, GitLab CI, GitHub Actions, Jenkins, Gerrit, Docker, MSYS2, .deb paketleme, SQLite, Jira, Confluence, Doxygen, PlantUML
- **Görüntü işleme:** OpenCV, görüntü işleme, örüntü tanıma, makine öğrenmesi (yüksek lisans derslerinde)

## Eğitim

### Yüksek lisans, Elektronik Mühendisliği | 2026 – devam ediyor

*Gebze Teknik Üniversitesi*

**Tamamlanan dersler**

- CSE655 Deep Learning and Applications
- ELEC562 Statistical Signal Processing
- ELEC769 Pattern Recognition
- ELM567 Sayısal İşaret İşleme
- ELM568 Görüntü İşleme
- ELM591 Seminer I
- FBE501 Bilimsel Araştırma Teknikleri ve Yayın Etiği

**2026 güz**

- ELEC642 Machine Learning for Signal Processing
- ELM657 Uygulamalı Bilimlerde İleri C++ Kullanım Biçimleri I
- ELM599 Uzmanlık Alan Dersi

### Lisans, Elektrik-Elektronik Mühendisliği | 2018 – 2022

*Zonguldak Bülent Ecevit Üniversitesi*

## Yabancı dil

İngilizce (ileri, B2 – C1: teknik doküman, uluslararası ekiplerle yazılı ve sözlü çalışma). Ana dilim Türkçe.
