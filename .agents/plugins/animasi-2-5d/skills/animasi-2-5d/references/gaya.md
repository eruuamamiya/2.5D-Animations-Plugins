# Gaya: apa yang membuat filmnya terlihat seperti ini

Tokoh kartun datar bergaris tebal, berdiri di dunia 3D bertekstur yang disinari matahari sungguhan. Kontras itulah gayanya: orangnya gambar, dunianya nyata. Kalau tokohnya ikut jadi 3D, atau dunianya jadi datar dan bergaris hitam, gayanya hilang.

Lihat gambar acuan sebelum mulai: `assets/acuan/gaya-1.jpg` dan `gaya-2.jpg` (24 frame dari film contoh), `lokasi.jpg` (kampung dan ruangan), `cahaya.jpg`, `ekspresi.jpg`, `pose.jpg`, `perlengkapan-1.jpg` dan `-2`, `gambar-1.jpg` sampai `-3`, `properti.jpg`, `tekstur.jpg`. Setelah merender, bandingkan hasilmu dengan gambar itu berdampingan.

## Angka yang mengunci gaya (sudah tertanam di mesin, jangan diubah per film)

| Bagian | Nilai |
|---|---|
| Video | 1080 x 1920, 30 fps, panjang = VO |
| Garis tokoh | hanya di tokoh dan tulisan: garis luar 7 unit warna `#1f1422`, garis dalam `#241726` tebal 8-13 |
| Volume tokoh | sisi jauh dari matahari digelapkan ungu `#6a4a8a` 80% (multiply), tepi arah matahari disinari `#8a7a50` 42% (color dodge) |
| Dunia | tanpa garis hitam. Bahan bertekstur + normal map, langit berawan memantul di benda mengilap, bayangan lembut, sudut-sudut menggelap halus (AO) |
| Cahaya | matahari terarah + cahaya langit, preset di `cahaya.js` |
| Lensa | fov 42, latar buram, gerak cepat menyisakan motion blur |
| Warna akhir | film tonemap, saturasi 1,06, kontras 0,35, tepi gelap 0,3 |

## Tokoh
- Kepala besar bulat telur tanpa hidung, mata titik atau bulat putih, tangan dan kaki seperti selang. Tinggi 1,6 m, kepala sepertiga badan.
- Satu tokoh = satu warna baju utama yang tidak dipakai tokoh lain, supaya penonton langsung mengenalinya dari jauh. Baju pakai motif (garis, kawung, daun, kotak, bola-bola), bukan tulisan.
- Rambut tokoh utama selalu dari pustaka `rambut` (rb A-D) atau digambar dengan cara yang sama: massa menutup seluruh batok kepala, gumpalan searah dari pusar, sampai cambang dan tengkuk. Rambut yang cuma jambul di tengah terlihat jelek dan pernah ditolak.
- Alis harus selalu terlihat; di situlah ekspresinya.
- Tokoh lain boleh lebih sederhana (`hat: 'hair' | 'cap' | 'hijab' | 'bald'`), tapi pakaiannya bercerita: seragam, sarung, handuk di leher, gelas di tangan.

## Dunia
- Ukuran nyata dalam meter. Motor 1,1 m tingginya, mobil 1,7 m, pintu 2 m. Benda yang skalanya salah langsung terasa.
- Semua benda napak: alas di y = 0 (jalan) atau 0,12 (trotoar), orang di trotoar y = 0,12.
- Warna dunia agak kusam dan alami, warna tokoh lebih jenuh. Mata penonton jadi selalu ke tokoh.
- Lelucon kecil ditaruh di benda: plat nomor (`B 3 NGONG`), papan nama toko, papan bus (`KOTA JAYA - PUTAR BALIK`), pesan di papan proyek.
- Tidak ada merek asli atau logo.

## Komposisi 9:16
- Setiap gambar punya tiga lapis: sesuatu di depan yang buram (daun, papan, bahu orang, kap mobil), subjek yang tajam, latar yang dalam sampai ujung jalan dan langit. Latar kosong terlihat murahan.
- Layar sempit: pada jarak d meter, fov 42 hanya memuat lebar 0,43 d dan tinggi 0,77 d. Susun orang ke belakang, bukan berjajar ke samping.
- Dua shot berurutan tidak boleh punya ukuran DAN sudut yang sama.
- Muka dan lelucon di luar daerah subtitle (y 0,69-0,82). Kalau tidak bisa, pindahkan subtitlenya untuk baris itu.

## Kamera dan tempo
- Potongan tiap 1-2 detik, dan selalu ada yang bergerak: kamera, tokoh, atau keduanya.
- Gerak kamera punya alasan: menyentak dekat di kata kunci, mundur untuk mengungkap, naik seperti drone untuk skala, terkunci diam supaya perubahan terlihat.
- Tidak ada tokoh yang beku. Orang diam pun bernapas, berkedip, memindah tumpuan (otomatis lewat `m()`).

## Tulisan
- Subtitle: Lilita One kapital, putih, kata kunci kuning `#FFD92E`, garis `#14101c`, muncul memantul.
- Tulisan bunyi di dunia (TIN!, KLIK!): Lilita, `#ffd23a`, `#ffffff`, atau `#ff6a4a`. Satu per kejadian, sebentar saja.
- Balon ucapan: Fredoka, putih bergaris, kata yang sedang diucapkan merah `#e2303a`.

## Yang pernah ditolak (jangan diulang)
- Gerakan kaku, pose berubah tanpa ancang-ancang, tokoh diam seperti stiker.
- Rambut cuma di tengah kepala, kaos bertulisan, kumis atau poni yang menutupi ekspresi.
- Benda melayang atau salah ukuran, tangan tidak menyentuh yang dipegang.
- Kameo atau efek aneh yang dipaksakan padahal tidak ada di cerita. Tidak ada warna psikedelik.
- Lelucon yang penonton tidak akan paham dari gambarnya. Tes: kalau suaranya dimatikan, apakah masih terbaca?
- Momen puncak yang lewat begitu saja. Dikerubungi orang harus terasa: rapat, bertambah satu per satu, kamera ikut terdesak.
- Kembali ke gaya film-film awal: dunia bergaris hitam dengan cahaya datar.
