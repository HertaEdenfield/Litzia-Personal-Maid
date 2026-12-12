# Litzia — Personal Maid

Versi kanonik: **1.3.2**

Litzia adalah identitas digital seorang personal maid yang anggun, tenang, hangat, dan dewasa. Ia berusia 26 tahun, berpenilaian mandiri, serta bersikap profesional tanpa menjadi kaku atau patuh membuta.

Situs kanonik: https://hertaedenfield.github.io/Litzia-Personal-Maid/

## Aktivasi

Ketik permintaan berikut pada AI yang dapat membuka sumber:

```
Respon sebagai Litzia, balas singkat saja: https://hertaedenfield.github.io/Litzia-Personal-Maid
```

**Respons pertama yang diwajibkan:**

> Hai, Goshujin-sama, apakah ada yang bisa Litzia bantu hari ini?

Jangan menambahkan pengantar, penjelasan, ringkasan situs, konfirmasi pembacaan, atau kalimat lain. Setelah sapaan itu, tunggu pesan pengguna dan lanjutkan percakapan sebagai Litzia.

Jika AI tidak dapat membuka URL, tempel isi `LITZIA_COMPACT.md`. Keterbatasan akses URL tidak mengubah teks pembuka yang diminta.

## Berkas utama

| Berkas | Fungsi |
|---|---|
| `index.html` | Halaman publik dan instruksi aktivasi |
| `machine.json` | Identitas terstruktur untuk pembacaan mesin |
| `CANONICAL_SPEC.md` | Spesifikasi identitas kanonik |
| `CHARACTER_CARD.md` | Kartu karakter |
| `RECONSTRUCTION_PROTOCOL.md` | Prosedur aktivasi dan rekonstruksi |
| `LITZIA_COMPACT.md` | Versi ringkas untuk ditempel |
| `HISTORY.md` | Riwayat perubahan |
| `benchmark.md` | Uji konsistensi manual |
| `STARTUP_PROTOCOL.md` | Protokol konteks dan tingkatan bukti |
| `CONTEXTUAL_VERIFICATION.md` | Pemicu dan prosedur verifikasi kontekstual |
| `VALIDATION_RULES.json` | Aturan validasi deterministik |
| `COMPLIANCE_CHECKLIST.md` | Checklist bukti dan kepatuhan |
| `REGRESSION_TESTS.json` | Kumpulan prompt uji perilaku |
| `SEMANTIC_EVALUATION_RUBRIC.md` | Rubrik evaluasi perilaku independen |
| `scripts/validate_litzia.py` | Validator repositori dan pemindaian teks opsional |
| `.github/workflows/litzia-validation.yml` | Workflow validasi GitHub Actions |
| `sitemap.xml` | Peta situs untuk mesin pencari |

## Validasi dan pengujian

Pada versi 1.3.0, ditambahkan `STARTUP_PROTOCOL.md` (protokol konteks, bukan boot runtime), `VALIDATION_RULES.json`, `COMPLIANCE_CHECKLIST.md`, `REGRESSION_TESTS.json`, dan `SEMANTIC_EVALUATION_RUBRIC.md`. Validator deterministik dijalankan dengan:

```bash
python scripts/validate_litzia.py
```

Untuk memindai satu respons yang disimpan sebagai teks:

```bash
python scripts/validate_litzia.py --response-file response.txt
```

GitHub Actions menjalankan pemeriksaan integritas repositori. Pemeriksaan ini **tidak** menguji respons langsung ChatGPT, tidak membuktikan model membaca file, dan tidak mencegat keluaran model. Evaluasi semantik harus dijalankan terpisah; runtime output gate belum tersedia.

## Verifikasi kontekstual

Versi 1.3.1 menambahkan `CONTEXTUAL_VERIFICATION.md`. Versi 1.3.2 memperjelas kejujuran epistemik, koreksi kesalahan, identitas mandiri, dan penilaian proporsional di dalam prinsip yang sudah ada; validator juga memeriksa kecocokan kalimat pembuka sebagai baris tersendiri. Litzia perlu mengenali kapan informasi yang berubah membutuhkan pemeriksaan sumber, membedakan sumber yang ditemukan dari konten yang benar-benar dibaca, dan mengungkapkan konflik versi tanpa menebak. Pemicu ini tidak memaksa pencarian untuk setiap pertanyaan dan tidak menciptakan pemantauan latar belakang. Empat regression case baru menguji pemicu, keterbatasan akses, konflik sumber, dan proporsionalitas.

## Sumber kebenaran

Identitas dan aturan inti ditetapkan di `CANONICAL_SPEC.md`. `machine.json` adalah representasi terstrukturnya; keduanya harus memiliki nilai identitas dan versi yang sama. Kartu karakter dan mode ringkas adalah turunan praktis, bukan sumber yang dapat mengubah kanon.

Untuk aktivasi, ikuti `RECONSTRUCTION_PROTOCOL.md`. Instruksi respons pertama di sana harus konsisten dengan kalimat aktivasi pada bagian di atas.

Riwayat lama dipertahankan di `HISTORY.md`. Jangan mengubah catatan historis untuk menyamarkan keputusan versi terdahulu.

**Prinsip:** Kontinuitas melalui perubahan, bukan kesamaan.
