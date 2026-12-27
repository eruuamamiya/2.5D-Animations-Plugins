#!/usr/bin/env python3
"""Buat folder proyek film baru dari skill ini.
  python3 scripts/mulai.py FOLDER --judul "Judul Film"            mulai dari templat (film mini 6 shot, langsung bisa dirender)
  python3 scripts/mulai.py FOLDER --dari galian                   salinan contoh film lengkap
Isi proyek berdiri sendiri: mesin, pustaka tokoh, alat, dan berkas film. Folder skill tidak pernah diubah."""
import argparse, json, re, shutil, sys
from pathlib import Path
SKILL = Path(__file__).resolve().parent.parent; A = SKILL / 'assets'
ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--judul'); ap.add_argument('--dari', default='templat'); a = ap.parse_args()
P = Path(a.folder).expanduser().resolve(); asal = A / 'templat' if a.dari == 'templat' else A / 'contoh' / a.dari
if not asal.is_dir(): sys.exit('Contoh tidak dikenal. Pilihan: templat ' + ' '.join(d.name for d in (A / 'contoh').iterdir() if d.is_dir()))
if (P / 'web').exists(): sys.exit(f'{P} sudah berisi proyek. Pilih folder lain.')
shutil.copytree(A / 'web', P / 'web', dirs_exist_ok=True); shutil.copytree(A / 'pustaka', P / 'pustaka', dirs_exist_ok=True)
shutil.copytree(SKILL / 'scripts', P / 'alat', dirs_exist_ok=True, ignore=shutil.ignore_patterns('mulai.py', '__pycache__'))
for f in asal.iterdir():
    if f.is_file(): shutil.copy(f, P / 'web' / f.name if f.name in ('story.js', 'dunia.js') else P / f.name)
for p in [P, *P.rglob('*')]: p.chmod(p.stat().st_mode | (0o700 if p.is_dir() else 0o600))    # folder skill sering hanya-baca; salinannya harus bisa ditulis
judul = a.judul or (json.loads((asal / 'proyek.json').read_text())['judul'] if (asal / 'proyek.json').exists() else P.name)
nama = re.sub(r'[^a-z0-9]+', '-', judul.lower()).strip('-') or 'film'
(P / 'proyek.json').write_text(json.dumps({'judul': judul, 'nama': nama}, ensure_ascii=False)); [(P / d).mkdir(exist_ok=True) for d in ('cek', 'hasil')]
print(f'Proyek "{judul}" siap di {P}\nLangkah pertama: cd "{P}" && node alat/rakit.mjs && node alat/render.mjs --cek 0,40,90')
