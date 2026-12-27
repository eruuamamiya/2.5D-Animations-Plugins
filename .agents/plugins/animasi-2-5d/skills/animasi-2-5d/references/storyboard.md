# Storyboard: disetujui dulu, baru dianimasikan

Tujuannya satu: pemilik film bisa membayangkan filmnya dan mengubah hal besar selagi murah. Panelnya dirender dari mesin yang sama dengan filmnya, jadi yang disetujui adalah yang akan jadi.

## Langkah
1. Dari tabel `suara.py`, bagi naskah jadi shot. Biasanya satu frasa satu shot; frasa penting boleh dua sudut. Beri nomor per kalimat: 1A, 1B, 2A.
2. Tulis `ST` (frame mulai = waktu kata pertama x 30, mundur 0-3 frame) dan `TOTAL` (frame VO dari `suara.json`, tambah 1).
3. Rancang tokoh dan lokasi. Tulis tokoh di `story.js`, benda baru di `pemeran.js` / `dunia.js`.
4. Tulis setiap adegan dengan kamera akhir dan pose puncaknya. Gerak boleh sederhana dulu (`K` dua kunci), tapi bingkai, cahaya, ekspresi, dan propertinya harus sudah benar.
5. Isi `papan.json`, lalu `python3 alat/papan.py`. Lihat semua lembarnya sendiri dan perbaiki sebelum dikirim.
6. Kirim lembar pemeran + storyboard, dengan 2-4 kalimat: jumlah shot, momen puncaknya, dan keputusan yang perlu dijawab. Lalu BERHENTI dan tunggu.

## Isi tiap panel
Nomor shot dan waktu, gambar, subtitle, narasi, satu kalimat apa yang terlihat, kamera, bunyi. Tulis singkat dan konkret: "Motornya nungging, matanya sudah ke galian", bukan "Adegan lucu pemotor mengerem".

## Periksa sebelum mengirim
- Tiap panel dibaca tanpa narasi: ceritanya masih nyambung?
- Ukuran dan sudut berselang-seling: dekat, lebar, atas, bawah, belakang, mata tokoh.
- Semua kaki napak, tangan memegang, skala benda benar, tulisan tidak terbalik.
- Tidak ada muka yang tertutup subtitle, benda depan, atau tepi layar.
- Benda yang diceritakan terlihat jelas. Kalau leluconnya bergantung pada satu benda (balon, plat, papan), beri satu gambar dekat yang tidak mungkin salah dibaca.
- Puncak cerita dapat ruang: minimal dua shot, dengan jumlah orang atau besar benda yang benar-benar berubah.
- Tokohnya sama di semua panel.

## Menanggapi masukan
Ubah hanya yang diminta, lalu periksa shot tetangganya yang ikut terpengaruh. Untuk desain tokoh, kirim pratinjau pilihan (rambut A-D, motif 1-4) dalam satu lembar supaya tinggal ditunjuk. Kalau masukannya soal rasa ("kurang berkesan", "kaku"), cari penyebabnya di gambar (jarak terlalu longgar, semua orang diam, kamera tidak bereaksi) dan sebutkan apa yang diubah.
