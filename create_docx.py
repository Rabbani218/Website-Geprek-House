import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()

    # Cover
    title = doc.add_heading('MAKALAH PENGEMBANGAN SISTEM INFORMASI', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('POINT OF SALE (POS) & ONLINE ORDERING "GEPREK HOUSE" BERBASIS WEB', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()

    # Daftar Isi
    doc.add_heading('DAFTAR ISI', level=1)
    
    toc = [
        ("KATA PENGANTAR", "i"),
        ("DAFTAR ISI", "ii"),
        ("\nBAB I PENDAHULUAN", ""),
        ("1.1 Latar Belakang", "1"),
        ("1.2 Rumusan Masalah", "1"),
        ("1.3 Tujuan Penelitian", "2"),
        ("1.4 Manfaat Penelitian", "2"),
        ("\nBAB II TINJAUAN PUSTAKA", ""),
        ("2.1 Point of Sale (POS)", "3"),
        ("2.2 Web Application", "3"),
        ("2.3 Framework Flask (Python)", "4"),
        ("2.4 Desain Antarmuka (Tailwind CSS)", "4"),
        ("\nBAB III METODOLOGI & IMPLEMENTASI SISTEM", ""),
        ("3.1 Analisis Kebutuhan Sistem", "5"),
        ("3.2 Arsitektur Sistem", "5"),
        ("3.3 Implementasi Fitur Client Mode", "6"),
        ("3.4 Implementasi Fitur Admin Mode", "7"),
        ("3.5 Keamanan Sistem (Autentikasi)", "8"),
        ("\nBAB IV PENUTUP", ""),
        ("4.1 Kesimpulan", "9"),
        ("4.2 Saran", "9"),
        ("\nDAFTAR PUSTAKA", "10")
    ]
    
    for text, page in toc:
        p = doc.add_paragraph()
        p.add_run(text).bold = ("BAB" in text or "DAFTAR" in text or "KATA" in text)
        if page:
            p.add_run(f" .............................................................. {page}")
    
    doc.add_page_break()

    # BAB 1
    doc.add_heading('BAB I PENDAHULUAN', level=1)
    
    doc.add_heading('1.1 Latar Belakang', level=2)
    doc.add_paragraph("Di era digitalisasi saat ini, industri kuliner dituntut untuk beradaptasi dengan perkembangan teknologi informasi demi meningkatkan efisiensi dan kualitas pelayanan. Restoran berskala menengah ke bawah hingga menengah ke atas, seperti penyedia menu ayam geprek dan ayam goreng krispi, seringkali menghadapi kendala dalam pencatatan pesanan secara manual yang rentan terhadap human error dan lambatnya waktu respons dari dapur.")
    doc.add_paragraph('"Geprek House" merupakan salah satu model bisnis kuliner yang membutuhkan solusi teknologi yang tepat guna. Untuk itu, dikembangkan sebuah aplikasi Point of Sale (POS) dan Online Ordering berbasis web. Aplikasi ini dirancang agar pelanggan dapat langsung memilih menu dan menempatkan pesanan (Client Mode), sementara kasir atau admin dapat menerima dan mengelola pesanan tersebut secara real-time (Admin Mode).')

    doc.add_heading('1.2 Rumusan Masalah', level=2)
    p = doc.add_paragraph("Berdasarkan latar belakang di atas, rumusan masalah dalam makalah ini adalah:\n")
    p.add_run("1. Bagaimana merancang antarmuka pemesanan makanan (Ayam Geprek) yang menarik dan responsif bagi pelanggan?\n")
    p.add_run("2. Bagaimana membangun sistem dashboard untuk kasir yang memfasilitasi pemantauan pesanan secara langsung (real-time)?\n")
    p.add_run("3. Bagaimana mengimplementasikan keamanan dan pemisahan hak akses antara pengunjung biasa dengan pengelola/kasir?")

    doc.add_heading('1.3 Tujuan Penelitian', level=2)
    p = doc.add_paragraph("Tujuan dari pembuatan sistem dan penyusunan makalah ini adalah:\n")
    p.add_run("1. Menghasilkan sistem pemesanan makanan (online ordering) berbasis web yang modern.\n")
    p.add_run("2. Membangun modul Point of Sale (POS) yang memudahkan pihak restoran mengelola status pesanan.\n")
    p.add_run("3. Menerapkan pengamanan rute akses menggunakan sistem session login.")

    doc.add_heading('1.4 Manfaat Penelitian', level=2)
    p = doc.add_paragraph("Manfaat dari sistem \"Geprek House\" ini adalah:\n")
    p.add_run("- Bagi Restoran: Mengurangi risiko kesalahan pencatatan pesanan, mempercepat alur kerja, dan memberikan data yang tersentralisasi.\n")
    p.add_run("- Bagi Pelanggan: Memberikan pengalaman pemesanan yang cepat, transparan (mengetahui total harga secara otomatis), dan interaktif.")

    doc.add_page_break()

    # BAB 2
    doc.add_heading('BAB II TINJAUAN PUSTAKA', level=1)
    
    doc.add_heading('2.1 Point of Sale (POS)', level=2)
    doc.add_paragraph("Point of Sale (POS) adalah titik di mana transaksi jual beli antara pelanggan dan penjual selesai. Pada era modern, POS berbentuk perangkat lunak yang tidak hanya menangani transaksi keuangan tetapi juga manajemen pesanan, pelacakan inventaris, dan pelaporan pendapatan.")

    doc.add_heading('2.2 Aplikasi Berbasis Web (Web Application)', level=2)
    doc.add_paragraph("Aplikasi berbasis web adalah aplikasi yang diakses menggunakan peramban (web browser) melalui jaringan lokal maupun internet. Keunggulannya adalah pengguna tidak perlu melakukan instalasi di perangkat masing-masing, melainkan cukup membuka tautan URL.")

    doc.add_heading('2.3 Framework Flask (Python)', level=2)
    doc.add_paragraph("Flask adalah kerangka kerja (micro-framework) berbasis bahasa pemrograman Python yang dirancang untuk membangun aplikasi web dengan cepat dan ringan. Flask sangat cocok untuk aplikasi skala kecil hingga menengah karena tidak memaksakan struktur database bawaan, sehingga pengembang bebas mendesain aplikasinya sendiri. Pada sistem Geprek House, Flask digunakan untuk mengendalikan logika backend dan Application Programming Interface (API).")

    doc.add_heading('2.4 Tailwind CSS', level=2)
    doc.add_paragraph("Tailwind CSS adalah utility-first CSS framework yang memungkinkan developer membangun desain khusus secara cepat langsung dari dokumen HTML. Pada proyek ini, Tailwind digunakan (via CDN) untuk menghasilkan desain estetis bergaya gelap (dark mode), responsif di layar HP maupun laptop, serta efek visual yang modern tanpa perlu menulis file CSS tradisional yang panjang.")

    doc.add_page_break()

    # BAB 3
    doc.add_heading('BAB III METODOLOGI & IMPLEMENTASI SISTEM', level=1)
    
    doc.add_heading('3.1 Analisis Kebutuhan Sistem', level=2)
    p = doc.add_paragraph("Sistem dibagi menjadi dua aktor utama:\n")
    p.add_run("1. Pelanggan (Client): Membutuhkan antarmuka untuk melihat katalog menu, menambah menu ke keranjang belanja, melihat total harga, dan mengirim pesanan.\n")
    p.add_run("2. Kasir (Admin): Membutuhkan halaman tertutup untuk melihat pesanan yang baru masuk, serta tombol aksi untuk memperbarui status.")

    doc.add_heading('3.2 Arsitektur Sistem', level=2)
    p = doc.add_paragraph("Sistem ini menggunakan arsitektur Client-Server:\n")
    p.add_run("- Frontend: Menggunakan HTML5, JavaScript (Vanilla), dan Tailwind CSS.\n")
    p.add_run("- Backend: Menggunakan Python (Flask) dengan in-memory data structure (list dan dictionary) sebagai penyimpan data sementara (pengganti database untuk prototype).\n")
    p.add_run("- GUI Manager: Sistem dibungkus menggunakan antarmuka desktop (Tkinter) melalui Start-GeprekHouse.bat agar server mudah dinyalakan/dimatikan.")

    doc.add_heading('3.3 Implementasi Fitur Client Mode (Pelanggan)', level=2)
    p = doc.add_paragraph("Halaman utama (index.html) dirancang dengan elemen visual yang menggugah selera (warna merah, jingga, dan emas). Pelanggan dapat:\n")
    p.add_run("- Melihat menu yang dibagi berdasarkan kategori (Signature Ayam Geprek, Crispy Fried Chicken, Sides, Drinks).\n")
    p.add_run("- Menggunakan fitur Keranjang Belanja interaktif (dinamis menggunakan JavaScript).\n")
    p.add_run("- Sistem menghitung Subtotal, Biaya Layanan (5%), dan Total Harga secara otomatis.")

    doc.add_heading('3.4 Implementasi Fitur Admin Mode (Kasir)', level=2)
    p = doc.add_paragraph("Halaman /admin melayani kebutuhan staf restoran:\n")
    p.add_run("- Dashboard Real-Time: Menarik data pesanan terbaru melalui AJAX (fetch API) setiap 5 detik.\n")
    p.add_run("- Kartu Pesanan: Menyajikan detail pesanan berupa ID, nama pelanggan, meja, daftar rincian makanan, dan total tagihan.\n")
    p.add_run("- Aksi Pembaruan: Memungkinkan kasir menekan tombol Selesai untuk menandakan pesanan siap saji, atau Dibatalkan jika stok habis.")

    doc.add_heading('3.5 Keamanan Sistem (Autentikasi)', level=2)
    p = doc.add_paragraph("Untuk mencegah pengunjung biasa mengakses data pesanan atau mengacak-acak status:\n")
    p.add_run("1. Sistem Sesi (Session): Diimplementasikan melalui fitur flask.session dengan sebuah secret_key.\n")
    p.add_run("2. Halaman Login (login.html): Rute GET /admin akan dialihkan (redirect) ke /login jika sesi kasir belum terdaftar.\n")
    p.add_run("3. API Protection: Rute PATCH /api/orders/<id> memverifikasi status sesi. Jika sesi invalid, server merespons dengan HTTP Status 401 (Unauthorized).")

    doc.add_page_break()

    # BAB 4
    doc.add_heading('BAB IV PENUTUP', level=1)
    
    doc.add_heading('4.1 Kesimpulan', level=2)
    doc.add_paragraph("Pembangunan aplikasi Geprek House POS dan Online Ordering membuktikan bahwa sebuah kerangka kerja ringan seperti Flask (Python) apabila dipadukan dengan desain frontend modern (Tailwind CSS) dapat menghasilkan solusi teknologi yang solid dan cepat. Pemisahan mode Client dan Admin yang diamankan dengan session authentication menjamin alur proses bisnis dari meja pemesan ke meja kasir berjalan efisien, aman, dan minim kesalahan.")

    doc.add_heading('4.2 Saran', level=2)
    p = doc.add_paragraph("Pengembangan lebih lanjut dari aplikasi ini sebaiknya mencakup:\n")
    p.add_run("1. Penggunaan Database permanen (seperti SQLite, MySQL, atau PostgreSQL) agar data pesanan tidak hilang ketika server dimatikan.\n")
    p.add_run("2. Integrasi ke Payment Gateway untuk memfasilitasi pembayaran cashless (seperti QRIS atau E-Wallet).\n")
    p.add_run("3. Penambahan fitur cetak struk otomatis (terhubung ke Thermal Printer) untuk kasir.")

    doc.add_page_break()

    # DAFTAR PUSTAKA
    doc.add_heading('DAFTAR PUSTAKA', level=1)
    doc.add_paragraph("1. Grinberg, M. (2018). Flask Web Development: Developing Web Applications with Python. O'Reilly Media.")
    doc.add_paragraph("2. Wathan, A. (2020). Tailwind CSS Documentation. Diakses dari https://tailwindcss.com/docs")
    doc.add_paragraph("3. Python Software Foundation. (2024). Python 3.9 Documentation. Diakses dari https://docs.python.org/3.9/")
    doc.add_paragraph('4. Dokumentasi Internal, Kode Sumber Aplikasi "Geprek House POS". (2024).')

    doc.save(r'C:\Users\Rahman (Hanif)\Documents\Job\Ruang 6\Makalah_Geprek_House.docx')
    print("Document successfully created!")

if __name__ == "__main__":
    main()
