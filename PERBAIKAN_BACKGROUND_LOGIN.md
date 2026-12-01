# Perbaikan Background Login — SIMULATOR HARDWARE 3D V 1.0

Pembaruan ini menyelaraskan tampilan workbench 3D dekoratif pada halaman login dengan tampilan laboratorium utama.

Perubahan:
- Pencahayaan dikalibrasi ulang mengikuti renderer laboratorium utama agar meja, alas antistatis, motherboard, casing putih, dan komponen tidak tampak terlalu terang/pucat.
- Exposure renderer diturunkan dari 1.30 menjadi 1.12.
- Mengganti dinding polos dengan tekstur ruangan dan kisi kayu yang digunakan oleh simulator utama.
- Warna meja kayu oak, alas antistatis biru-abu, tray komponen, dan casing diselaraskan dengan palet simulator utama.
- Menyesuaikan kamera berdasarkan rasio layar agar komposisi lebih utuh pada desktop dan laptop.
- Mematikan fog dan mempertahankan latar hitam di luar model ruang kerja agar detail tetap tajam.
- Memperbaiki encoding tekstur warna untuk Three.js r128 (sRGB) serta mempertahankan anisotropic filtering.

Fitur login, WhatsApp admin, Environment Variables, sesi per tab, logo, dan backend tidak diubah.

Setelah memperbarui repository GitHub, biarkan Vercel membuat deployment Production baru. Jika hasil lama masih tersimpan di browser, lakukan hard refresh (Ctrl+Shift+R).
