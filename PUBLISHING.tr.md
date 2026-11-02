# Resmî KiCad PCM yayını

Paket kimliği `com.github.mey-26.kicad-layout-clone`.
0.3.6, Windows / KiCad 10.0 IPC test sürümüdür.

## 2 Kasım 2026 tarihinde doğrulanan katalog durumu

0.3.5, resmî [PCM kataloğunda](https://repository.kicad.org/repository.json) yayımlandı.
[0.3.5 metadata başvurusu !694](https://gitlab.com/kicad/addons/metadata/-/merge_requests/694)
26 Ekim 2026 tarihinde birleştirildi. Resmî metadata ve oluşturulan katalogda
0.3.5, 0.3.4, 0.3.3 ve 0.3.2 bulunuyor.

[0.3.6 sürümü](https://github.com/MEY-26/kicad-layout-clone/releases/tag/v0.3.6),
bağlantıları farklı gruplar için açıkça seçilen yalnız yerleşim modunu ekler;
padsiz grafik footprintlerini komponent modelinden çıkarır.

[Yeni 0.3.6 metadata başvurusu !726](https://gitlab.com/kicad/addons/metadata/-/merge_requests/726)
2 Kasım 2026 tarihinde, birleştirilmiş 0.3.5 başvurusundan ayrı olarak gönderildi.
`d21db9b80350eb83829e26d177f7f892c0e72d2f` için
[başvuru doğrulaması](https://gitlab.com/MEY-26/metadata/-/pipelines/3017057925) ve
[fork doğrulama/paketleme](https://gitlab.com/MEY-26/metadata/-/pipelines/3017053039)
başarılı. Başvuru açık, birleştirilebilir ve çakışmasız. Yalnız bu paketin
metadata dosyası değişti; önceki dört sürüm kaydı aynen korundu.
Bakımcı incelemesi ve katalog yenilemesi hâlâ gerekiyor. Kabul edilene kadar
0.3.6 ZIP'ini **Install from File** ile kur.
Yayımlanmış 0.3.5 ve eski sürümlerin paketleri değiştirilmedi.

## Paket ve doğrulama

Depo kökünde `python build_pcm.py` çalıştır. Çıktılar:
`dist/Layout_Clone-0.3.6-pcm.zip`, `dist/SHA256SUMS.txt` ve
`dist/submission/packages/com.github.mey-26.kicad-layout-clone/` altında metadata/ikon.
ZIP metadatası tek sürüm içerir, indirme alanı içermez ve `runtime: ipc` bildirir.
Katalog başvurusunda önceki dört sürüm aynen korunmalıdır.

0.3.6 ZIP SHA-256:
`6b6c9c64235e0bc7f9f64aec8d743f9728a45f685219e25f5f0a257368091c34`.
İndirme boyutu 71.930 bayt, kurulum boyutu 206.010 bayttır.
Yayımlanan paketler değişmez; içerik değişikliği yeni sürüm gerektirir.

## Test kapsamı

76 açık kaynak testi geçti; haricî örneği bulunmayan isteğe bağlı bağımsız KiCad
C++ yüz çevirme kontrolü atlandı. Windows geliştirme kontrollerinde 153 test
geçti, aynı isteğe bağlı kontrol atlandı. Açık depodaki örnekler sentetiktir;
kullanıcı PCB veya şeması bulunmaz.

Varsayılan bağlantı kontrolü, açıkça seçilen yalnız yerleşim modu, tam pad
numaraları, belirsiz parçalar, ağlardan uç dönüşü çıkarılmaması, mod değişiminde
önizlemenin iptali, iki dilde arayüz, pad ağlarının korunması, padsiz yinelenen
grafik referansları ve bağlantısız pad düzeltmesi sınandı. Gerçek reset/boot
grubu salt okunur önizlendi; kullanıcı yerel iş akışının çalıştığını onayladı.
Yeni canlı yerel Undo/Redo testi yapılmadı. Linux/macOS çalışma zamanı doğrulanmadı.
