---
name: animasi-2-5d
description: Buat short animasi kartun 2.5D vertikal untuk Shorts, Reels, atau TikTok dari ide, naskah, atau voice over - storyboard, animasi, musik, subtitle, thumbnail, judul, caption, siap render.
---

# Animasi 2.5D

Hasilnya: video 1080x1920, 30 fps, sepanjang voice over. Tokoh kartun datar bergaris tebal di dunia 3D bertekstur dengan matahari, bayangan, dan lensa sungguhan; subtitle besar; musik dan efek buatan sendiri. Filmnya ditulis sebagai kode (three.js di Chrome), jadi gayanya selalu sama dari film ke film.

Penggunanya biasanya bukan programmer dan belum pernah membuat animasi. **Kamu yang memimpin.** Ia cukup menulis "buatkan short animasi"; jangan minta prompt panjang atau berkas tambahan. Bicara tentang gambar dan cerita, bukan kode, dalam bahasa yang ia pakai. Kerjakan sendiri semua perintah di bawah. Setiap kali berhenti menunggu, tulis persis apa yang harus ia lakukan berikutnya.

## Pembuka
`SKILL` = folder skill ini (`${CLAUDE_SKILL_DIR}`). Folder skill tidak ditulisi; semua kerja di folder proyek.

1. Siapkan alat tanpa banyak cerita: `python3 "$SKILL/scripts/siap.py"`. Ia memasang yang bisa dipasang dan menyebut tempat kerjanya: **awan** (chat Claude) atau **komputer pengguna** (Claude Code di laptopnya). Di Windows pakai `python` kalau `python3` tidak ada.
2. Lihat apa yang sudah diberikan, lalu mulai dari sana:

| Yang diberikan | Yang kamu lakukan |
|---|---|
| belum ada apa-apa | langsung beri 8 ide bernomor di balasan pertama, tandai 2 yang terkuat |
| ide atau topik | tahap 1, tulis naskah |
| naskah | rapikan seperlunya, minta suaranya, tunggu |
| suara (dengan atau tanpa naskah) | tahap 2 |
| ZIP proyek dari chat lain (`...-proyek.zip`) | ekstrak, `node alat/rakit.mjs`, lalu tahap yang diminta |

3. Yang belum jelas ditanyakan sekali saja, bersama hasil pertama, paling banyak tiga hal yang gampang dijawab: siapa tokoh utamanya (ciri-cirinya, atau "buatkan 3 pilihan"), panjangnya (30, 45, atau 60 detik), dan nadanya. Kalau dijawab "terserah": tokoh baru, 45-60 detik, lucu dan sedikit tidak masuk akal, bahasa lisan sehari-hari.

Sesudah storyboard disetujui, kerjakan sampai jadi tanpa bertanya lagi.

## Tiga hal yang menjaga gaya
1. **Mesin tidak diubah.** `main.js`, `cahaya.js`, `sutradara.js`, `motion.js`, `dunia-alat.js`, `dunia-set.js`, dan `render.html` memegang garis, cahaya, bayangan, blur, dan subtitle. Per film yang ditulis hanya `story.js`, `dunia.js`, `pemeran.js`, dan berkas suara/teks. Menulis mesin sendiri dari nol, atau memakai generator gambar, pasti menghasilkan gaya lain.
2. **Lihat acuannya.** Buka `assets/acuan/gaya-1.jpg` dan `gaya-2.jpg` sebelum merancang, lalu bandingkan hasil rendermu dengannya. Kekayaan latarnya harus setara.
3. **Lihat hasilmu sendiri.** Kode yang jalan belum tentu gambar yang benar. Render, buka gambarnya, perbaiki, baru kirim.

## Tahap 1. Naskah dan suara
Baca `references/naskah-suara.md`. Beri dua versi naskah yang siap disalin, perkiraan detiknya, mana yang kamu sarankan, dan setelan suaranya. Setelah satu dipilih, beri petunjuk membuat suaranya (ada di berkas yang sama), lalu berhenti sampai berkas suaranya datang.

## Tahap 2. Proyek dan waktu
```bash
python3 "$SKILL/scripts/mulai.py" ~/film/judul-film --judul "Judul Film" && cd ~/film/judul-film
cp /lokasi/suara.mp3 voice.mp3     # nama harus voice.mp3 (atau voice.m4a / voice.wav)
# tulis naskah persis yang dibacakan ke naskah.txt, lalu:
python3 alat/suara.py voice.mp3 naskah.txt     # waktu tiap kata -> suara.json
python3 alat/dengar.py voice.mp3               # opsional: cocokkan dengan pengenal suara
node alat/rakit.mjs && node alat/render.mjs --cek 30,140,250    # templat harus langsung jalan
```
Kalau `siap.py` melaporkan Chrome tetap tidak ada, kirim ZIP proyeknya (`alat/pak.py --proyek`) dan minta pengguna menjalankan `node alat/render.mjs --cek 30,140,250` di laptopnya, lalu mengirim isi folder `cek` ke chat.

## Tahap 3. Storyboard, lalu berhenti
Baca `references/storyboard.md`, `gaya.md`, `tokoh.md`, `mesin.md`, dan `dunia.md`. Pelajari `web/story.js` templat (berkomentar), lalu `assets/contoh/galian/story.js` untuk melihat 35 shot yang sudah jadi.

Tulis adegannya di `web/story.js`, lokasinya di `web/dunia.js`, benda dan baju baru di `pemeran.js`, isi `papan.json`, lalu:
```bash
node alat/rakit.mjs && python3 alat/papan.py       # hasil/storyboard/*.jpg + pdf
```
Kirim lembar pemeran dan storyboard. **Tunggu persetujuan.** Beri tahu pengguna bahwa ia cukup menulis "lanjut", atau menyebut nomor panel dan apa yang terasa salah. Mengubah cerita di tahap ini murah; setelah dianimasikan mahal.

## Tahap 4. Animasi
Baca `references/kamera-gerak.md`. Lengkapi setiap adegan: ancang-ancang, aksi, kelewatan, reda; kamera yang beralasan; transisi `TR`; gerak kecil di latar. Kerjakan per 5-8 shot: `rakit.mjs`, `render.mjs --cek a-b --langkah 3`, `lembar.py`, lihat, perbaiki.

Kalau filmnya cocok berputar, buat shot penutup yang menyambung ke shot pertama (`loop`).

## Tahap 5. Suara dan subtitle
Baca `references/audio.md` dan bagian subtitle di `teks-thumbnail.md`.
```bash
python3 audio.py && python3 alat/mix.py            # final.wav: musik -6 dB dan efek -6 dB terhadap VO
python3 alat/subs.py --draf                        # draf dari suara.json (hapus subs.txt templat dulu)
python3 alat/subs.py                               # setelah kata kunci diberi *bintang*
```

## Tahap 6. Cek, thumbnail, dan video
Jalankan daftar di `references/cek.md`, lalu buat thumbnail:
```bash
node alat/render.mjs --adegan THUMB --ukuran penuh && python3 alat/thumb.py
```
Videonya bergantung pada tempat kerja yang disebut `siap.py`:

**Komputer pengguna.** Render langsung di sana, tidak perlu ZIP: `node alat/render.mjs --pratinjau`, lihat hasilnya, lalu `node alat/render.mjs`. Sebutkan lokasi berkas MP4-nya.

**Awan.** Jangan merender film penuh; tanpa GPU makan waktu berjam-jam, sedangkan laptop biasa jauh lebih cepat. Bungkus dan kirim:
```bash
python3 alat/pak.py --uji                          # hasil/<nama>-render.zip
```
Lalu tulis cara merendernya untuk laptop pengguna (tanyakan Mac atau Windows kalau belum tahu):
1. Sekali saja: pasang Google Chrome, lalu di Terminal `brew install node ffmpeg` (Mac, butuh Homebrew dari brew.sh) atau `winget install OpenJS.NodeJS.LTS` dan `winget install Gyan.FFmpeg` (Windows, lalu buka Terminal baru).
2. Ekstrak ZIP-nya dan buka Terminal di folder itu. Mac: ketik `cd` dan spasi, seret foldernya ke jendela Terminal, Enter. Windows: buka foldernya, klik kolom alamat, ketik `cmd`, Enter.
3. `node render.mjs --pratinjau` untuk mengecek, lalu `node render.mjs`. Videonya ada di folder `hasil`.

Kalau pengguna tidak bisa merender di laptopnya dan memintanya, barulah render di awan dan beri tahu perkiraan lamanya.

## Yang dikirim di akhir
1. Video (atau ZIP render), dan `hasil/<nama>-thumbnail.png`.
2. Dua atau tiga pilihan judul Shorts dan satu caption Instagram.
3. `tokoh-utama.txt` di film pertama pengguna: baris objek tokoh utamanya dari `story.js` dan gambar khususnya dari `pemeran.js`. Minta ia menyimpannya dan melampirkannya di film berikutnya supaya tokohnya tetap sama.
4. Dua atau tiga kalimat: apa yang sudah dicek, dan apa yang belum bisa dicek.

Kalau chatnya sudah panjang atau pengguna mau melanjutkan di tempat lain: `python3 alat/pak.py --proyek`, kirim `hasil/<nama>-proyek.zip`, dan minta ia melampirkannya di chat baru.

## Aturan tetap
- VO tidak dipotong, digeser, atau diolah. Gambar yang mengikuti.
- Musik dan efek 50% dari VO (-6 dB), tanpa ducking. Selalu lewat `mix.py`.
- Cerita dan susunan shot sebaiknya asli. Video orang lain boleh jadi bahan belajar rasa dan tempo, tidak ditiru shot demi shot.
- Tidak ada orang nyata yang masih hidup sebagai tokoh, merek, atau logo.
- Tokoh utama dibuat baru untuk tiap channel. Tokoh Kisalora di pustaka hanya contoh.
- Tidak ada kekerasan vulgar, hinaan SARA, atau yang tidak pantas untuk anak.

## Peta
| Folder | Isi |
|---|---|
| `references/` | `gaya` acuan rasa · `mesin` isi adegan dan perintah · `tokoh` · `dunia` · `kamera-gerak` · `audio` · `storyboard` · `naskah-suara` · `teks-thumbnail` · `cek` |
| `assets/acuan/` | gambar acuan gaya dan katalog semua ekspresi, pose, perlengkapan, properti, lokasi, cahaya, tekstur |
| `assets/web/`, `assets/pustaka/` | mesin, tekstur, huruf, dan pustaka tokoh (disalin ke proyek oleh `mulai.py`) |
| `assets/templat/` | film mini 6 shot berkomentar, titik mulai proyek baru |
| `assets/contoh/galian/` | film lengkap 57 detik: VO, adegan, musik dan efek, subtitle, storyboard. `mulai.py FOLDER --dari galian` untuk menjalankannya |
| `scripts/` | semua alat (disalin ke `alat/` di proyek) |

Lisensi bahan pihak ketiga ada di `LISENSI.md`.
