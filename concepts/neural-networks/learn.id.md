# Jaringan Saraf Biologis (Biological Neural Networks)

- **ID Konsep Kanonik:** `neuroscience.fundamentals.neural-networks`
- **Versi:** `0.1.0` | **Tingkat Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `neuroscience.fundamentals.neural-signaling`

## 1. Tujuan Pembelajaran
1. Mendefinisikan jaringan saraf biologis dan sirkuit saraf sebagai populasi neuron eksitatorik dan inhibitorik yang terhubung secara berarah.
2. Mengenali motif sirkuit kanonik: umpan-maju (*feedforward*), rekuren (*recurrent*), konvergen, divergen, dan sirkuit lokal.
3. Merepresentasikan jaringan berarah kecil menggunakan matriks ketetanggaan $A$ dan matriks bobot bertanda $W$ ($W_{ij}: j \to i$).
4. Menelusuri dinamika unit ambang waktu diskrit (McCulloch-Pitts) pada jaringan mainan deterministik.
5. Menjelaskan perbedaan mendasar antara jaringan saraf biologis dan jaringan saraf tiruan (*artificial neural networks*/ANN).

## 2. Penjelasan Intuitif
Satu neuron saja hanya dapat menghasilkan deretan lonjakan terbatas, tetapi ketika populasi neuron eksitatorik dan inhibitorik saling terhubung dalam sirkuit berarah, muncul perilaku kolektif (*emergent behavior*) seperti propagasi terarah, penyaringan kebetulan (*coincidence detection*), dan osilasi terbatas. Graf berarah dan matriks bobot membantu memetakan struktur koneksi secara jelas, asalkan kita selalu membedakan model mainan sederhana dari kompleksitas jaringan saraf hidup.

## 3. Definisi Istilah Neurosains
- **Sirkuit saraf (*neural circuit*):** Sekelompok neuron yang saling terhubung secara fungsional untuk memproses dan menyalurkan sinyal.
- **Konektivitas berarah:** Arah aliran sinyal sinaptik dari neuron presinaptik $j$ ke neuron pascasinaptik $i$ ($j \to i$).
- **Jalur *feedforward* vs. rekuren:** Jalur *feedforward* mengalir searah tanpa siklus tertutup; jalur rekuren memiliki siklus umpan balik (*feedback loop*).
- **Konvergensi & Divergensi:** Konvergensi terjadi saat banyak neuron bermuara ke satu target (derajat masuk $\ge 2$); divergensi terjadi saat satu neuron memproyeksikan keluaran ke banyak target (derajat keluar $\ge 2$).
- **Aktivitas populasi ($\rho(t)$):** Proporsi atau pola aktivitas serentak sekumpulan neuron pada langkah waktu $t$.

## 4. Dasar Biologi Sel
Sirkuit saraf dibangun oleh beragam kelas neuron dengan sinapsis kimia searah, sinapsis listrik dua arah, dan regulasi sel glia. Banyak neuron proyeksi kortikal bersifat eksitatorik (glutamatergik), sementara interneuron lokal umumnya inhibitorik (GABAergik), disertai keberadaan neuron ko-transmisi yang melepaskan lebih dari satu neurotransmiter.

## 5. Struktur dan Fungsi Neuron dalam Konteks Jaringan
Percabangan dendrit memungkinkan konvergensi ribuan masukan ke satu sel, sementara percabangan kolateral akson memungkinkan divergensi keluaran satu neuron ke banyak target sirkuit secara serentak.

## 6. Penjelasan Mekanisme Biologis
Keseimbangan antara eksitasi dan inhibisi (keseimbangan E/I) mencegah ledakan aktivitas tak terkendali sekaligus memungkinkan pemrosesan terdistribusi, inhibisi umpan-maju, dan inhibisi lateral.

## 7. Penjelasan Matematis (Pengantar Teori Graf & Status Diskrit)
Dengan konvensi indeks baku **$W_{ij}$ = bobot dari simpul presinaptik $j$ ke pascasinaptik $i$**:
- **Matriks ketetanggaan:** $A_{ij} = 1$ jika $W_{ij} \neq 0$, selain itu $0$. Derajat masuk $k_i^{\mathrm{in}} = \sum_j A_{ij}$, derajat keluar $k_j^{\mathrm{out}} = \sum_i A_{ij}$.
- **Pembaruan unit ambang McCulloch-Pitts:** $h_i(t) = \sum_{j=1}^N W_{ij} x_j(t) + b_i$, dan $x_i(t+1) = 1$ jika $h_i(t) \ge \theta_i$, selain itu $0$.
- **Aktivitas populasi:** $\rho(t) = \frac{1}{N}\sum_{i=1}^N x_i(t)$.

## 8. Analogi dengan Batasan yang Jelas
Jaringan berarah dapat dianalogikan dengan peta jalan satu arah antar persimpangan dengan sinyal hijau (eksitasi) dan merah (inhibisi). Batasan pentingnya adalah jaringan biologis tidak berdetak secara sinkron seperti jam diskrit; waktu lonjakan kontinu, penundaan konduksi akson, komputasi dendrit nonlinier, dan neuromodulasi kimiawi tidak tertangkap oleh matriks statis sederhana.

## 9. Contoh Perhitungan Langkah demi Langkah
1. **Rantai *Feedforward* 3 Simpul (`NNET_02`):** $W = [[0,0,0],[1,0,0],[0,1,0]]$ (artinya $0 \to 1 \to 2$), $\theta = [0.5, 0.5, 0.5]$, status awal `[1, 0, 0]`:
  - Langkah 1: $h = [0, 1, 0] \implies x(1) = [0, 1, 0]$.
  - Langkah 2: $h = [0, 0, 1] \implies x(2) = [0, 0, 1]$.
  - Langkah 3: $h = [0, 0, 0] \implies x(3) = [0, 0, 0]$.
2. **Osilasi Rekuren 2 Simpul (`NNET_07`):** $W = [[0,1],[1,0]]$ ($0 \leftrightarrow 1$), $\theta = [0.5, 0.5]$, status awal `[1, 0]` menghasilkan osilasi periode-2 terbatas `[1, 0] -> [0, 1] -> [1, 0] -> [0, 1] -> [1, 0]` dengan $\rho(t) = 0.5$ konstan.

## 10. Kesalahan Pemahaman Umum
Menyamakan jaringan saraf tiruan (ANN) dengan otak biologis adalah keliru karena perbedaan mendalam pada unit seluler, waktu lonjakan, arsitektur genetik bawaan, dan mekanisme pembelajaran. Selain itu, model mainan beranggotakan beberapa simpul tidak mereproduksi kognisi, kesadaran, aktivitas saraf klinis, ataupun perilaku individu manusia.

## 11. Latihan Konseptual
1. Jelaskan perbedaan topologi graf antara jaringan *feedforward* dan jaringan rekuren.
2. Mengapa neuron biologis dan neuron buatan tidak dapat dipertukarkan sebagai entitas matematis yang identik?

## 12. Latihan Numerik
Diketahui matriks bobot $W = [[0,0,0],[0,0,0],[1,-1,0]]$, ambang $\theta = [0.5, 0.5, 0.5]$, dan status awal $x(0) = [1, 1, 0]$. Hitung $h(0)$ dan status berikutnya $x(1)$.

## 13. Jawaban dan Pembahasan
- **Konseptual 1:** Jaringan *feedforward* adalah graf berarah asiklik (tanpa siklus tertutup), sedangkan jaringan rekuren mengandung minimal satu siklus berarah sehingga keluaran suatu simpul dapat memengaruhi dirinya sendiri di langkah berikutnya.
- **Konseptual 2:** Neuron biologis memiliki dendrit aktif nonlinier, kanal ion bergerbang voltase, pelepasan kuantal stokastik, jeda hantaran, dan kebutuhan metabolik, sedangkan neuron buatan dasar hanya menghitung penjumlahan berbobot skalar dan fungsi aktivasi.
- **Numerik (`NNET_05`):** $h_0 = 0$, $h_1 = 0$, $h_2 = 1(1) + (-1)(1) + 0(0) = 0$. Karena semua $h_i < 0.5$, maka $x(1) = [0, 0, 0]$ (masukan eksitatorik dan inhibitorik saling meniadakan).

## 14. Batasan Model
Jaringan mainan deterministik ini dibatasi ketat ($\le 20$ simpul), tidak mengumpulkan atau menganalisis data individu nyata, serta tidak memodelkan kognisi, kesadaran, ataupun aktivitas otak klinis.

## 15. Kesimpulan
Jaringan saraf biologis memadukan motif *feedforward*, rekuren, konvergen, dan divergen dengan keseimbangan eksitasi-inhibisi. Representasi matriks ketetanggaan dan unit ambang memberikan fondasi kuantitatif sederhana sekaligus memperjelas jarak besar antara model graf dan jaringan saraf hidup.
