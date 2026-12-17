# Pensinyalan Saraf (Neural Signaling)

- **ID Konsep Kanonik:** `neuroscience.fundamentals.neural-signaling`
- **Versi:** `0.1.0` | **Tingkat Validasi:** `L0` | **Lisensi:** `NOASSERTION`
- **Prasyarat:** `neuroscience.fundamentals.membrane-potential`, `neuroscience.fundamentals.synapses`

## 1. Tujuan Pembelajaran
1. Membedakan potensial bergradasi (*graded potential*), potensial aksi (*action potential*), dan aktivitas tingkat populasi.
2. Menjelaskan fase depolarisasi, repolarisasi, hiperpolarisasi pasca-aksi, ambang (*threshold*), dan periode refrakter absolut vs. relatif.
3. Menjelaskan mengapa perambatan potensial aksi berbeda dari arus elektron pada kabel logam, serta peran mielinisasi pada konduksi saltatoris.
4. Membedakan amplitudo sinyal dari frekuensi penembakan (*rate coding*) serta memahami variabilitas saraf biologis.
5. Membandingkan model berbasis konduktansi Hodgkin-Huxley dengan abstraksi *leaky integrate-and-fire* (LIF) tanpa dimensi beserta rincian fisiologis yang diabaikannya.

## 2. Penjelasan Intuitif
Sinyal sinaptik kecil di dendrit melemah seiring jarak seperti riak air di kolam. Agar pesan dapat melintasi akson panjang tanpa hilang, neuron menggunakan **potensial aksi**: begitu depolarisasi di segmen awal akson (AIS) melampaui **ambang** (umumnya −55 mV hingga −40 mV pada neuron pusat mamalia), kanal Na+ bergerbang voltase terbuka serentak memicu lonjakan listrik singkat (~1 ms) yang dibangkitkan ulang di sepanjang akson—bukan dorongan elektron bebas seperti kabel listrik biasa.

## 3. Definisi Istilah Neurosains
- **Potensial bergradasi:** Perubahan lokal $V_m$ yang besarnya sebanding dengan intensitas stimulus dan melemah menurut jarak.
- **Potensial aksi (lonjakan / *spike*):** Lonjakan tegangan singkat bersifat regeneratif dan mengikuti prinsip **semua-atau-tidak-sama-sekali (*all-or-none*)** pada kondisi ideal.
- **Ambang (*threshold*):** Nilai potensial kritis tempat arus masuk Na+ melampaui arus keluar sehingga memicu umpan balik positif regeneratif.
- **Periode refrakter:** Selang waktu sesudah potensial aksi ketika neuron tidak dapat menembak lagi (**refrakter absolut**, akibat inaktivasi kanal Na+) atau memerlukan stimulus jauh lebih kuat (**refrakter relatif**).
- **Konduksi saltatoris:** Perambatan impuls yang melompat dari satu nodus Ranvier ke nodus berikutnya melintasi segmen akson bermielin.

## 4. Dasar Biologi Sel
Kanal Na+ dan K+ bergerbang voltase adalah protein transmembran yang membuka, menutup, dan mengalami inaktivasi secara sensitif terhadap perubahan voltase membran. Kepadatan kanal Na+ sangat tinggi di AIS dan nodus Ranvier, memungkinkan pemicuan dan regenerasi potensial aksi secara andal.

## 5. Struktur dan Fungsi Neuron dalam Konteks Pensinyalan
Mielin yang dibentuk oligodendrosit (SSP) atau sel Schwann (SST) meningkatkan resistansi membran ($r_m$) dan menurunkan kapasitansi internodus, sehingga memperpanjang konstanta panjang pasif $\lambda_c = \sqrt{r_m/r_a}$, mempercepat hantaran, dan menghemat ATP pompa ion.

## 6. Penjelasan Mekanisme Biologis
Urutan potensial aksi meliputi: (1) depolarisasi melampaui ambang membuka kanal Na+ bergerbang voltase dengan cepat; (2) Na+ mengalir masuk mendorong $V_m$ mendekati $E_{\mathrm{Na}}$; (3) kanal Na+ segera terinaktivasi sementara kanal K+ terbuka lebih lambat sehingga K+ keluar memulihkan $V_m$ (repolarisasi); (4) penutupan kanal K+ yang lambat menimbulkan hiperpolarisasi sementara; (5) inaktivasi Na+ memastikan impuls merambat satu arah dan membatasi frekuensi maksimum. Stimulus lebih kuat disandikan oleh **frekuensi penembakan lebih tinggi** dan pola waktu antar-lonjakan (ISI), bukan lonjakan yang lebih tinggi.

## 7. Penjelasan Matematis
- **Keseimbangan Arus Hodgkin-Huxley (konseptual):** $C_m \frac{dV_m}{dt} = I_{\mathrm{ext}} - g_{\mathrm{Na}}(V_m,t)(V_m - E_{\mathrm{Na}}) - g_{\mathrm{K}}(V_m,t)(V_m - E_{\mathrm{K}}) - g_L(V_m - E_L)$.
- **Model LIF Diskrit Tanpa Dimensi:** $v_t^{\mathrm{cand}} = v_{\mathrm{rest}} + \alpha(v_{t-1} - v_{\mathrm{rest}}) + I_t$; jika $v_t^{\mathrm{cand}} \ge \theta$, maka $s_t = 1$ dan $v_t \leftarrow v_{\mathrm{reset}}$.
- **Laju penembakan & Konstanta panjang pasif:** $r = N_{\mathrm{spikes}} / T$ dan $\lambda_c = \sqrt{r_m / r_a}$.

## 8. Analogi dengan Batasan yang Jelas
Perambatan potensial aksi dapat dianalogikan dengan barisan kartu domino yang dapat bangkit kembali setelah jeda singkat (periode refrakter). Batasan pentingnya adalah domino bersifat mekanis murni, sedangkan akson menyalurkan arus ionik lokal melalui sitoplasma dan cairan ekstraseluler serta memiliki lebih dari selusin keluarga kanal bergerbang voltase pada neuron pusat mamalia dengan beragam pola penembakan dan adaptasi.

## 9. Contoh Perhitungan Langkah demi Langkah
1. **Simulasi LIF (`NSIG_02`):** Dengan $v_{\mathrm{rest}} = v_{\mathrm{reset}} = 0$, $\alpha = 0.5$, $\theta = 1.0$, $r_{\mathrm{abs}} = 0$, masukan $I = [0.6, 0.6, 0.6, 0.6]$:
  - $t=1$: $v^{\mathrm{cand}} = 0 + 0.5(0) + 0.6 = 0.6 < 1.0 \implies s_1 = 0$, $v_1 = 0.6$.
  - $t=2$: $v^{\mathrm{cand}} = 0.5(0.6) + 0.6 = 0.9 < 1.0 \implies s_2 = 0$, $v_2 = 0.9$.
  - $t=3$: $v^{\mathrm{cand}} = 0.5(0.9) + 0.6 = 1.05 \ge 1.0 \implies s_3 = 1$, $v_3 = 0.0$ (reset).
  - $t=4$: $v^{\mathrm{cand}} = 0.5(0.0) + 0.6 = 0.6 < 1.0 \implies s_4 = 0$, $v_4 = 0.6$.
   Laju penembakan = 1 / 4 = 0,25 lonjakan per langkah.
2. **Konstanta Panjang (`NSIG_08`, `NSIG_09`):** Untuk $r_a = 4$ Ω/m: jika $r_m = 16$ Ω·m, $\lambda_c = \sqrt{16/4} = 2.0$ m; jika $r_m$ naik empat kali lipat menjadi 64 Ω·m, $\lambda_c = \sqrt{64/4} = 4.0$ m (dua kali lipat).

## 10. Kesalahan Pemahaman Umum
Mengira potensial aksi adalah aliran elektron bebas seperti kabel listrik rumah tangga, mengira stimulus lebih kuat menghasilkan amplitudo potensial aksi yang makin tinggi, serta mengira model LIF diskrit merepresentasikan kinetika kanal Na+/K+ secara utuh adalah kesalahan pemahaman utama yang perlu dihindari.

## 11. Latihan Konseptual
1. Mengapa periode refrakter absolut mencegah potensial aksi merambat mundur kembali ke soma pada kondisi fisiologis normal?
2. Jelaskan mengapa mielinisasi tidak hanya mempercepat hantaran, tetapi juga menghemat energi metabolik neuron.

## 12. Latihan Numerik
Diketahui deret lonjakan biner `spikes = [0, 1, 0, 0, 1, 0, 1]` dengan durasi tiap langkah `step_duration_s = 0.01` s. Hitung jumlah lonjakan, laju penembakan (Hz), indeks lonjakan, dan interval antar-lonjakan (ISI dalam detik).

## 13. Jawaban dan Pembahasan
- **Konseptual 1:** Membran yang baru saja dilalui lonjakan berada dalam keadaan refrakter absolut (kanal Na+ terinaktivasi), sehingga arus lokal hanya dapat memicu segmen di depan yang kanal Na+-nya masih siap aktif.
- **Konseptual 2:** Pertukaran ion Na+ dan K+ terkonsentrasi di nodus Ranvier yang sempit daripada di seluruh panjang akson, sehingga jumlah total ion yang harus dipompa kembali oleh Na+/K+-ATPase jauh lebih kecil.
- **Numerik (`NSIG_05`):** Jumlah lonjakan = 3 pada indeks `[1, 4, 6]`; total waktu = 7 × 0,01 s = 0,07 s; laju penembakan = 3 / 0,07 ≈ 42,857143 Hz; ISI = [(4 − 1) × 0,01, (6 − 4) × 0,01] = `[0.03, 0.02]` s.

## 14. Batasan Model
Model LIF tanpa dimensi mengabaikan bentuk gelombang potensial aksi, kinetika gerbang kanal, periode refrakter relatif, derau kanal stokastik, dan keragaman kanal neuron mamalia. Materi ini tidak memuat parameter stimulasi listrik, prosedur elektroda, ataupun eksperimen biologis.

## 15. Kesimpulan
Pensinyalan saraf memadukan potensial bergradasi lokal dengan potensial aksi regeneratif yang menyandikan informasi lewat laju dan pola waktu lonjakan. Abstraksi LIF memudahkan analisis komputasi dasar sambil tetap harus dibedakan dari biofisika kanal ion hidup.
