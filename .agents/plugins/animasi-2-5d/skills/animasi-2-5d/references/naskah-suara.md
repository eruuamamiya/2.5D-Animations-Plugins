# Naskah dan voice over

## Ide
Beri 5-10 ide bernomor. Tiap ide: judul, kalimat pertama yang diucapkan, kejutan di akhir, dan 2-3 gambar puncaknya. Yang cocok untuk gaya ini:
- Pengalaman yang semua orang kenal, didorong sampai tidak masuk akal (nontonin galian sampai satu kota macet).
- Ada sebab-akibat yang bisa DILIHAT dan membesar: satu orang, tiga orang, satu kota.
- Satu tokoh utama yang gampang dikenali. "Kamu" bekerja paling baik karena penonton jadi pelakunya.
- Kejutan terakhir muncul di gambar, bukan di penjelasan.
- Aman: tidak menertawakan orang nyata, suku, agama, atau musibah. Kalau mengaku fakta, periksa dulu; kalau cerita rakyat, sebut "katanya".

## Naskah
Panjang: 2,2-2,5 kata per detik untuk bahasa Indonesia. 30 detik = 70 kata, 45 detik = 105, 60 detik = 135.

| Bagian | Isi | Panjang |
|---|---|---|
| Kail | kejadian paling aneh, langsung, tanpa pembukaan. Kalau bisa menyalahkan penonton | 1 kalimat, 2-4 detik |
| Mundur | bagaimana mulainya, sepele | 1-2 kalimat |
| Membesar | 3-5 langkah, tiap langkah lebih parah dari sebelumnya | separuh naskah |
| Belokan | mendadak sepi, atau ternyata masalahnya lain | 1-2 kalimat |
| Penutup | pertanyaan yang gampang dijawab di komentar, dan menyambung ke kail supaya videonya looping | 1 kalimat |

Aturan menulis:
- Bahasa lisan: "udah", "nggak", "dibiarin", "gitu aja". Kalimat 4-12 kata. Baca keras-keras; kalau tersandung, ubah.
- Kata kerja yang bisa digambar: ngerem, turun, ikut berdiri, ditinggal. Hindari kata sifat dan penjelasan perasaan.
- Koma = jeda pendek, titik = jeda panjang, titik tiga = menahan. Ini menentukan potongan gambar.
- Jangan menjelaskan lelucon yang sudah terlihat di gambar.
- Tidak ada "jangan lupa like dan subscribe".
- Angka ditulis dengan huruf.

Beri dua versi kalau diminta naskah dari nol: satu bercerita santai, satu lebih cepat dan nyelekit. Sebutkan mana yang lebih cocok dan alasannya.

Contoh naskah yang sudah jadi film: `assets/contoh/galian/naskah.txt`. Lihat polanya: kail ("Gara-gara kamu, satu kota berhenti total"), mundur ("Padahal kamu cuma lagi jalan santai"), membesar (pemotor, mobil dua kilo, sopir bus), belokan ("Suara klakson berhenti, bukan karena lancar"), penutup ("kamu bakal ikut nontonin apa nggak?").

## Rekaman
Suara sendiri atau ElevenLabs. Setelan ElevenLabs yang dipakai film-film contoh:

| Film | Suara | Model | Stability | Similarity |
|---|---|---|---|---|
| Galian, Kena Hihu | Vik - Expressive Indonesian narrator | v4 | 50 | 75 |
| Ukuran Burung | Bunty - Punchy, Crisp and Reel King | v4 | 45 | 75 |
| Iuran Kucing | Fikry - Soft Indonesian | v4 | 45 | 75 |
| Tuan Kembung | Faishol - Warm Indonesian Narrator | v4 | 45 | 75 |
| Freekitiew | Rudi - Calm, Dark Horror Storyteller | v4 | 45 | 75 |

Pengguna yang belum pernah membuat suara diberi petunjuk ini, disesuaikan dengan naskahnya:

> 1. Buka elevenlabs.io, masuk, lalu pilih Text to Speech.
> 2. Pilih suara **Vik - Expressive Indonesian narrator**, Stability 50, Similarity 75. Kalau suaranya tidak ada di akunmu, pilih narator Indonesia lain yang ekspresif.
> 3. Tempel naskah di bawah ini persis seperti adanya, lalu buat dan dengarkan. Kalau ada kata yang aneh, ulangi.
> 4. Unduh MP3-nya, jangan dipotong, lalu kirim ke sini.
>
> Tidak punya ElevenLabs? Rekam suaramu sendiri pakai HP di ruangan yang sepi, bacakan naskahnya sekali jalan, lalu kirim berkasnya.

Ekspor MP3 tanpa musik. Jangan memotong jedanya; jeda itu tempat lelucon. Kalau ada bunyi khusus di jeda (seperti meme), sisakan 1-1,5 detik kosong.

Minta naskah akhir yang persis dibacakan. Kalau pemilik film hanya memberi VO, tulis dulu transkripnya dengan `alat/dengar.py`, lalu minta dicek.

## Setelah VO datang
VO tidak diubah sama sekali, sekecil apa pun. Gambarnya yang menyesuaikan.
