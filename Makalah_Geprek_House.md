# MAKALAH PENGEMBANGAN SISTEM INFORMASI 
**POINT OF SALE (POS) & ONLINE ORDERING "GEPREK HOUSE" BERBASIS WEB**

---

## DAFTAR ISI

**KATA PENGANTAR** ........................................................................................ i  
**DAFTAR ISI** ........................................................................................................ ii  

**BAB I PENDAHULUAN**  
1.1 Latar Belakang ............................................................................................ 1  
1.2 Rumusan Masalah ....................................................................................... 1  
1.3 Tujuan Penelitian ........................................................................................ 2  
1.4 Manfaat Penelitian ...................................................................................... 2  

**BAB II TINJAUAN PUSTAKA**  
2.1 Point of Sale (POS) .................................................................................... 3  
2.2 Web Application .......................................................................................... 3  
2.3 Framework Flask (Python) .......................................................................... 4  
2.4 Desain Antarmuka (Tailwind CSS) ............................................................. 4  

**BAB III METODOLOGI & IMPLEMENTASI SISTEM**  
3.1 Analisis Kebutuhan Sistem ......................................................................... 5  
3.2 Arsitektur Sistem ........................................................................................ 5  
3.3 Implementasi Fitur Client Mode (Pelanggan) ........................................... 6  
3.4 Implementasi Fitur Admin Mode (Kasir) ................................................... 7  
3.5 Keamanan Sistem (Autentikasi) ................................................................. 8  

**BAB IV PENUTUP**  
4.1 Kesimpulan .................................................................................................. 9  
4.2 Saran ........................................................................................................... 9  

**DAFTAR PUSTAKA** ......................................................................................... 10  

---
*Halaman Break*
---

## BAB I
## PENDAHULUAN

### 1.1 Latar Belakang
Di era digitalisasi saat ini, industri kuliner dituntut untuk beradaptasi dengan perkembangan teknologi informasi demi meningkatkan efisiensi dan kualitas pelayanan. Restoran berskala menengah ke bawah hingga menengah ke atas, seperti penyedia menu ayam geprek dan ayam goreng krispi, seringkali menghadapi kendala dalam pencatatan pesanan secara manual yang rentan terhadap *human error* dan lambatnya waktu respons dari dapur. 

"Geprek House" merupakan salah satu model bisnis kuliner yang membutuhkan solusi teknologi yang tepat guna. Untuk itu, dikembangkan sebuah aplikasi *Point of Sale* (POS) dan *Online Ordering* berbasis web. Aplikasi ini dirancang agar pelanggan dapat langsung memilih menu dan menempatkan pesanan (Client Mode), sementara kasir atau admin dapat menerima dan mengelola pesanan tersebut secara *real-time* (Admin Mode).

### 1.2 Rumusan Masalah
Berdasarkan latar belakang di atas, rumusan masalah dalam makalah ini adalah:
1. Bagaimana merancang antarmuka pemesanan makanan (Ayam Geprek) yang menarik dan responsif bagi pelanggan?
2. Bagaimana membangun sistem *dashboard* untuk kasir yang memfasilitasi pemantauan pesanan secara langsung (*real-time*)?
3. Bagaimana mengimplementasikan keamanan dan pemisahan hak akses antara pengunjung biasa dengan pengelola/kasir?

### 1.3 Tujuan Penelitian
Tujuan dari pembuatan sistem dan penyusunan makalah ini adalah:
1. Menghasilkan sistem pemesanan makanan (*online ordering*) berbasis web yang modern.
2. Membangun modul *Point of Sale* (POS) yang memudahkan pihak restoran mengelola status pesanan.
3. Menerapkan pengamanan rute akses menggunakan sistem *session login*.

### 1.4 Manfaat Penelitian
Manfaat dari sistem "Geprek House" ini adalah:
- **Bagi Restoran:** Mengurangi risiko kesalahan pencatatan pesanan, mempercepat alur kerja, dan memberikan data yang tersentralisasi.
- **Bagi Pelanggan:** Memberikan pengalaman pemesanan yang cepat, transparan (mengetahui total harga secara otomatis), dan interaktif.

---

## BAB II
## TINJAUAN PUSTAKA

### 2.1 Point of Sale (POS)
*Point of Sale* (POS) adalah titik di mana transaksi jual beli antara pelanggan dan penjual selesai. Pada era modern, POS berbentuk perangkat lunak yang tidak hanya menangani transaksi keuangan tetapi juga manajemen pesanan, pelacakan inventaris, dan pelaporan pendapatan. 

### 2.2 Aplikasi Berbasis Web (Web Application)
Aplikasi berbasis web adalah aplikasi yang diakses menggunakan peramban (*web browser*) melalui jaringan lokal maupun internet. Keunggulannya adalah pengguna tidak perlu melakukan instalasi di perangkat masing-masing, melainkan cukup membuka tautan URL (misalnya `http://127.0.0.1:5000`).

### 2.3 Framework Flask (Python)
Flask adalah kerangka kerja (*micro-framework*) berbasis bahasa pemrograman Python yang dirancang untuk membangun aplikasi web dengan cepat dan ringan. Flask sangat cocok untuk aplikasi skala kecil hingga menengah karena tidak memaksakan struktur *database* bawaan, sehingga pengembang bebas mendesain aplikasinya sendiri. Pada sistem Geprek House, Flask digunakan untuk mengendalikan logika *backend* dan *Application Programming Interface* (API).

### 2.4 Tailwind CSS
Tailwind CSS adalah *utility-first CSS framework* yang memungkinkan *developer* membangun desain khusus secara cepat langsung dari dokumen HTML. Pada proyek ini, Tailwind digunakan (via CDN) untuk menghasilkan desain estetis bergaya gelap (*dark mode*), responsif di layar HP maupun laptop, serta efek visual yang modern tanpa perlu menulis *file* CSS tradisional yang panjang.

---

## BAB III
## METODOLOGI & IMPLEMENTASI SISTEM

### 3.1 Analisis Kebutuhan Sistem
Sistem dibagi menjadi dua aktor utama:
1. **Pelanggan (Client):** Membutuhkan antarmuka untuk melihat katalog menu, menambah menu ke keranjang belanja, melihat total harga, dan mengirim pesanan.
2. **Kasir (Admin):** Membutuhkan halaman tertutup untuk melihat pesanan yang baru masuk, serta tombol aksi untuk memperbarui status ("Diproses", "Selesai", "Dibatalkan").

### 3.2 Arsitektur Sistem
Sistem ini menggunakan arsitektur *Client-Server*:
- **Frontend:** Menggunakan HTML5, JavaScript (Vanilla), dan Tailwind CSS.
- **Backend:** Menggunakan Python (Flask) dengan *in-memory data structure* (`list` dan `dictionary`) sebagai penyimpan data sementara (pengganti *database* untuk *prototype*).
- **GUI Manager:** Sistem dibungkus menggunakan antarmuka desktop (Tkinter) melalui `Start-GeprekHouse.bat` agar server mudah dinyalakan/dimatikan oleh orang awam tanpa harus mengerti perintah terminal.

### 3.3 Implementasi Fitur Client Mode (Pelanggan)
Halaman utama (`index.html`) dirancang dengan elemen visual yang menggugah selera (warna merah, jingga, dan emas). Pelanggan dapat:
- Melihat menu yang dibagi berdasarkan kategori (Signature Ayam Geprek, Crispy Fried Chicken, Sides, Drinks).
- Menggunakan fitur Keranjang Belanja interaktif (dinamis menggunakan JavaScript).
- Sistem menghitung Subtotal, Biaya Layanan (5%), dan Total Harga secara otomatis.

### 3.4 Implementasi Fitur Admin Mode (Kasir)
Halaman `/admin` melayani kebutuhan staf restoran:
- **Dashboard Real-Time:** Menarik data pesanan terbaru melalui AJAX (*fetch API*) setiap 5 detik.
- **Kartu Pesanan:** Menyajikan detail pesanan berupa ID, nama pelanggan, meja, daftar rincian makanan, dan total tagihan.
- **Aksi Pembaruan:** Memungkinkan kasir menekan tombol "Selesai" untuk menandakan pesanan siap saji, atau "Dibatalkan" jika stok habis.

### 3.5 Keamanan Sistem (Autentikasi)
Untuk mencegah pengunjung biasa mengakses data pesanan atau mengacak-acak status:
1. **Sistem Sesi (*Session*):** Diimplementasikan melalui fitur `flask.session` dengan sebuah `secret_key`.
2. **Halaman Login (`login.html`):** Rute `GET /admin` akan dialihkan (*redirect*) ke `/login` jika sesi kasir belum terdaftar.
3. **API Protection:** Rute `PATCH /api/orders/<id>` memverifikasi status sesi. Jika sesi invalid, server merespons dengan HTTP Status 401 (*Unauthorized*).

---

## BAB IV
## PENUTUP

### 4.1 Kesimpulan
Pembangunan aplikasi Geprek House POS dan *Online Ordering* membuktikan bahwa sebuah kerangka kerja ringan seperti Flask (Python) apabila dipadukan dengan desain *frontend* modern (Tailwind CSS) dapat menghasilkan solusi teknologi yang solid dan cepat. Pemisahan mode Client dan Admin yang diamankan dengan *session authentication* menjamin alur proses bisnis dari meja pemesan ke meja kasir berjalan efisien, aman, dan minim kesalahan.

### 4.2 Saran
Pengembangan lebih lanjut dari aplikasi ini sebaiknya mencakup:
1. Penggunaan *Database* permanen (seperti SQLite, MySQL, atau PostgreSQL) agar data pesanan tidak hilang ketika server dimatikan.
2. Integrasi ke Payment Gateway untuk memfasilitasi pembayaran *cashless* (seperti QRIS atau E-Wallet).
3. Penambahan fitur cetak struk otomatis (terhubung ke *Thermal Printer*) untuk kasir.

---

## DAFTAR PUSTAKA
1. Grinberg, M. (2018). *Flask Web Development: Developing Web Applications with Python*. O'Reilly Media.
2. Wathan, A. (2020). *Tailwind CSS Documentation*. Diakses dari https://tailwindcss.com/docs
3. Python Software Foundation. (2024). *Python 3.9 Documentation*. Diakses dari https://docs.python.org/3.9/
4. Dokumentasi Internal, Kode Sumber Aplikasi "Geprek House POS". (2024).
