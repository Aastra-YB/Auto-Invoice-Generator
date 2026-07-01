from flask import Flask, render_template, request, url_for
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def number_to_words(n):
    ones = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven',
            'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen',
            'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen']
    tens = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty',
            'Sixty', 'Seventy', 'Eighty', 'Ninety']

    def below_1000(num):
        if num == 0: return ''
        elif num < 20: return ones[num]
        elif num < 100: return tens[num // 10] + ((' ' + ones[num % 10]) if num % 10 else '')
        else: return ones[num // 100] + ' Hundred' + ((' ' + below_1000(num % 100)) if num % 100 else '')

    if n == 0: return 'Zero'
    n = int(n)
    parts = []
    if n >= 10000000: parts.append(below_1000(n // 10000000) + ' Crore'); n %= 10000000
    if n >= 100000:   parts.append(below_1000(n // 100000) + ' Lakh');    n %= 100000
    if n >= 1000:     parts.append(below_1000(n // 1000) + ' Thousand');  n %= 1000
    if n > 0:         parts.append(below_1000(n))
    return ' '.join(parts)


@app.route("/")
def home():
    invoice_number = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    today = datetime.now().strftime("%d/%m/%Y")
    return render_template("index.html", invoice_number=invoice_number, today=today)


@app.route("/invoice", methods=["POST"])
def invoice():
    business_name    = request.form.get("business_name", "")
    business_address = request.form.get("business_address", "")
    business_phone   = request.form.get("business_phone", "")
    business_email   = request.form.get("business_email", "")
    business_gstin   = request.form.get("business_gstin", "")
    vendor_label     = request.form.get("vendor_label", "")
    vendor_code      = request.form.get("vendor_code", "")
    customer_name    = request.form.get("customer_name", "")
    customer_address = request.form.get("customer_address", "")
    customer_gstin   = request.form.get("customer_gstin", "")
    ship_name        = request.form.get("ship_name", "")
    ship_address     = request.form.get("ship_address", "")
    ship_gstin       = request.form.get("ship_gstin", "")
    invoice_number   = request.form.get("invoice_number", "")
    invoice_date     = request.form.get("invoice_date", "")
    terms            = request.form.get("terms", "")
    due_date         = request.form.get("due_date", "")
    delivery_challan = request.form.get("delivery_challan", "")
    place_of_supply  = request.form.get("place_of_supply", "Maharashtra (27)")
    cgst_percent     = float(request.form.get("cgst", 0) or 0)
    sgst_percent     = float(request.form.get("sgst", 0) or 0)
    shipping_charges = float(request.form.get("shipping_charges", 0) or 0)
    rounding         = float(request.form.get("rounding", 0) or 0)
    bank_name        = request.form.get("bank_name", "")
    account_number   = request.form.get("account_number", "")
    branch           = request.form.get("branch", "")
    ifsc             = request.form.get("ifsc", "")
    pan              = request.form.get("pan", "")

    logo_filename = ""
    if "logo" in request.files:
        logo = request.files["logo"]
        if logo.filename:
            logo_filename = logo.filename
            logo.save(os.path.join(app.config["UPLOAD_FOLDER"], logo_filename))

    descriptions = request.form.getlist("description[]")
    hsns         = request.form.getlist("hsn[]")
    quantities   = request.form.getlist("quantity[]")
    units        = request.form.getlist("unit[]")
    rates        = request.form.getlist("rate[]")

    products = []
    subtotal = 0
    for i in range(len(descriptions)):
        if not descriptions[i].strip():
            continue
        qty    = float(quantities[i] or 0) if i < len(quantities) else 0
        rate   = float(rates[i] or 0) if i < len(rates) else 0
        amount = qty * rate
        cgst_a = round(amount * cgst_percent / 100, 2)
        sgst_a = round(amount * sgst_percent / 100, 2)
        subtotal += amount
        products.append({
            "description":  descriptions[i],
            "hsn":          hsns[i] if i < len(hsns) else "",
            "unit":         units[i] if i < len(units) else "",
            "qty":          qty,
            "rate":         round(rate, 2),
            "amount":       round(amount, 2),
            "cgst_percent": cgst_percent,
            "cgst_amount":  cgst_a,
            "sgst_percent": sgst_percent,
            "sgst_amount":  sgst_a,
        })

    subtotal    = round(subtotal, 2)
    total_cgst  = round(subtotal * cgst_percent / 100, 2)
    total_sgst  = round(subtotal * sgst_percent / 100, 2)
    grand_total = round(subtotal + total_cgst + total_sgst + shipping_charges + rounding, 2)
    amount_words = number_to_words(int(grand_total)) + " Only"

    return render_template("invoice.html",
        business_name=business_name, business_address=business_address,
        business_phone=business_phone, business_email=business_email,
        business_gstin=business_gstin, vendor_label=vendor_label, vendor_code=vendor_code,
        customer_name=customer_name, customer_address=customer_address, customer_gstin=customer_gstin,
        ship_name=ship_name, ship_address=ship_address, ship_gstin=ship_gstin,
        invoice_number=invoice_number, invoice_date=invoice_date, terms=terms,
        due_date=due_date, delivery_challan=delivery_challan, place_of_supply=place_of_supply,
        products=products, subtotal=subtotal, total_cgst=total_cgst, total_sgst=total_sgst,
        shipping_charges=round(shipping_charges, 2), rounding=round(rounding, 2),
        grand_total=grand_total, amount_words=amount_words, logo_filename=logo_filename,
        bank_name=bank_name, account_number=account_number, branch=branch, ifsc=ifsc, pan=pan,
        cgst_percent=cgst_percent, sgst_percent=sgst_percent,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860, debug=False)
