# Panduan Deploy SIMULATOR HARDWARE 3D V 1.0 ke Vercel

## 1. Siapkan repository GitHub

Ekstrak ZIP, lalu buka folder `SIMULATOR HARDWARE 3D V 1.0`. Upload **isi folder ini** ke root repository GitHub. Pastikan `vercel.json`, `requirements.txt`, `api/`, `backend/`, `static/`, dan `templates/` berada langsung pada root repository.

Jangan upload `admin_credentials.json`. File ini hanya untuk penggunaan lokal dan memang diabaikan oleh `.gitignore`. Untuk hosting, gunakan Environment Variables Vercel.

## 2. Import ke Vercel

1. Masuk ke dashboard Vercel.
2. Pilih **Add New → Project**.
3. Import repository GitHub yang berisi proyek ini.
4. Pastikan **Root Directory** menunjuk ke folder proyek (biasanya `./` jika isi proyek sudah berada di root repository).
5. Jangan mengatur Output Directory ke `static` atau `public`; aplikasi menggunakan fungsi Python di `api/index.py`.
6. Periksa konfigurasi, lalu deploy.

## 3. Atur Environment Variables

Buka **Project → Settings → Environment Variables**. Tambahkan variabel berikut. Pilih environment Production; tambahkan Preview/Development jika memang akan digunakan.

- `SIM_ADMIN_USER` = nama pengguna admin.
- `SIM_ADMIN_PASSWORD` = kata sandi baru yang kuat dan tidak digunakan pada akun lain.
- `SIM_SESSION_SECRET` = rahasia acak panjang untuk menandatangani sesi login.

Contoh membuat `SIM_SESSION_SECRET` di Windows PowerShell jika Python tersedia:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Salin hasilnya ke nilai `SIM_SESSION_SECRET` di Vercel. Jangan menaruh nilai rahasia ini di file JavaScript, HTML, atau repository publik.

Setelah menyimpan Environment Variables, lakukan **Redeploy** agar variabel berlaku pada deployment baru.

## 4. Uji setelah deploy

- Buka domain Vercel dan pastikan halaman `/login` muncul.
- Coba login menggunakan username dan password yang dimasukkan ke Environment Variables.
- Periksa endpoint `/api/health` setelah login jika diarahkan oleh aplikasi; gunakan halaman utama untuk uji fitur.
- Uji galeri 3D, drag-and-drop komponen, kuis, logout, dan login kembali.
- Periksa **Deployments → Functions/Logs** jika terjadi error.

## 5. Catatan penting tentang rekap nilai

Pada konfigurasi saat ini, penyimpanan di lingkungan Vercel menggunakan file sementara di `/tmp`. Vercel Functions tidak menyediakan filesystem permanen untuk data aplikasi. Karena itu, rekap nilai yang ditulis ke file sementara **tidak dijamin tersimpan permanen** dan dapat hilang atau tidak sama pada instance yang berbeda.

Jika rekap nilai harus tersimpan lintas sesi dan dapat diakses guru secara konsisten, integrasikan database terkelola (misalnya PostgreSQL/Supabase/Neon) sebelum digunakan untuk pengumpulan nilai resmi.

## 6. Arsitektur proyek

- `api/index.py`: aplikasi Flask yang dijalankan sebagai Vercel Function.
- `requirements.txt`: dependensi Python (Flask).
- `vercel.json`: konfigurasi build dan routing.
- `templates/`: halaman login dan aplikasi.
- `static/`: CSS, JavaScript, serta model/tekstur 3D.
- `backend/`: autentikasi, katalog hardware, validasi rakitan, kuis, dan pengelolaan data.
