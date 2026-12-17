# Sinapsis (Synapses)

- **ID Konsep Kanonik:** `neuroscience.fundamentals.synapses`
- **Versi:** `0.1.0` | **Tingkat Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `neuroscience.fundamentals.neuron-structure`, `neuroscience.fundamentals.membrane-potential`

## 1. Tujuan Pembelajaran
1. Membedakan struktur, kecepatan, arah sinyal, dan fungsi **sinapsis kimia** serta **sinapsis listrik** (*gap junction*).
2. Menjelaskan tahapan konseptual neurotransmisi kimia dari masuknya Ca2+ hingga pembersihan neurotransmiter.
3. Menjelaskan mengapa efek eksitatorik atau inhibitorik ditentukan oleh reseptor dan potensial pembalikan ($E_{\mathrm{rev}}$), bukan label tetap pada molekul neurotransmiter.
4. Memahami penjumlahan spasial, penjumlahan temporal, serta keterbatasan model penjumlahan berbobot sederhana.

## 2. Penjelasan Intuitif
Sinapsis bukanlah sekadar sakelar "nyala-mati" sederhana. Pada sinapsis kimia, sinyal listrik di ujung neuron pengirim (presinaptik) diterjemahkan menjadi pelepasan paket-paket molekul kimia (vesikel neurotransmiter) melintasi celah ekstraseluler sempit, lalu dibaca oleh reseptor neuron penerima (pascasinaptik) untuk mengubah potensial membran atau jalur sinyal intraseluler. Pada sinapsis listrik, saluran protein (*gap junction*) langsung menghubungkan sitoplasma dua sel sehingga arus ion mengalir hampir seketika.

## 3. Definisi Istilah Neurosains
- **Sinapsis:** Sambungan khusus tempat sinyal ditransfer dari neuron presinaptik ke sel pascasinaptik.
- **Celah sinaptik (*synaptic cleft*):** Ruang ekstraseluler sempit di antara membran presinaptik dan pascasinaptik.
- **Vesikel sinaptik:** Kantung membran mikroskopis berisi paket (kuanta) neurotransmiter di terminal presinaptik.
- **Neurotransmiter & Reseptor:** Molekul sinyal kimia yang dilepaskan neuron dan protein penerima spesifik (ionotropik atau metabotropik) pada sel target.
- **EPSP & IPSP:** Potensial pascasinaptik eksitatorik (mendepolarisasi menuju ambang) dan inhibitorik (menghiperpolarisasi atau memintas/*shunting* eksitasi).
- **Jeda sinaptik (*synaptic delay*):** Selang waktu pada sinapsis kimia akibat masuknya Ca2+, fusi vesikel, difusi celah, dan pembukaan reseptor.

## 4. Dasar Biologi Sel
Pelepasan neurotransmiter memanfaatkan mekanisme eksositosis vesikel eukariotik yang dipercepat secara ekstrem: kompleks protein **SNARE** dan sensor kalsium **sinaptotagmin-1** memicu fusi membran dalam waktu kurang dari satu milidetik setelah masuknya Ca2+. Pembersihan neurotransmiter dijalankan oleh enzim dan transporter ambilan kembali pada neuron serta sel astrosit.

## 5. Struktur dan Fungsi Neuron dalam Konteks Sinapsis
Terminal akson presinaptik kaya mitokondria dan vesikel, sementara dendrit (sering pada duri dendritik) dan soma pascasinaptik menyusun ribuan reseptor agar satu neuron dapat memadukan informasi dari banyak jalur sirkuit sekaligus.

## 6. Penjelasan Mekanisme Biologis
Urutan neurotransmisi kimia meliputi: (1) depolarisasi terminal membuka kanal Ca2+ bergerbang voltase; (2) Ca2+ masuk dan memicu fusi vesikel secara probabilistik (kuantal); (3) neurotransmiter berdifusi melintasi celah sinaptik; (4) pengikatan pada reseptor ionotropik (cepat) atau metabotropik (lambat/modulatorik) mengubah arus ion atau kaskade pembawa pesan kedua; (5) neurotransmiter dibersihkan agar sinyal tidak berlangsung tanpa batas. Efek neurotransmiter **bergantung pada konteks**: misalnya GABA umumnya inhibitorik pada neuron dewasa, tetapi dapat bersifat mendepolarisasi (eksitatorik) selama perkembangan awal ketika konsentrasi Cl- intraseluler lebih tinggi, dan banyak neuron melepaskan lebih dari satu neurotransmiter secara bersamaan.

## 7. Penjelasan Matematis
- **Penjumlahan spasial abstrak (tanpa dimensi):** $S = \sum_{i=1}^n w_i x_i$.
- **Penjumlahan temporal bocor diskrit (tanpa dimensi):** $u_t = \lambda u_{t-1} + I_t$ dengan $0 \le \lambda < 1$.
- **Arus sinaptik ohmik ideal:** $I_{\mathrm{syn}} = g_{\mathrm{syn}}(t)(V_m - E_{\mathrm{rev}})$.
- **Rerata konten kuantal:** $m = N p_r$.

## 8. Analogi dengan Batasan yang Jelas
Integrasi sinaptik mirip ember bocor yang menerima curahan air dari beberapa keran sekaligus (penjumlahan spasial) dan semprotan berulang cepat sebelum air sempat habis mengalir (penjumlahan temporal). Batasan pentingnya adalah model penjumlahan linier mengabaikan inhibisi *shunting* (efek pembagian akibat peningkatan konduktansi), sifat nonlinier reseptor NMDA, pelemahan sinyal sepanjang kabel dendrit, dan kegagalan pelepasan vesikel acak.

## 9. Contoh Perhitungan Langkah demi Langkah
1. **Penjumlahan Spasial (`SYNP_01`):** Bobot sintetis $w = [0.8, 0.5, -0.6]$ dan masukan $x = [1.0, 2.0, 1.5]$ menghasilkan $S = (0.8 \times 1.0) + (0.5 \times 2.0) + (-0.6 \times 1.5) = 0.8 + 1.0 - 0.9 = 0.9$ (tanpa dimensi).
2. **Penjumlahan Temporal (`SYNP_04`):** Masukan berurutan $I = [1.0, 1.0, 1.0, 1.0]$, peluruhan $\lambda = 0.5$, kondisi awal $u_0 = 0$: $u_1 = 0.5(0) + 1.0 = 1.0$; $u_2 = 0.5(1.0) + 1.0 = 1.5$; $u_3 = 0.5(1.5) + 1.0 = 1.75$; $u_4 = 0.5(1.75) + 1.0 = 1.875$.

## 10. Kesalahan Pemahaman Umum
Melabeli neurotransmiter sebagai pembawa satu emosi tunggal (misalnya menyebut dopamin sebagai "molekul kesenangan") keliru karena satu molekul neurotransmiter melayani beragam fungsi sirkuit sesuai reseptor dan lokasi sinapsisnya. Selain itu, bobot sinaptik ($w_i$) dalam kode komputer adalah skalar abstrak tanpa dimensi, bukan pengukuran konduktansi atau jumlah neurotransmiter biologis.

## 11. Latihan Konseptual
1. Mengapa sebuah sinapsis dengan $E_{\mathrm{rev}} = -65$ mV tetap dapat menghambat neuron yang beristirahat pada $V_{\mathrm{rest}} = -65$ mV (ambang −55 mV)?
2. Jelaskan dua keunggulan fungsional sinapsis listrik dibandingkan sinapsis kimia.

## 12. Latihan Numerik
1. Hitung rerata konten kuantal $m$ untuk sinapsis sintetis dengan $N = 20$ situs pelepasan dan probabilitas pelepasan $p_r = 0.25$.
2. Hitung jumlah spasial $S$ jika $w = [0.75, -0.75]$ dan $x = [2.0, 2.0]$.

## 13. Jawaban dan Pembahasan
- **Konseptual 1:** Pembukaan kanal meningkatkan konduktansi membran dan "menjepit" potensial di sekitar −65 mV (di bawah ambang −55 mV), sehingga arus eksitatorik bersamaan teredam (**inhibisi *shunting***).
- **Konseptual 2:** Transmisi hampir seketika yang mendukung sinkronisasi cepat kelompok neuron, serta komunikasi langsung (sering dua arah) yang juga melewatkan metabolit kecil seperti ATP dan pembawa pesan kedua.
- **Numerik 1:** $m = N p_r = 20 \times 0.25 = 5.0$ kuanta rata-rata per impuls.
- **Numerik 2:** $S = 0.75(2.0) + (-0.75)(2.0) = 1.5 - 1.5 = 0.0$ (saling meniadakan secara eksak).

## 14. Batasan Model
Seluruh model di atas bersifat ideal dan nonklinis, serta tidak mencakup pemilihan obat, manipulasi kimiawi, intervensi farmakologis reseptor, ataupun protokol stimulasi eksperimental.

## 15. Kesimpulan
Sinapsis memadukan mekanisme kimia dan listrik untuk menciptakan komunikasi antarneuron yang fleksibel, probabilistik, dan bergantung pada konteks reseptor serta integrasi dendritik.
