# Tokoh: memakai, mengubah, dan menggambar yang baru

Gambar katalog di `assets/acuan/`: `ekspresi.jpg`, `pose.jpg`, `perlengkapan-1.jpg` (rambut, kepala, muka) dan `-2` (baju, celana, benda di tangan), `gambar-1.jpg` sampai `-3` (hewan, efek, tangan, tulisan). Buka dulu sebelum memilih nama. Setelah menambah gambar sendiri di `pemeran.js`, buat ulang dengan `python3 alat/katalog.py`.

## Merakit orang
Tulis satu objek per tokoh di atas `story.js`, lalu pakai di semua shot dengan `{ ...KAMU, expr: 'kepo', L: 'down' }`. Dengan begitu bajunya tidak pernah berubah di tengah film.
```js
const KAMU = { cloth: '#8a5cf0', pant: '#d99a6c', skin: '#d99a6c', hat: 'none', h1: 'rambut', hb: 'rambutB', rb: 'B', bx: 'mGaris', mid: 'kolor' };
```
| Opsi | Isi |
|---|---|
| `cloth`, `pant`, `skin`, `shoe` | warna. Kulit yang dipakai: `#e8b488 #e2a878 #d99a6c #d8a078 #c98a5e` |
| `hat` | `hair` (+`hair` warna), `cap` (+`cap` warna), `hijab` (+`scarf`), `bun`, `bald`, `none` (kepala polos, wajib ditutup `h1` dan `hb`) |
| `h1` depan, `hb` belakang, `h0` di balik kepala, `f0` di muka | nama perlengkapan kepala. Helm: `helm`/`hbO`, `helmM`/`hbM`, `helmA`/`hbA`, `helmB`/`hbB`, `helmP`/`hbP`. Peci: `peci`/`peci` |
| `rb` | gaya rambut utama: A acak samping, B belah tengah, C cepak, D ikal (pakai `h1: 'rambut', hb: 'rambutB'`) |
| `bx` | gambar di badan (motif, seragam). `mid` = celana, sarung, sandal |
| `hr`, `hl` | benda di tangan kanan / kiri (kanan = sisi kanan layar kalau tampak depan) |
| `apron`, `coat`, `tie`, `specs: 1`, `beard`, `stache`, `belly: 120` | celemek, jas, dasi, kacamata, janggut, kumis (warna), perut buncit |
| `seed` | bentuk kepala sedikit berbeda tiap angka |

| Opsi gerak | Isi |
|---|---|
| `expr` | nama ekspresi. `open: 0..1` + ekspresi apa pun = mulut terbuka bicara, `mw` melebar |
| `L`, `R` | pose lengan, nama atau larik. `L2`/`R2` + `lk`/`rk` 0..1 = berpindah ke pose kedua |
| `wa`, `wb` | ayun lengan kanan / kiri. `sw` ayun bersama |
| `facing` -1..1, `look` -1..1 | muka dan mata menoleh. Mata dulu, kepala menyusul |
| `headTilt`, `lean` | miring kepala / badan (derajat) |
| `nd` | muka menunduk (0-24): dipakai saat melihat ke bawah |
| `cr` | jongkok sedikit (0-70) untuk ancang-ancang dan mendarat |
| `step` | fase langkah (dari `JL`) |
| `blink`, `sweat: 1` | kedip paksa, keringat |
| `back: true` | tampak belakang |
| `sit: 1`, `tk: 1` | duduk (letaknya di `dunia.md`, bagian Duduk), tanpa kaki (pengendara motor) |
| `na: 1` | matikan gerak hidup otomatis (kalau badan dikendalikan shot) |

Jalan pintas: `Bk(KAMU)` belakang dengan tangan mengunci, `Dp(KAMU)` depan dengan tangan di belakang dan muka serius.

## Menggambar benda, baju, atau ekspresi baru (`pemeran.js`)
Kanvas 1000 x 1000. Tengah badan x = 500, telapak y = 975, bahu y ±566, pusat kepala y ±414 dengan jari-jari 118, 1 unit = 2,25 mm.
```js
HOOK.payung   = (p, x, y, s, o) => {...};   // di tangan: (x, y) titik tangan, s = -1 kiri / 1 kanan
HOOK.kaosBola = (p, x, o) => {...};         // di badan (bx) atau kaki (mid). o.back = tampak belakang
HOOK.topiX    = (p, x, hc, o) => {...};     // di kepala: hc = y pusat kepala
FACE.jumawa   = { eye: ['lid', 'lid'], brow: [-7, -9], mouth: 'smirk' };
Object.assign(MP, { dagu: [92, 30, -8, -70, 1] });     // pose: siku dan tangan dari bahu, x menjauh dari badan, y ke bawah
export const robot = (p, o = {}) => {...};  // gambar utuh, dipakai A('robot', {...}, [x, y, z])
```
Mata: `dot small shock happy squeeze lid slit dash spiral`. Mulut: `smile smileWide smirk frown o O grin laugh wave dash teeth lick`, `-` tanpa mulut. Alis: angka negatif = naik/miring keluar; `[-8, 3]` satu naik satu turun.

Pena: `p.poly(titik, isi, garis)` (isi `null` = garis saja, garis `0` = tanpa garis), `p.ell(x, y, rx, ry, isi, garis)`, `p.stroke(titik, tebal, warna)`, `p.arc(...)`, `p.dot(x, y, r, warna)`, `p.gradFill(titik, terang, gelap, DEF_LIGHT)`, `p.clip(titik, () => {...})`. Titik: `curve([a], [kontrol], [b], 10)`, `rrect(x0, y0, x1, y1, r)`, `ellPts(x, y, rx, ry, dari, sampai)`, `rotPts(titik, radian, x, y)`. `withT(p, x, y, derajat, sx, sy, () => {...})` memutar sekelompok gambar. `txt(p, 'TEKS', x, y, ukuran, isi, derajat, tebalGaris)`. Warna: `mul('#aabbcc', [0.7, 0.66, 0.74])` menggelapkan, `mix(a, b, t)`.

Aturan gambar supaya menyatu:
1. Garis luar 9-13 unit dengan `INK`, detail dalam 5-8. Benda kecil di tangan pun 9-10.
2. Isi dengan `gradFill` warna terang ke versi gelapnya (`mul(..., [0.62, 0.6, 0.72])`), lalu garis dengan `p.poly(q, null, 11)`.
3. Bentuk sederhana dan terbaca sebagai siluet pada tinggi 200 px. Detail kecil hilang di layar HP.
4. Benda di tangan harus melewati titik tangan (x, y), supaya benar-benar terpegang.
5. Buat juga tampak belakangnya kalau tokohnya pernah membelakangi kamera.

### Rambut baru
Tiru `RB.B` di `pustaka/08-rambut.js`. `d` = bentuk dasar yang menutup seluruh batok kepala; `l` = daftar gumpal `lok(akarX, akarY, ujungX, ujungY, lebar, lengkung)` yang semua akarnya dekat pusar (0, -140) dan ujungnya mengikuti arah sisiran. Urutannya dari belakang ke depan. Sediakan `depan(f)` dan `blk()`. Poni berhenti di atas alis (y -20 relatif ke pusat kepala). Untuk perempuan: `hat: 'hijab'` sudah siap; rambut panjang digambar di `h0` (di balik kepala) + `h1` (poni).

## Memeriksa tokoh sebelum dipakai
Kirim lembar pemeran dulu (adegan `potret(...)` di `lain`, lihat `storyboard.md`). Tokoh utama ditunjukkan depan, belakang, dan 2-3 ekspresi, plus pilihan rambut atau motif kalau pemilik film belum memutuskan. Mengubah desain setelah animasi selesai jauh lebih mahal.

Tidak memakai orang nyata yang masih hidup sebagai tokoh. Tokoh Kisalora di pustaka (Freekitiew, Tuan Kembung, kucing iuran, Hihu, dan "Kamu" berkaos garis ungu) boleh jadi contoh cara menggambar.
