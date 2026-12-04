#!/usr/bin/env python3
"""Lab 8 sample data: three fictitious purchase-order applications and the supplier's quotation image for each.

applications.csv holds what the requester types into the Lab 8 form; quotation-APP-0N.png is the image they upload.
APP-03's form amount leaves out the quotation's labour line, so the quotation (S$5,100) is above the S$5,000 limit
and the AI check should flag it and name the Head of Department. Suppliers come from the PO dataset; every company,
person, address and figure is invented. Written to build/po_applications/ (copied into the Lab 8 folder by
build_lab_readmes.py) only when the content changes. Images are rendered with headless Chromium (Playwright)."""
import csv, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_domain2 import PO_APPLICATIONS          # noqa: E402
from build_po_dataset import SUPPLIERS             # noqa: E402
from syncfs import write_if_changed, prune         # noqa: E402

OUT = os.path.join(HERE, "po_applications")
GST = 0.09
QUOTE_DATE = {"APP-01": "18 Nov 2026", "APP-02": "20 Nov 2026", "APP-03": "24 Nov 2026"}


def money(x):
    return f"{x:,.2f}"


def quotation_html(a):
    sup = next(s for s in SUPPLIERS if s[0] == a["supplier"])
    sub = round(sum(q * p for _d, q, p in a["lines"]), 2)
    gst = round(sub * GST, 2)
    rows = "".join(f"<tr><td>{i}</td><td>{d}</td><td class='r'>{q}</td><td class='r'>{money(p)}</td><td class='r'>{money(q * p)}</td></tr>"
                   for i, (d, q, p) in enumerate(a["lines"], 1))
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>
body {{ margin:0; font-family: Arial, Helvetica, sans-serif; color:#222; background:#fff; }}
.page {{ width:760px; padding:34px 40px; box-sizing:border-box; }}
.top {{ display:flex; justify-content:space-between; border-bottom:3px solid #1F4E79; padding-bottom:12px; }}
.sup {{ font-size:19px; font-weight:bold; color:#1F4E79; }} .small {{ font-size:12px; color:#555; line-height:1.5; }}
h1 {{ font-size:26px; letter-spacing:2px; color:#1F4E79; margin:0; text-align:right; }}
.meta td {{ font-size:13px; padding:2px 0 2px 12px; }}
.to {{ margin:18px 0 14px; font-size:13px; line-height:1.55; }}
table.l {{ width:100%; border-collapse:collapse; font-size:13px; }}
table.l th {{ background:#1F4E79; color:#fff; text-align:left; padding:7px; }}
table.l td {{ border-bottom:1px solid #ddd; padding:7px; }} .r {{ text-align:right; }}
.tot {{ width:300px; margin:12px 0 0 auto; font-size:13px; }} .tot td {{ padding:3px 7px; }}
.tot tr.g td {{ font-weight:bold; border-top:2px solid #1F4E79; font-size:14px; }}
.terms {{ margin-top:18px; font-size:11.5px; color:#555; line-height:1.5; }}
.fict {{ margin-top:14px; font-size:10.5px; color:#999; text-align:center; }}
</style></head><body><div class='page'>
<div class='top'><div><div class='sup'>{sup[0]}</div><div class='small'>{sup[3]}<br>Supplier code {sup[1]} · Contact: {sup[4]}</div></div>
<div><h1>QUOTATION</h1><table class='meta'><tr><td>Quotation no.</td><td><b>{a['quote_no']}</b></td></tr>
<tr><td>Date</td><td>{QUOTE_DATE[a['id']]}</td></tr><tr><td>Valid for</td><td>30 days</td></tr></table></div></div>
<div class='to'><b>To:</b> Quorvia Electronics Pte Ltd, {a['dept']} department<br><b>Attn:</b> {a['name']}<br>
<b>Re:</b> {a['item']}</div>
<table class='l'><tr><th>#</th><th>Description</th><th class='r'>Qty</th><th class='r'>Unit price (S$)</th><th class='r'>Amount (S$)</th></tr>{rows}</table>
<table class='tot'><tr><td>Subtotal (before GST)</td><td class='r'>{money(sub)}</td></tr><tr><td>GST 9%</td><td class='r'>{money(gst)}</td></tr>
<tr class='g'><td>Total (S$)</td><td class='r'>{money(sub + gst)}</td></tr></table>
<div class='terms'>Payment terms: 30 days from invoice. Delivery: within 3 weeks of the purchase order.<br>
Prices in Singapore dollars. Please quote {a['quote_no']} on your purchase order.</div>
<div class='fict'>Fictitious sample for training (C978). The company, people and figures are invented.</div>
</div></body></html>""", sub


def main():
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    buf = io.StringIO()
    wr = csv.writer(buf)
    wr.writerow(["id", "Your name", "Department", "Item", "Supplier", "Amount before GST (S$)", "Reason", "Quotation",
                 "quotation total before GST (S$)", "expected approver", "expected check"])
    keep = {"applications.csv"}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport=dict(width=760, height=600), device_scale_factor=1.5)
        for a in PO_APPLICATIONS:
            html, sub = quotation_html(a)
            pg.set_content(html, wait_until="load")
            png = pg.locator(".page").screenshot(type="png")
            name = f"quotation-{a['id']}.png"
            keep.add(name)
            print("Saved" if write_if_changed(os.path.join(OUT, name), png) else "Unchanged", name)
            wr.writerow([a["id"], a["name"], a["dept"], a["item"], a["supplier"], f"{a['amount']:.2f}", a["reason"], name,
                         f"{sub:.2f}", a["approver"], a["check"]])
        b.close()
    print("Saved" if write_if_changed(os.path.join(OUT, "applications.csv"), buf.getvalue()) else "Unchanged", "applications.csv")
    prune(OUT, keep)


if __name__ == "__main__":
    main()
