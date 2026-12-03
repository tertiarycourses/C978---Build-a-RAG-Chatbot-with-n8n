#!/usr/bin/env python3
"""Lab 9 sample data: six fictitious Quorvia Electronics customer invoices (PDF) and their answer key.

Two invoices carry a PAID stamp and a zero balance; four are unpaid with a due date in Sep-Nov 2026, so they are
overdue on any class date from Dec 2026. Every company, person, address and figure is invented.
Written to build/invoices/ (copied into the Lab 9 folder by build_lab_readmes.py) only when the content changes."""
import csv, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "invoices")

GST = 0.09
INVOICES = [
    dict(no="QE-INV-2026-0412", date="2026-08-14", due="2026-09-13", customer="Meridian Robotics Pte Ltd",
         addr="21 Kallang Way 3, #04-11, Singapore 349298", attn="Accounts Payable",
         items=[("QB-MCU48 Microcontroller board, 48-pin", 120, 18.50), ("QS-TEMP2 Temperature sensor module", 200, 4.20)],
         paid=True, paid_on="2026-09-02"),
    dict(no="QE-INV-2026-0437", date="2026-09-03", due="2026-10-03", customer="Lumenhaus Lighting Sdn Bhd",
         addr="Lot 7, Jalan Teknologi 3, Taman Sains Selangor, 47810 Petaling Jaya, Malaysia", attn="Finance Department",
         items=[("QP-24V60 Power supply 24 V 60 W", 80, 21.90)], paid=False),
    dict(no="QE-INV-2026-0455", date="2026-09-19", due="2026-10-19", customer="Northwind Medical Devices Pte Ltd",
         addr="8 Science Park Drive, #02-05, Singapore 118228", attn="Ms Clara Ng, Purchasing",
         items=[("QT-7IN Touch display 7-inch", 40, 64.00), ("QB-MCU48 Microcontroller board, 48-pin", 40, 18.50)],
         paid=False),
    dict(no="QE-INV-2026-0468", date="2026-10-02", due="2026-11-01", customer="Harbourline Automation Pte Ltd",
         addr="50 Tuas Avenue 11, Singapore 639107", attn="Accounts Payable",
         items=[("QS-HUM3 Humidity sensor module", 300, 3.85), ("Calibration service (per batch)", 2, 180.00)],
         paid=True, paid_on="2026-10-28"),
    dict(no="QE-INV-2026-0479", date="2026-10-16", due="2026-11-15", customer="Brightpath Smart Farming Co., Ltd",
         addr="99/12 Moo 4, Bang Na-Trat Road, Bang Phli, Samut Prakan 10540, Thailand", attn="Mr Somchai Rattana",
         items=[("QS-SOIL1 Soil moisture sensor module", 500, 2.75), ("QB-MCU32 Microcontroller board, 32-pin", 100, 12.40)],
         paid=False),
    dict(no="QE-INV-2026-0491", date="2026-10-30", due="2026-11-29", customer="Vantage Kiosk Systems Pte Ltd",
         addr="3 Ubi Crescent, #06-21, Singapore 408564", attn="Finance",
         items=[("QT-10IN Touch display 10.1-inch", 25, 92.00), ("QP-12V30 Power supply 12 V 30 W", 25, 14.60)],
         paid=False),
]


def money(x):
    return f"S${x:,.2f}"


def export(inv):
    """Goods to an overseas customer are zero-rated: 0% GST (Singapore customers pay 9%)."""
    return "Singapore" not in inv["addr"]


def totals(inv):
    sub = round(sum(q * p for _d, q, p in inv["items"]), 2)
    gst = 0.0 if export(inv) else round(sub * GST, 2)
    return sub, gst, round(sub + gst, 2)


def pdf(inv):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4, invariant=1)
    c.setTitle(f"Invoice {inv['no']}"); c.setAuthor("Quorvia Electronics Pte Ltd (fictitious)")
    W, H = A4
    c.setFillColor(colors.HexColor("#0b2a4a")); c.rect(0, H - 32 * mm, W, 32 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 20); c.drawString(18 * mm, H - 17 * mm, "Quorvia Electronics Pte Ltd")
    c.setFont("Helvetica", 9)
    c.drawString(18 * mm, H - 24 * mm, "12 Tuas South Link 2, Singapore 637000  ·  GST Reg. No. M9-0012345-Q  ·  ar@quorvia.example")
    c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 22); c.drawRightString(W - 18 * mm, H - 48 * mm, "TAX INVOICE")
    c.setFont("Helvetica", 10)
    y = H - 48 * mm
    for k, v in (("Invoice No.", inv["no"]), ("Invoice date", inv["date"]), ("Payment terms", "Net 30 days"), ("Due date", inv["due"])):
        y -= 6 * mm; c.drawRightString(W - 60 * mm, y, k + ":"); c.drawRightString(W - 18 * mm, y, v)
    c.setFont("Helvetica-Bold", 10); c.drawString(18 * mm, H - 54 * mm, "Bill to")
    c.setFont("Helvetica", 10)
    yy = H - 60 * mm
    for line in (inv["customer"], inv["attn"], *[a.strip() for a in inv["addr"].split(", ", 1)]):
        c.drawString(18 * mm, yy, line); yy -= 5 * mm
    # items
    top = H - 90 * mm
    c.setFillColor(colors.HexColor("#e8eef5")); c.rect(18 * mm, top - 2 * mm, W - 36 * mm, 8 * mm, fill=1, stroke=0)
    c.setFillColor(colors.black); c.setFont("Helvetica-Bold", 10)
    c.drawString(20 * mm, top, "Description"); c.drawRightString(130 * mm, top, "Qty")
    c.drawRightString(160 * mm, top, "Unit price"); c.drawRightString(W - 20 * mm, top, "Amount")
    c.setFont("Helvetica", 10); y = top - 9 * mm
    for d, q, p in inv["items"]:
        c.drawString(20 * mm, y, d); c.drawRightString(130 * mm, y, f"{q:,}")
        c.drawRightString(160 * mm, y, money(p)); c.drawRightString(W - 20 * mm, y, money(q * p)); y -= 7 * mm
    sub, gst, tot = totals(inv)
    y -= 4 * mm; c.line(120 * mm, y + 4 * mm, W - 18 * mm, y + 4 * mm)
    rows = [("Subtotal", sub), ("GST 0% (zero-rated export)" if export(inv) else "GST 9%", gst), ("Total", tot), ("Amount paid", tot if inv["paid"] else 0.0),
            ("Balance due", 0.0 if inv["paid"] else tot)]
    for k, v in rows:
        c.setFont("Helvetica-Bold" if k in ("Total", "Balance due") else "Helvetica", 10)
        c.drawRightString(160 * mm, y, k); c.drawRightString(W - 20 * mm, y, money(v)); y -= 6 * mm
    if inv["paid"]:
        c.saveState(); c.translate(70 * mm, 70 * mm); c.rotate(18)
        c.setStrokeColor(colors.HexColor("#1a7f37")); c.setFillColor(colors.HexColor("#1a7f37")); c.setLineWidth(3)
        c.roundRect(-5 * mm, -8 * mm, 70 * mm, 26 * mm, 4 * mm, fill=0, stroke=1)
        c.setFont("Helvetica-Bold", 30); c.drawString(4 * mm, 4 * mm, "PAID")
        c.setFont("Helvetica-Bold", 10); c.drawString(4 * mm, -4 * mm, f"on {inv['paid_on']}")
        c.restoreState()
    c.setFont("Helvetica", 9); c.setFillColor(colors.HexColor("#555555"))
    c.drawString(18 * mm, 28 * mm, "Please pay by bank transfer to Quorvia Electronics Pte Ltd, quoting the invoice number.")
    c.drawString(18 * mm, 23 * mm, "Training document: Quorvia Electronics and every customer, address and figure on this invoice are fictitious.")
    c.showPage(); c.save()
    return buf.getvalue()


def main():
    from syncfs import write_if_changed
    os.makedirs(OUT, exist_ok=True)
    for inv in INVOICES:
        write_if_changed(os.path.join(OUT, f"{inv['no']}.pdf"), pdf(inv))
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["invoice_no", "customer_name", "item", "price", "due_date", "category"])
    for inv in INVOICES:
        w.writerow([inv["no"], inv["customer"], ", ".join(d for d, _q, _p in inv["items"]), f"{totals(inv)[2]:.2f}",
                    inv["due"], "paid" if inv["paid"] else "overdue"])
    write_if_changed(os.path.join(OUT, "answer-key.csv"), buf.getvalue())
    print("Invoices:", len(INVOICES), "->", os.path.relpath(OUT, os.path.dirname(HERE)))


if __name__ == "__main__":
    main()
