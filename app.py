# =============================================================================
# app.py — Ayam Geprek & Crispy Chicken Restaurant
# Backend: Python + Flask
# Author : Full-Stack Python Developer
# =============================================================================

from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from datetime import datetime
import uuid

# ---------------------------------------------------------------------------
# App Initialisation
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.secret_key = "geprek-secret-2024"   # Change in production

# ---------------------------------------------------------------------------
# Mock Menu Data
# Each item has: id, name, description, price (IDR), category, badge, image_emoji
# ---------------------------------------------------------------------------
MENU_ITEMS = [
    # ── Signature Ayam Geprek ────────────────────────────────────────────────
    {
        "id": "ag-001",
        "name": "Geprek Original",
        "description": "Ayam crispy geprek dengan sambal bawang pilihan, disajikan dengan nasi putih pulen.",
        "price": 25000,
        "category": "Signature Ayam Geprek",
        "badge": "Best Seller",
        "image_emoji": "🍗",
        "spicy_level": 2,
    },
    {
        "id": "ag-002",
        "name": "Geprek Mozzarella",
        "description": "Ayam geprek diselimuti keju mozzarella leleh yang menggoda, pedas gurih sempurna.",
        "price": 32000,
        "category": "Signature Ayam Geprek",
        "badge": "New",
        "image_emoji": "🧀",
        "spicy_level": 2,
    },
    {
        "id": "ag-003",
        "name": "Geprek Level 10",
        "description": "Tantangan pedas ekstrem! 10 level kepedasan dengan sambal cabai rawit segar.",
        "price": 28000,
        "category": "Signature Ayam Geprek",
        "badge": "🔥 Hot",
        "image_emoji": "🌶️",
        "spicy_level": 5,
    },
    {
        "id": "ag-004",
        "name": "Geprek Blackpepper",
        "description": "Ayam geprek dengan saus lada hitam istimewa, aroma wangi dan rasa yang kaya.",
        "price": 29000,
        "category": "Signature Ayam Geprek",
        "badge": None,
        "image_emoji": "🍗",
        "spicy_level": 1,
    },

    # ── Crispy Fried Chicken ─────────────────────────────────────────────────
    {
        "id": "cfc-001",
        "name": "Crispy Bucket (5 pcs)",
        "description": "Lima potong ayam crispy renyah, dibalut tepung bumbu rahasia 11 rempah pilihan.",
        "price": 85000,
        "category": "Crispy Fried Chicken",
        "badge": "Value Deal",
        "image_emoji": "🪣",
        "spicy_level": 0,
    },
    {
        "id": "cfc-002",
        "name": "Crispy Paha (2 pcs)",
        "description": "Dua potong paha ayam crispy ukuran besar, renyah di luar, juicy di dalam.",
        "price": 38000,
        "category": "Crispy Fried Chicken",
        "badge": None,
        "image_emoji": "🍗",
        "spicy_level": 0,
    },
    {
        "id": "cfc-003",
        "name": "Crispy Dada Spicy",
        "description": "Dada ayam crispy dengan marinasi cabai merah, pedas-gurih tiada duanya.",
        "price": 35000,
        "category": "Crispy Fried Chicken",
        "badge": "Popular",
        "image_emoji": "🌶️",
        "spicy_level": 3,
    },
    {
        "id": "cfc-004",
        "name": "Crispy Strips (6 pcs)",
        "description": "Potongan dada ayam panjang renyah, cocok untuk share atau camilan sore.",
        "price": 32000,
        "category": "Crispy Fried Chicken",
        "badge": None,
        "image_emoji": "🍖",
        "spicy_level": 0,
    },

    # ── Sides ────────────────────────────────────────────────────────────────
    {
        "id": "side-001",
        "name": "Kentang Goreng",
        "description": "Kentang goreng renyah dengan taburan garam dan bumbu spesial rumah.",
        "price": 12000,
        "category": "Sides",
        "badge": None,
        "image_emoji": "🍟",
        "spicy_level": 0,
    },
    {
        "id": "side-002",
        "name": "Nasi Putih",
        "description": "Nasi putih pulen premium, pendamping sempurna untuk setiap menu.",
        "price": 6000,
        "category": "Sides",
        "badge": None,
        "image_emoji": "🍚",
        "spicy_level": 0,
    },
    {
        "id": "side-003",
        "name": "Coleslaw Segar",
        "description": "Salad kubis segar dengan dressing creamy, menyegarkan dan sehat.",
        "price": 10000,
        "category": "Sides",
        "badge": None,
        "image_emoji": "🥗",
        "spicy_level": 0,
    },
    {
        "id": "side-004",
        "name": "Corn on Cob",
        "description": "Jagung manis panggang dengan butter dan taburan keju parut.",
        "price": 14000,
        "category": "Sides",
        "badge": "New",
        "image_emoji": "🌽",
        "spicy_level": 0,
    },

    # ── Drinks ───────────────────────────────────────────────────────────────
    {
        "id": "drk-001",
        "name": "Es Teh Manis",
        "description": "Teh manis segar dengan es batu, minuman sejuta umat yang tak pernah gagal.",
        "price": 8000,
        "category": "Drinks",
        "badge": "Best Seller",
        "image_emoji": "🧋",
        "spicy_level": 0,
    },
    {
        "id": "drk-002",
        "name": "Jus Jeruk Segar",
        "description": "Jeruk peras asli tanpa pengawet, vitamin C alami untuk stamina.",
        "price": 15000,
        "category": "Drinks",
        "badge": None,
        "image_emoji": "🍊",
        "spicy_level": 0,
    },
    {
        "id": "drk-003",
        "name": "Soft Drink (Pepsi/7Up)",
        "description": "Minuman bersoda dingin pilihan Pepsi atau 7Up, ukuran medium.",
        "price": 12000,
        "category": "Drinks",
        "badge": None,
        "image_emoji": "🥤",
        "spicy_level": 0,
    },
    {
        "id": "drk-004",
        "name": "Milkshake Coklat",
        "description": "Milkshake coklat creamy lembut, paduan sempurna dengan ayam crispy.",
        "price": 22000,
        "category": "Drinks",
        "badge": "Popular",
        "image_emoji": "🍫",
        "spicy_level": 0,
    },
]

# In-memory order store (resets on restart — use a DB in production)
ORDERS = []


# ---------------------------------------------------------------------------
# Helper Utilities
# ---------------------------------------------------------------------------
def format_rupiah(amount: int) -> str:
    """Format integer price to Indonesian Rupiah string."""
    return f"Rp {amount:,}".replace(",", ".")


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    """Serve the main SPA page."""
    return render_template("index.html")


@app.route("/api/menu", methods=["GET"])
def get_menu():
    """
    GET /api/menu
    Returns all menu items, optionally filtered by ?category=<name>
    """
    category_filter = request.args.get("category", "").strip()
    if category_filter:
        items = [m for m in MENU_ITEMS if m["category"].lower() == category_filter.lower()]
    else:
        items = MENU_ITEMS

    # Attach formatted price for display convenience
    result = []
    for item in items:
        enriched = dict(item)
        enriched["price_display"] = format_rupiah(item["price"])
        result.append(enriched)

    return jsonify({"success": True, "data": result})


@app.route("/api/menu/categories", methods=["GET"])
def get_categories():
    """
    GET /api/menu/categories
    Returns a unique, ordered list of all menu categories.
    """
    seen = []
    for item in MENU_ITEMS:
        if item["category"] not in seen:
            seen.append(item["category"])
    return jsonify({"success": True, "data": seen})


@app.route("/api/orders", methods=["POST"])
def place_order():
    """
    POST /api/orders
    Accepts a JSON body: { "items": [...], "customer_name": "...", "table_no": "..." }
    Returns an order confirmation with order_id and estimated wait time.
    """
    payload = request.get_json(silent=True)
    if not payload or not payload.get("items"):
        return jsonify({"success": False, "message": "Keranjang belanja kosong!"}), 400

    order_id = f"GRP-{datetime.now().strftime('%d%m%y')}-{str(uuid.uuid4())[:4].upper()}"
    total = sum(item["price"] * item["quantity"] for item in payload["items"])

    order_record = {
        "order_id": order_id,
        "customer_name": payload.get("customer_name", "Pelanggan"),
        "table_no": payload.get("table_no", "-"),
        "items": payload["items"],
        "total": total,
        "total_display": format_rupiah(total),
        "status": "Diproses",
        "created_at": datetime.now().isoformat(),
        "estimated_wait": "15–20 menit",
    }
    ORDERS.append(order_record)

    return jsonify({"success": True, "data": order_record}), 201


@app.route("/api/orders", methods=["GET"])
def list_orders():
    """
    GET /api/orders
    Returns all placed orders (admin/debug view).
    """
    return jsonify({"success": True, "data": ORDERS})


@app.route("/login", methods=["GET", "POST"])
def login():
    """Admin login page and handler."""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        # Hardcoded credentials for POS cashier
        if username == "admin" and password == "admin123":
            session["logged_in"] = True
            return redirect(url_for("admin_page"))
        else:
            return render_template("login.html", error="Username atau password salah.")
            
    return render_template("login.html")

@app.route("/logout")
def logout():
    """Admin logout handler."""
    session.pop("logged_in", None)
    return redirect(url_for("index"))


@app.route("/api/orders/<order_id>", methods=["PATCH"])
def update_order_status(order_id):
    """
    PATCH /api/orders/<order_id>
    Accepts JSON body: { "status": "Selesai" }
    Updates the status of an existing order. Protected by session.
    """
    if not session.get("logged_in"):
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    payload = request.get_json(silent=True)
    if not payload or "status" not in payload:
        return jsonify({"success": False, "message": "Status tidak ditemukan"}), 400
    
    new_status = payload["status"]
    
    for order in ORDERS:
        if order["order_id"] == order_id:
            order["status"] = new_status
            return jsonify({"success": True, "data": order})
            
    return jsonify({"success": False, "message": "Order tidak ditemukan"}), 404


@app.route("/admin")
def admin_page():
    """Serve the admin dashboard SPA."""
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("admin.html")


# ---------------------------------------------------------------------------
# Entry Point (GUI Server Manager)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import threading
    import tkinter as tk
    from tkinter import messagebox
    from werkzeug.serving import make_server
    import webbrowser

    class ServerThread(threading.Thread):
        def __init__(self, app):
            threading.Thread.__init__(self)
            self.server = make_server('127.0.0.1', 5000, app)
            self.ctx = app.app_context()
            self.ctx.push()

        def run(self):
            print("Server started...")
            self.server.serve_forever()

        def shutdown(self):
            print("Shutting down server...")
            self.server.shutdown()

    class AppGUI:
        def __init__(self, root):
            self.root = root
            self.root.title("Geprek House Server Manager")
            self.root.geometry("400x250")
            self.root.configure(bg="#2d1206")
            self.server_thread = None

            # Title
            tk.Label(root, text="🍗 Geprek House POS", font=("Helvetica", 16, "bold"), bg="#2d1206", fg="#f39c12").pack(pady=20)
            
            # Status
            self.status_label = tk.Label(root, text="Status: OFFLINE", font=("Helvetica", 12), bg="#2d1206", fg="red")
            self.status_label.pack(pady=10)

            # Buttons
            btn_frame = tk.Frame(root, bg="#2d1206")
            btn_frame.pack(pady=10)

            self.start_btn = tk.Button(btn_frame, text="▶ Start Server", bg="#27ae60", fg="white", font=("Helvetica", 10, "bold"), width=12, command=self.start_server)
            self.start_btn.grid(row=0, column=0, padx=5)

            self.stop_btn = tk.Button(btn_frame, text="⏹ Stop Server", bg="#c0392b", fg="white", font=("Helvetica", 10, "bold"), width=12, command=self.stop_server, state=tk.DISABLED)
            self.stop_btn.grid(row=0, column=1, padx=5)

            self.open_btn = tk.Button(root, text="🌐 Buka Website", bg="#2980b9", fg="white", font=("Helvetica", 10, "bold"), command=self.open_browser, state=tk.DISABLED)
            self.open_btn.pack(pady=10)

        def start_server(self):
            if self.server_thread is None:
                self.server_thread = ServerThread(app)
                self.server_thread.start()
                self.status_label.config(text="Status: ONLINE (Port 5000)", fg="#2ecc71")
                self.start_btn.config(state=tk.DISABLED)
                self.stop_btn.config(state=tk.NORMAL)
                self.open_btn.config(state=tk.NORMAL)

        def stop_server(self):
            if self.server_thread:
                self.server_thread.shutdown()
                self.server_thread.join()
                self.server_thread = None
                self.status_label.config(text="Status: OFFLINE", fg="red")
                self.start_btn.config(state=tk.NORMAL)
                self.stop_btn.config(state=tk.DISABLED)
                self.open_btn.config(state=tk.DISABLED)

        def open_browser(self):
            webbrowser.open("http://127.0.0.1:5000")

        def on_closing(self):
            if self.server_thread:
                self.stop_server()
            self.root.destroy()

    root = tk.Tk()
    app_gui = AppGUI(root)
    root.protocol("WM_DELETE_WINDOW", app_gui.on_closing)
    
    # Try setting an emoji icon if on windows
    try:
        root.iconbitmap(default="favicon.ico")
    except:
        pass

    root.mainloop()
