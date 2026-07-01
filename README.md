# 🧾 Auto Invoice Generator

A professional **GST Tax Invoice Generator** built for Indian businesses. Fill in your business details, add line items, and instantly generate a print-ready tax invoice — all from your browser.

**🔗 Live Demo → [https://huggingface.co/spaces/NedaBreath/Auto-Invoice-Generator](https://huggingface.co/spaces/NedaBreath/Auto-Invoice-Generator)**

---

## ✨ Features

- ✅ Professional GST-compliant Tax Invoice layout
- ✅ Business logo upload
- ✅ Bill To / Ship To sections
- ✅ Dynamic line items (add/remove rows)
- ✅ Auto CGST + SGST calculation per line item
- ✅ Amount in words (Indian format — Lakh, Crore)
- ✅ Bank details & PAN on invoice
- ✅ Vendor / Reference code field
- ✅ Shipping charges & rounding support
- ✅ Print to PDF directly from browser
- ✅ "Computer Generated Invoice" footer

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python + Flask |
| Frontend | HTML, CSS, Vanilla JS |
| Templating | Jinja2 |
| Deployment | Hugging Face Spaces (Docker) |

---

## 📁 Project Structure

```
auto-invoice-generator/
├── app.py                  # Flask backend — all routes & logic
├── requirements.txt        # Python dependencies
├── Dockerfile              # HF Spaces Docker config
├── static/
│   └── uploads/            # Uploaded logo images (auto-created)
└── templates/
    ├── index.html          # Invoice form (input page)
    └── invoice.html        # Generated invoice (output page)
```

---

## 🚀 Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/auto-invoice-generator.git
cd auto-invoice-generator
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac / Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the app**
```bash
python app.py
```

**5. Open in browser**
```
http://127.0.0.1:5000
```

---

## 📄 Invoice Fields Supported

**Business Details** — company name, address, GSTIN, phone, email, logo

**Invoice Meta** — invoice number (auto-generated), date, payment terms, due date, delivery challan, place of supply, vendor/reference code

**Customer Details** — Bill To & Ship To with name, address, GSTIN (Ship To falls back to Bill To if blank)

**Line Items** — description, HSN/SAC, unit, quantity, rate, auto-calculated CGST & SGST amounts

**Totals** — subtotal, CGST, SGST, shipping charges, rounding, grand total, amount in words (Lakh/Crore)

**Bank Details** — bank name, account number, branch, IFSC, PAN

---

## 🐳 Deploy on Hugging Face Spaces

1. Create a new Space and choose **Docker** as the SDK
2. Upload all files maintaining the folder structure above
3. HF Spaces auto-builds and serves the app on port `7860`

> The `README.md` inside the HF Space repo needs a YAML front-matter header (`sdk: docker` etc.). This GitHub README does not need that.

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📜 License

MIT — free to use, modify, and distribute.

---

*Built with ❤️ for Indian businesses*
