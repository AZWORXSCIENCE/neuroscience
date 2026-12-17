# Potensial Membran (Membrane Potential)

- **ID Konsep Kanonik:** `neuroscience.fundamentals.membrane-potential`
- **Versi:** `0.1.0` | **Tingkat Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `neuroscience.fundamentals.neuron-structure`, `biology.cell.membrane-transport`

## 1. Tujuan Pembelajaran
1. Menggunakan konvensi tanda voltase fisiologis $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$ dengan potensial ekstraseluler sebagai acuan 0 V.
2. Membedakan gaya gradien konsentrasi kimia dari gaya listrik serta menjelaskan konsep gradien elektrokimia.
3. Menghitung potensial kesetimbangan Nernst dan potensial keadaan tunak Goldman-Hodgkin-Katz (GHK) menggunakan data konsentrasi hipotetis.
4. Menjelaskan mengapa potensial membran istirahat bukan merupakan potensial kesetimbangan satu ion tunggal.
5. Menghubungkan kapasitansi membran dengan depolarisasi, hiperpolarisasi, dan pemisahan muatan mikroskopis.

## 2. Penjelasan Intuitif
Neuron yang sedang "istirahat" sebenarnya bekerja terus-menerus seperti bendungan energi elektrokimia mini. Pompa ion memisahkan konsentrasi natrium (Na+) dan kalium (K+) di sisi dalam dan luar membran, sedangkan kanal bocor selektif membiarkan ion tertentu melintas secara terkendali. Karena lebih banyak kanal K+ yang terbuka saat istirahat, sebagian amat kecil ion K+ berdifusi keluar membawa muatan positif, meninggalkan sisi dalam membran bermuatan lebih negatif (umumnya dalam rentang −40 hingga −90 mV).

## 3. Definisi Istilah Neurosains
- **Potensial membran ($V_m$):** Selisih potensial listrik melintasi membran plasma, didefinisikan secara baku sebagai $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$.
- **Gradien elektrokimia:** Gabungan gaya difusi akibat perbedaan konsentrasi ion dan gaya elektrostatis akibat perbedaan potensial listrik.
- **Potensial kesetimbangan ($E_{\mathrm{ion}}$):** Nilai $V_m$ ketika gaya listrik dan gaya difusi untuk satu jenis ion saling meniadakan sehingga fluks bersihnya nol.
- **Potensial membran istirahat ($V_{\mathrm{rest}}$):** Nilai $V_m$ dasar neuron yang tidak terstimulasi, berupa keadaan tunak nonekuilibrium (*non-equilibrium steady state*).
- **Depolarisasi & Hiperpolarisasi:** **Depolarisasi** menggeser $V_m$ menjadi kurang negatif / lebih positif ($\Delta V_m > 0$, misalnya −70 mV ke −55 mV); **hiperpolarisasi** menggeser $V_m$ menjadi lebih negatif ($\Delta V_m < 0$, misalnya −70 mV ke −80 mV).

## 4. Dasar Biologi Sel
Dwilapis fosfolipid membran plasma sekitar 10^9 kali lebih kedap terhadap ion bermuatan dibanding air dan bertindak sebagai insulator tipis (~5 nm) pembentuk kapasitor biologis (kapasitansi spesifik sekitar 0,9 µF/cm² pada berbagai kelas neuron mamalia, sering dibulatkan 1,0 µF/cm²). Transpor aktif (`biology.cell.membrane-transport`) melalui pompa **Na+/K+-ATPase** menggunakan ATP untuk memompa 3 Na+ keluar dan 2 K+ masuk, menjaga gradien konsentrasi yang dimanfaatkan oleh **kanal ion** selektif.

## 5. Struktur dan Fungsi Neuron dalam Konteks Potensial Membran
Distribusi kanal ion yang berbeda-beda di membran dendrit, soma, segmen awal akson (AIS), dan nodus Ranvier menentukan bagaimana perubahan potensial membran dimulai dan dirambatkan ke seluruh neuron.

## 6. Penjelasan Mekanisme Biologis
Potensial istirahat neuron hidup tidak sama dengan $E_{\mathrm{K}}$ (−89,06 mV pada contoh hipotetis) karena membran istirahat juga memiliki permeabilitas kecil terhadap Na+ (yang cenderung masuk ke sel) dan Cl-. Akibatnya $V_{\mathrm{rest}}$ berada di antara $E_{\mathrm{K}}$ dan $E_{\mathrm{Na}}$ (sekitar −67,33 mV pada contoh GHK di bawah). Karena $V_{\mathrm{rest}} \neq E_{\mathrm{K}}$ dan $V_{\mathrm{rest}} \neq E_{\mathrm{Na}}$, terjadi kebocoran pasif K+ keluar dan Na+ masuk secara konstan yang terus diimbangi oleh pompa Na+/K+-ATPase.

## 7. Penjelasan Matematis
Dengan konstanta SI 2019 eksak ($R = 8.314462618\ \text{J mol}^{-1}\text{K}^{-1}$, $F = 96485.33212\ \text{C mol}^{-1}$):
- **Persamaan Nernst:** $E_{\mathrm{ion}} = \frac{RT}{zF}\ln\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right)$
- **Persamaan GHK Monovalen:** $V_m = \frac{RT}{F}\ln\left(\frac{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{in}}}{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{in}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{in}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{out}}}\right)$
- **Kapasitansi dan Gaya Pendorong:** $Q = C_m V_m$, $I_C = C_m \frac{dV_m}{dt}$, $V_{\mathrm{df}} = V_m - E_{\mathrm{ion}}$.

## 8. Analogi dengan Batasan yang Jelas
Potensial membran dapat dianalogikan seperti dua tangki air (intraseluler dan ekstraseluler) yang dihubungkan pipa selektif dan dijaga perbedaannya oleh pompa listrik. Batasan pentingnya adalah air bersifat netral secara listrik, sedangkan pada membran biologis perpindahan hanya ~0,0016% ion K+ intraseluler dalam sel bola ideal berjari-jari 10 µm sudah cukup menghasilkan −70 mV karena kuatnya gaya elektrostatis melintasi kapasitor setipis nanometer.

## 9. Contoh Perhitungan Langkah demi Langkah
Gunakan konsentrasi hipotetis pada suhu 37 °C (310,15 K), dengan tegangan termal $RT/F = 26.726659$ mV:
1. **Hitung $E_{\mathrm{K}}$** untuk K+ luar 5 mM, K+ dalam 140 mM, valensi $z = +1$:
   $E_{\mathrm{K}} = 26.726659 \times \ln(5/140) = 26.726659 \times (-3.332205) = -89.058694$ mV.
2. **Hitung $V_m$ GHK** untuk rasio permeabilitas $P_{\mathrm{K}}:P_{\mathrm{Na}}:P_{\mathrm{Cl}} = 1.0:0.04:0.45$, Na+ luar 145 mM, Na+ dalam 12 mM, Cl- luar 110 mM, Cl- dalam 10 mM:
   Pembilang $= 1.0(5) + 0.04(145) + 0.45(10) = 5 + 5.8 + 4.5 = 15.30$; penyebut $= 1.0(140) + 0.04(12) + 0.45(110) = 140 + 0.48 + 49.5 = 189.98$; sehingga $V_m = 26.726659 \times \ln(15.30 / 189.98) = -67.326218$ mV.

## 10. Kesalahan Pemahaman Umum
Kesalahan yang sering muncul mencakup (1) mengira potensial istirahat sama persis dengan $E_{\mathrm{K}}$ tanpa memperhitungkan kebocoran Na+ dan Cl-, (2) mengira konsentrasi ion massal di dalam sel berubah drastis saat membran bermuatan −70 mV, serta (3) lupa membalik posisi konsentrasi intraseluler dan ekstraseluler bagi anion Cl- ($z = -1$) pada persamaan GHK.

## 11. Latihan Konseptual
1. Jika $V_m$ berubah dari −70 mV menjadi −55 mV, apakah ini depolarisasi atau hiperpolarisasi? Jelaskan berdasarkan konvensi $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$.
2. Mengapa mengalikan seluruh permeabilitas ($P_{\mathrm{K}}, P_{\mathrm{Na}}, P_{\mathrm{Cl}}$) dengan faktor 10 tidak mengubah $V_m$ pada persamaan GHK?

## 12. Latihan Numerik
1. Hitung $E_{\mathrm{Cl}}$ hipotetis pada 310,15 K jika Cl- luar 110 mM, Cl- dalam 10 mM, dan $z = -1$.
2. Hitung muatan tersimpan $Q$ jika $C_m = 10^{-10}$ F dan $V_m = -0.070$ V.

## 13. Jawaban dan Pembahasan
- **Konseptual 1:** **Depolarisasi**, karena $\Delta V_m = (-55) - (-70) = +15$ mV (lebih dari nol; sisi dalam membran menjadi kurang negatif).
- **Konseptual 2:** Faktor skalar positif yang sama muncul di pembilang dan penyebut argumen logaritma GHK sehingga saling meniadakan; hanya rasio relatif permeabilitas yang memengaruhi $V_m$.
- **Numerik 1:** $E_{\mathrm{Cl}} = (26.726659 / -1) \times \ln(110/10) = -26.726659 \times 2.397895 = -64.087730$ mV.
- **Numerik 2:** $Q = C_m V_m = (10^{-10}\ \text{F})(-0.070\ \text{V}) = -7.0 \times 10^{-12}$ C (ekses muatan negatif di permukaan dalam membran).

## 14. Batasan Model
Persamaan Nernst dan GHK mengasumsikan larutan encer ideal, medan listrik seragam, tidak adanya kontribusi langsung arus pompa elektrogenik, dan tidak mencakup ion divalen maupun kanal bergerbang voltase yang berubah cepat. Perhitungan ini murni edukatif nonklinis dan tidak boleh dijadikan prosedur klinis atau stimulasi listrik.

## 15. Kesimpulan
Potensial membran adalah jembatan biofisika antara transpor seluler dan pensinyalan saraf. Persamaan Nernst menetapkan acuan kesetimbangan tiap ion, sedangkan persamaan GHK dan kapasitansi membran menjelaskan bagaimana sel hidup mempertahankan potensial istirahat secara stabil.
