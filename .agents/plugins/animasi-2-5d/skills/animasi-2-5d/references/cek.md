# Daftar cek dan jebakan

## Sebelum mengirim storyboard
- [ ] `rakit.mjs` lolos, semua panel sudah dilihat satu per satu pada ukuran setengah
- [ ] bandingkan 3 panel dengan `assets/acuan/gaya-1.jpg`: garis, cahaya, kekayaan latar setara
- [ ] daftar periksa di `storyboard.md`

## Sebelum membungkus ZIP
1. **Gerak.** Render kecil seluruh film, jalankan `gerak.py`. `beku` harus kosong. Setiap `lonjakan` harus bisa dijelaskan (sentakan kamera, tulisan muncul, lampu menyala). `loop` harus sebanding dengan tetangganya.
2. **Lihat urutannya.** `lembar.py` untuk tiap adegan padat, langkah 2-3 frame: kaki tidak meluncur, tangan tetap memegang, pose tidak loncat, orang tidak saling tembus.
3. **Sambungan shot.** Lihat 4 frame sebelum dan 6 frame sesudah setiap potongan.
4. **Suara.** Ukuran dari `mix.py`; bunyi jatuh di frame kontaknya; VO tetap terdengar jelas di bagian ramai.
5. **Subtitle.** Lihat 6-8 frame bersubtitle pada ukuran penuh: ejaan, letak, tidak menutupi muka.
6. **Paket.** `python3 alat/pak.py --uji` harus menulis "paket jalan dari folder kosong".

Laporkan apa adanya: apa yang dicek, apa yang belum bisa dicek di sini (misalnya kecepatan di laptop pemilik film).

## Jebakan yang pernah terjadi
| Gejala | Sebab dan obat |
|---|---|
| Awan atau orang loncat di titik loop | ada nilai yang ikut `f`, bukan `s`. Pakai `loop` di `film({...})` dan tulis shot pertama sebagai fungsi `s` |
| Kepala botak dari belakang | `hat: 'none'` tanpa `hb` |
| Tangan melayang dari setang, sekop, gelas | posisi dikira-kira. Pakai `naik()`, atau hitung titik tangan lalu tulis pose larik |
| Orang gepeng | kamera menukik lebih dari 45 derajat |
| Muka gelap | tokoh di bayangan gedung (geser `az` atau posisinya) atau `kx` terlalu kecil |
| Bayangan patah di tepi | `light.bay` terlalu kecil atau `sh` jauh dari adegan |
| Semua buram | `foc` bukan di tokoh, atau `ap` terlalu besar untuk shot lebar |
| Balon atau tulisan bunyi terpotong | di luar bingkai: setengah lebar 0,21 d, setengah tinggi 0,38 d dari titik lihat |
| Tulisan bunyi tidak kelihatan | di belakang benda lain; majukan z atau naikkan |
| Render lambat sekali | nilai gerak tidak dibulatkan `q()`, atau benda baru tidak di-`gab()` |
| Badan bergetar sendiri | gerak otomatis bertabrakan dengan gerak shot: beri `na: 1` |
| Pose salah nama diam-diam jadi aneh | jalankan `rakit.mjs`; ia menyebut nama terdekat |
| Efek suara menutupi kata | `ruang([...])`, bukan mengecilkan seluruh efek |
| Kedip layar | jangan lebih dari 3 kilat per detik |
| `rm` dengan bintang ditolak | tulis ke folder baru, atau sebut nama folder lengkapnya |

## Masukan pemilik film yang jadi aturan tetap
- Storyboard dulu, tunggu setuju, baru animasi.
- VO tidak diubah.
- Tokoh tetap gambar datar; yang dibuat kaya adalah dunianya.
- Satu video bersubtitle. Tidak perlu versi tanpa subtitle.
- Yang dikirim: ZIP render, thumbnail, judul Shorts, caption. Render penuh dikerjakan di laptop pemilik film, karena di awan tanpa GPU makan waktu berjam-jam. Kalau kamu memang bekerja di laptopnya, render langsung di sana dan sebutkan lokasi videonya.
- Kamera dinamis untuk cerita yang cepat; gerakan harus halus.
- Cerita di jalan dan tempat umum perlu warga di latar.
- Caption sederhana, tanpa emoji.
