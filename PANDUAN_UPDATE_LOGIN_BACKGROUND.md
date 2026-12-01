# Panduan Update Background Login — Render Lebih Tajam

Halaman login memakai latar hitam sinematik dan meja kerja 3D yang mengikuti susunan laboratorium utama. Versi pembaruan ini menajamkan seluruh adegan:

- Menghapus fog/depth blur dari scene Three.js.
- Menaikkan resolusi render hingga device pixel ratio 2 pada desktop dan 1,5 pada layar kecil.
- Memilih WebGL high-performance dengan antialiasing.
- Meningkatkan pencahayaan utama, fill light, dan exposure agar komponen lebih mudah dibedakan.
- Mengurangi lapisan gelap (overlay) di atas canvas sehingga meja dan komponen lebih terlihat.
- Menghilangkan blur kaca pada panel login dan catatan visual.
- Meningkatkan resolusi tekstur kayu meja serta anisotropic filtering model untuk memperjelas detail saat dilihat miring.
- Memperlambat rotasi dekoratif agar objek lebih mudah diamati dan tidak terasa kabur akibat gerakan.

File yang diperbarui: `templates/login.html` dan `static/js/textures_pbr.js`. Fungsi login, validasi kredensial, WhatsApp admin, serta sesi tidak diubah.

Untuk Vercel, unggah perubahan kedua file tersebut ke repository dan commit ke branch Production. Environment Variables yang telah diatur tidak perlu diubah.
