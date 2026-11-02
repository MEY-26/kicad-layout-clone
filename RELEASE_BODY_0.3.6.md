# Layout Clone 0.3.6

Padless logo, text and graphics-only footprints no longer block board loading
when they share a hidden reference such as `G***`. Duplicate references on
pad-bearing components are still rejected.

Enable **Placement settings → Placement only (skip connectivity matching)** to
copy layouts between similar groups with different connections, such as reset
and boot button groups. Type, value, footprint and exact pad numbers must still
match. Ambiguous parts require a target choice or a reviewed proposal. The
default connectivity matching remains unchanged.

Placement-only mode preserves target pad nets, references and schematic
connections. It does not derive terminal swaps from nets. Changing modes
invalidates the previous preview.

Validation includes Windows isolated adapter/GUI regressions, a read-only
preview on a real reset/boot group and user confirmation of the installed
behavior. No new live native Undo/Redo checks were run. Published 0.3.5 and older
archives remain unchanged.

Download `Layout_Clone-0.3.6-pcm.zip` and use **KiCad Plugin and Content Manager
→ Install from File…**. Close and relaunch the plugin window after updating.
Version 0.3.5 is available in the official catalogue; 0.3.6 catalogue acceptance
and refresh are separate and pending. Windows / KiCad 10.0 / IPC testing release.

## Türkçe

Padsiz logo, metin ve yalnız çizim içeren footprint'lerin `G***` gibi aynı gizli
referansı taşıması artık kartın okunmasını engellemiyor. Padli komponentlerde
yinelenen referans kontrolü korunuyor.

Reset ve boot butonları gibi bağlantıları farklı benzer gruplarda **Yerleşim
ayarları → Yalnız yerleşim (bağlantıları eşleştirme)** seçilebilir. Tür, değer,
kılıf ve tam pad numaraları aynı olmalı. Belirsiz parçalar için hedef seçimi
veya kontrol edilmiş öneri gerekir. Varsayılan bağlantı eşleştirmesi değişmedi.

Bu mod hedef pad ağlarını, referansları ve şema bağlantılarını korur; ağlardan
uç dönüşü çıkarmaz. Mod değişince önceki önizleme geçersiz olur.

Windows'ta izole aktarım/arayüz regresyonları ve gerçek reset/boot grubunda salt
okunur önizleme doğrulandı; kullanıcı kurulu davranışın çalıştığını onayladı.
Yeni canlı yerel Undo/Redo testi yapılmadı. Yayımlanmış 0.3.5 ve eski paketler
değiştirilmedi.

`Layout_Clone-0.3.6-pcm.zip` paketini **Plugin and Content Manager → Install from
File…** ile kur; eklenti penceresini kapatıp yeniden aç. 0.3.5 resmi katalogda
yayımlandı; 0.3.6'nın katalog kabulü ve yenilenmesi ayrı süreç olarak bekleniyor.
Windows / KiCad 10.0 IPC test sürümüdür.
