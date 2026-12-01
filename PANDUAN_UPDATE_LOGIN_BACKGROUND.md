# Update SIMULATOR HARDWARE 3D V 1.0

## Perubahan
- Halaman login menggunakan latar putih dan kartu login terang.
- Background meja kerja 3D memakai model motherboard, CPU, RAM, SSD, pendingin CPU, VGA, PSU, kabel, casing, dan monitor yang sudah ada.
- Seluruh meja dan komponennya berputar perlahan sebagai satu kesatuan. Tidak ada OrbitControls atau pointer input pada canvas dekoratif.
- Meja, kaki, alas antistatis, casing, dan monitor diposisikan dengan jarak vertikal positif agar tidak sengaja ditanam menembus meja/lantai.
- Kesalahan login 401 menampilkan pesan “Username atau password salah”.
- Tautan bantuan menampilkan teks “Hubungi Admin” dan ikon WhatsApp saja; nomor tidak ditampilkan pada antarmuka.
- Login dibuat per-tab: penanda `sessionStorage` dibuat setelah login, dihapus saat `pagehide`, dan server logout dikirim dengan `sendBeacon`/`fetch keepalive`. Tab baru atau tab yang dipulihkan tanpa penanda kembali ke halaman login.
- Cookie Flask bukan persistent cookie; menutup seluruh browser juga mengakhiri cookie sesi.

## Cara memperbarui project Vercel yang sudah ada
1. Ekstrak ZIP ini.
2. Unggah/replace isi folder proyek ke repository GitHub yang sama (root repository), khususnya `templates/login.html`, `templates/index.html`, `api/index.py`, dan `app.py`.
3. Commit ke branch yang terhubung dengan Production.
4. Tunggu deployment Vercel berstatus Ready. Environment Variables yang sudah diatur tetap digunakan; tidak perlu dibuat ulang.
5. Buka website, lakukan login. Tutup tab, lalu buka alamat yang sama di tab baru untuk memeriksa halaman login kembali.

## Catatan
- Three.js dan model tetap dimuat melalui CDN seperti versi sebelumnya; internet dibutuhkan agar background 3D realistis tampil. Jika CDN tidak tersedia, halaman menyediakan fallback ilustrasi meja isometrik.
- `pagehide` juga berjalan saat reload atau navigasi keluar halaman; akibatnya refresh halaman utama akan meminta login ulang. Ini merupakan konsekuensi dari mekanisme yang menjamin sesi tidak tertinggal setelah tab ditutup.
- Login admin tetap memerlukan `SIM_ADMIN_USER`, `SIM_ADMIN_PASSWORD`, dan `SIM_SESSION_SECRET` pada Environment Variables Vercel untuk Production.
- Tautan WhatsApp dibuat ke nomor kontak yang ditentukan pemilik aplikasi; nomor hanya tersimpan di atribut tautan, bukan ditampilkan pada layar.
