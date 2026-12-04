#!/usr/bin/env python3
"""Generate the Quorvia ERP purchase-order dataset for Labs 5-7, 9, 11 and 12 (C978 v3.1).

Writes, deterministically (seeded), into labs/quorvia-po-dataset/:
  pdf/PO-2026-00001.pdf … PO-2026-00100.pdf   100 fictitious purchase orders
  po_index.csv                                 one row per PO (the answer key)
  eval_questions.csv / eval_questions.json     the chunking & reranking test set
  README.md                                    what the data is and how the labs use it

Every company, person, SKU, address and figure is invented. The approver on each
PO follows the Quorvia ERP approval matrix in the knowledge pack (value BEFORE GST):
up to S$5,000 Department Manager; S$5,000.01-50,000 Head of Department; above
S$50,000 Chief Financial Officer (CFO)."""
import csv, datetime as dt, json, os, random, sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from xml.sax.saxutils import escape as _x
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "labs", "quorvia-po-dataset")
N = 100
GST = 0.09
R = random.Random(978)

SUPPLIERS = [  # name, code, country, address, contact, gst_registered (SG)
 ("Kestrelline Components Pte Ltd", "SUP-1001", "SG", "21 Kallang Way 5, #04-11, Singapore 349XXX", "Ms Joanne Pek", True),
 ("Velumar Circuits Sdn Bhd", "SUP-1002", "MY", "Lot 18, Jalan Perindustrian 4, Senai, Johor, Malaysia", "Mr Harith Zulkifli", False),
 ("Norvane Test Instruments Pte Ltd", "SUP-1003", "SG", "9 Ubi Crescent 2, #06-02, Singapore 408XXX", "Mr Daniel Koh", True),
 ("Arventa Power Modules Pte Ltd", "SUP-1004", "SG", "55 Woodlands Industrial Loop, Singapore 757XXX", "Ms Priya Raman", True),
 ("Lumisk Display Technologies Co., Ltd", "SUP-1005", "CN", "Building 7, Guanlan Hi-Tech Park, Shenzhen, China", "Mr Leo Zhang", False),
 ("Pexora Industrial Supplies Pte Ltd", "SUP-1006", "SG", "3 Tuas South Link 2, Singapore 637XXX", "Mr Ahmad Rizal", True),
 ("Tanjong Pelita Packaging Pte Ltd", "SUP-1007", "SG", "12 Penjuru Lane 3, Singapore 609XXX", "Ms Clara Lim", True),
 ("Siravel Semiconductor Distribution Pte Ltd", "SUP-1008", "SG", "1 Science Park Drive 8, #03-05, Singapore 118XXX", "Mr Marcus Teo", True),
 ("Haldern Cleanroom Solutions Pte Ltd", "SUP-1009", "SG", "40 Loyang Close 6, Singapore 509XXX", "Ms Grace Ong", True),
 ("Quillmark Office & IT Supplies Pte Ltd", "SUP-1010", "SG", "88 Paya Ubi Road 3, #02-20, Singapore 409XXX", "Mr Kelvin Chua", True),
 ("Brenwick SMT Equipment Sdn Bhd", "SUP-1011", "MY", "No. 6, Jalan Teknologi 3, Kulai, Johor, Malaysia", "Mr Wong Kar Hoe", False),
 ("Cobalt Reef Logistics Pte Ltd", "SUP-1012", "SG", "7 Pioneer Sector 1, Singapore 628XXX", "Ms Nur Aisyah", True),
]

# department -> (requesters, head of department, department manager, cost centre, item pool, purposes)
DEPTS = {
 "Production": (["Tan Wei Ling", "Muthu Selvam", "Lim Jia Hui"], "Mr Raymond Goh", "Ms Siti Rahmah", "CC-PRD-100",
   ["RM-MCU48", "RM-PCB4L", "RM-CONN20", "RM-RES10K", "RM-CAP100N", "RM-ENC-ABS", "SP-NOZZLE", "SP-FEEDER8", "RM-SNS-CHIP", "RM-PSU-BRICK"],
   ["Production build for sales order {so} (QV-MCU-210 boards)", "Line {ln} SMT feeder and nozzle spares",
    "Sensor module build for sales order {so} (QV-SNS-T100)", "Power supply assembly for sales order {so} (QV-PSU-65W)",
    "Safety stock top-up of passive components for Line {ln}", "Enclosures for the {cust} display order {so}"]),
 "R&D": (["Dr Kevin Ng", "Aisha Binte Rahman", "Jonathan Yeo"], "Dr Mei Lin Chan", "Mr Farid Hamzah", "CC-RND-200",
   ["RM-MCU48", "RM-PCB4L", "RM-SNS-CHIP", "EQ-SCOPE", "EQ-PSU-BENCH", "RM-DSP-7IN", "EQ-THERM-CAM"],
   ["Prototype run for project {proj} (next-generation {prod})", "Lab equipment for project {proj} validation",
    "Engineering samples for project {proj} customer demo"]),
 "Quality": (["Rachel Tan", "Suresh Kumar"], "Mr Benjamin Lee", "Ms Hannah Ho", "CC-QA-300",
   ["EQ-CALIB", "EQ-THERM-CH", "EQ-AOI-CAM", "CN-ESD-KIT"],
   ["Annual calibration of {eq} for ISO audit", "AOI camera upgrade on Line {ln}", "ESD control consumables for {area}"]),
 "Facilities": (["Ong Boon Kiat", "Farah Nadia"], "Mr Victor Seah", "Mr Low Chee Meng", "CC-FAC-400",
   ["CN-HEPA", "CN-CLEANROOM", "SP-AIRCON", "CN-ESD-KIT"],
   ["Cleanroom HEPA filter replacement for {area}", "Air-conditioning servicing parts for {area}", "Cleanroom consumables for {area}"]),
 "IT": (["Ethan Lau", "Nadia Ismail"], "Ms Karen Toh", "Mr Alvin Sim", "CC-IT-500",
   ["IT-LAPTOP", "IT-MONITOR", "IT-SWITCH", "IT-BARCODE"],
   ["Laptop refresh for the {team} team", "Warehouse barcode scanners for {wh}", "Network switch upgrade for {area}"]),
 "Logistics": (["Ravi Chandran", "Chloe Wong"], "Mr Desmond Tay", "Ms Jasmine Lee", "CC-LOG-600",
   ["PK-CARTON", "PK-PALLET", "PK-ESDBAG", "LG-FREIGHT"],
   ["Export cartons and ESD bags for shipments to {dest}", "Pallets and packing materials for {wh}", "Freight forwarding of finished goods to {dest}"]),
}

ITEMS = {  # code: (description, uom, unit price range S$, supplier codes)
 "RM-MCU48": ("32-bit microcontroller chip, QFN-48 package", "pcs", (2.10, 4.80), ["SUP-1008", "SUP-1001"]),
 "RM-PCB4L": ("4-layer bare PCB for QV-MCU-210, ENIG finish", "pcs", (1.20, 3.50), ["SUP-1002"]),
 "RM-CONN20": ("20-pin board-to-board connector", "pcs", (0.35, 0.90), ["SUP-1001"]),
 "RM-RES10K": ("Resistor 10 kOhm 0402, reel of 10,000", "reel", (18.0, 32.0), ["SUP-1001", "SUP-1008"]),
 "RM-CAP100N": ("Capacitor 100 nF 0402, reel of 10,000", "reel", (22.0, 38.0), ["SUP-1001", "SUP-1008"]),
 "RM-ENC-ABS": ("ABS enclosure for 7-inch display unit", "pcs", (4.50, 9.00), ["SUP-1006"]),
 "RM-SNS-CHIP": ("Digital temperature sensor IC, ±0.1 °C", "pcs", (1.80, 3.90), ["SUP-1008"]),
 "RM-PSU-BRICK": ("65 W AC-DC power module, open frame", "pcs", (11.0, 19.0), ["SUP-1004"]),
 "RM-DSP-7IN": ("7-inch IPS LCD panel, 1024x600", "pcs", (24.0, 41.0), ["SUP-1005"]),
 "SP-NOZZLE": ("Pick-and-place nozzle set, type 503", "set", (85.0, 160.0), ["SUP-1011"]),
 "SP-FEEDER8": ("8 mm tape feeder for SMT line", "pcs", (420.0, 780.0), ["SUP-1011"]),
 "EQ-SCOPE": ("4-channel 200 MHz digital oscilloscope", "unit", (3800.0, 6900.0), ["SUP-1003"]),
 "EQ-PSU-BENCH": ("Programmable bench power supply, 3-channel", "unit", (950.0, 1800.0), ["SUP-1003"]),
 "EQ-THERM-CAM": ("Thermal imaging camera for board inspection", "unit", (4200.0, 8800.0), ["SUP-1003"]),
 "EQ-CALIB": ("On-site calibration service, per instrument", "lot", (380.0, 900.0), ["SUP-1003"]),
 "EQ-THERM-CH": ("Thermal chamber servicing and calibration", "lot", (2600.0, 5200.0), ["SUP-1003"]),
 "EQ-AOI-CAM": ("AOI 12 MP camera module with lens kit", "unit", (9800.0, 16500.0), ["SUP-1011"]),
 "CN-ESD-KIT": ("ESD wrist straps and heel grounders, box of 50", "box", (120.0, 260.0), ["SUP-1006", "SUP-1009"]),
 "CN-HEPA": ("HEPA H14 ceiling filter, 1220 x 610 mm", "pcs", (310.0, 520.0), ["SUP-1009"]),
 "CN-CLEANROOM": ("Cleanroom gowns, gloves and wipes bundle", "lot", (650.0, 1400.0), ["SUP-1009"]),
 "SP-AIRCON": ("Air-handling unit belts and filters kit", "kit", (280.0, 640.0), ["SUP-1006"]),
 "IT-LAPTOP": ("14-inch business laptop, 16 GB RAM, 512 GB SSD", "unit", (1350.0, 1890.0), ["SUP-1010"]),
 "IT-MONITOR": ("24-inch IPS monitor", "unit", (190.0, 290.0), ["SUP-1010"]),
 "IT-SWITCH": ("48-port managed network switch", "unit", (1800.0, 3400.0), ["SUP-1010"]),
 "IT-BARCODE": ("Rugged handheld barcode scanner with cradle", "unit", (690.0, 1150.0), ["SUP-1010"]),
 "PK-CARTON": ("Double-wall export carton, 600 x 400 x 400 mm", "pcs", (1.10, 2.60), ["SUP-1007"]),
 "PK-PALLET": ("Heat-treated wooden pallet, 1200 x 1000 mm", "pcs", (14.0, 26.0), ["SUP-1007"]),
 "PK-ESDBAG": ("ESD shielding bag 200 x 300 mm, pack of 100", "pack", (16.0, 29.0), ["SUP-1007"]),
 "LG-FREIGHT": ("Freight forwarding, consolidated 20 ft container", "trip", (1900.0, 4600.0), ["SUP-1012"]),
}
QTY = {"pcs": (200, 6000), "reel": (4, 40), "set": (2, 12), "unit": (1, 6), "lot": (1, 4), "box": (2, 15),
       "kit": (2, 10), "pack": (10, 80), "trip": (1, 3)}
QTY_EQUIP = {"SP-FEEDER8": (2, 10), "PK-PALLET": (40, 300), "RM-DSP-7IN": (200, 1500), "RM-PSU-BRICK": (200, 2500),
             "RM-ENC-ABS": (200, 2500), "CN-HEPA": (6, 40), "IT-LAPTOP": (3, 25), "IT-MONITOR": (4, 30)}

CUSTS = ["Marina Medical Devices", "Pasir Smart Farms", "Orchid Rail Systems", "Seletar Aero Tools", "Bukit Home Automation",
         "Changi Cold Chain", "Kranji Water Tech", "Punggol EV Chargers"]
PROJS = ["ORCA", "KINGFISHER", "HERON", "MANTA", "SWIFT", "IBIS", "PANGOLIN", "MERLION-X"]
PRODS = ["QV-SNS-T200 sensor", "QV-MCU-310 board", "QV-PSU-90W supply", "QV-DSP-10IN display"]
EQUIP = ["the thermal chamber", "the reflow oven profiler", "the ICT fixture", "the X-ray inspection unit", "torque drivers"]
AREAS = ["Cleanroom A (Tuas)", "Cleanroom B (Tuas)", "the SMT hall", "the test laboratory", "the Johor Bahru warehouse office"]
TEAMS = ["Finance", "Sales", "Procurement", "Engineering", "Customer Service"]
DESTS = ["Johor Bahru", "Penang", "Ho Chi Minh City", "Bangkok", "Jakarta", "Manila"]
STATUS = ["Approved"] * 9 + ["Fully received"] * 5 + ["Partially received"] * 3 + ["Pending approval"] * 2 + ["Closed"] * 2
TERMS = ["Net 30 days", "Net 30 days", "Net 45 days", "Net 60 days", "30% deposit with order, balance Net 30 days"]
NOTES = [
 "Supplier to provide a Certificate of Conformance (CoC) and RoHS declaration with the delivery.",
 "Deliver to Receiving Dock 2 between 8 am and 11 am; call the warehouse 30 minutes before arrival.",
 "Partial deliveries are accepted; each delivery must quote this PO number on the delivery order.",
 "Goods must be packed in ESD-safe packaging and labelled with the Quorvia part code.",
 "Quote this PO number on every invoice; invoices without a PO number will be returned.",
 "Moisture-sensitive parts: ship in sealed dry packs with humidity indicator cards.",
]
WH = {"WH-SG01": "WH-SG01 Tuas Warehouse, 18 Tuas Avenue 7, Singapore 639XXX",
      "WH-MY01": "WH-MY01 Johor Bahru Warehouse, Plot 22, Jalan Kempas Utama, Johor Bahru, Malaysia"}


def money(x):
    return f"S${x:,.2f}"


def approver_level(sub):
    if sub <= 5000:
        return "Department Manager"
    if sub <= 50000:
        return "Head of Department"
    return "Chief Financial Officer (CFO)"

# what each item is called in a purpose line, and the purpose template its first line uses
NOUN = {"RM-MCU48": "microcontrollers", "RM-PCB4L": "bare PCBs", "RM-CONN20": "connectors", "RM-RES10K": "passive components",
        "RM-CAP100N": "passive components", "RM-ENC-ABS": "ABS enclosures", "RM-SNS-CHIP": "sensor ICs",
        "RM-PSU-BRICK": "power modules", "RM-DSP-7IN": "LCD panels", "SP-NOZZLE": "nozzle sets", "SP-FEEDER8": "tape feeders",
        "EQ-SCOPE": "an oscilloscope", "EQ-PSU-BENCH": "bench power supplies", "EQ-THERM-CAM": "a thermal imaging camera",
        "EQ-CALIB": "instrument calibration", "EQ-THERM-CH": "thermal chamber servicing", "EQ-AOI-CAM": "AOI camera modules",
        "CN-ESD-KIT": "ESD grounding kits", "CN-HEPA": "HEPA filters", "CN-CLEANROOM": "cleanroom consumables",
        "SP-AIRCON": "air-handling unit kits", "IT-LAPTOP": "laptops", "IT-MONITOR": "monitors", "IT-SWITCH": "network switches",
        "IT-BARCODE": "barcode scanners", "PK-CARTON": "export cartons", "PK-PALLET": "pallets", "PK-ESDBAG": "ESD bags",
        "LG-FREIGHT": "freight"}
PURPOSE = {
 "RM-MCU48": {"Production": "Production build for sales order {so} (QV-MCU-210 boards)",
              "R&D": "Prototype run for project {proj} (next-generation QV-MCU-310 board)"},
 "RM-PCB4L": {"Production": "Production build for sales order {so} (QV-MCU-210 boards)",
              "R&D": "Bare QV-MCU-210 PCBs for the project {proj} prototype rework"},
 "RM-CONN20": "Production build for sales order {so} (QV-MCU-210 boards)",
 "RM-RES10K": "Safety stock top-up of passive components for Line {ln}",
 "RM-CAP100N": "Safety stock top-up of passive components for Line {ln}",
 "RM-SNS-CHIP": {"Production": "Sensor module build for sales order {so} (QV-SNS-T100)",
                 "R&D": "Engineering samples of the QV-SNS-T200 sensor for project {proj}"},
 "RM-PSU-BRICK": "Power supply assembly for sales order {so} (QV-PSU-65W)",
 "RM-ENC-ABS": "Enclosures for the {cust} display order {so}",
 "RM-DSP-7IN": "Display panels for the project {proj} prototype",
 "SP-NOZZLE": "Line {ln} SMT feeder and nozzle spares", "SP-FEEDER8": "Line {ln} SMT feeder and nozzle spares",
 "EQ-SCOPE": "Lab equipment for project {proj} validation", "EQ-PSU-BENCH": "Lab equipment for project {proj} validation",
 "EQ-THERM-CAM": "Lab equipment for project {proj} validation",
 "EQ-CALIB": "Annual calibration of {eq} for ISO audit", "EQ-THERM-CH": "Annual servicing and calibration of the thermal chamber",
 "EQ-AOI-CAM": "Spare AOI camera modules for the final-inspection stations",
 "CN-ESD-KIT": "ESD control consumables for {area}", "CN-HEPA": "Cleanroom HEPA filter replacement for {area}",
 "CN-CLEANROOM": "Cleanroom consumables for {area}", "SP-AIRCON": "Air-conditioning servicing parts for {area}",
 "IT-LAPTOP": "Laptop refresh for the {team} team", "IT-MONITOR": "Monitor replacement for the {team} team",
 "IT-SWITCH": "Network switch upgrade for {area}", "IT-BARCODE": "Warehouse barcode scanners for {wh}",
 "PK-CARTON": "Export cartons for shipments to {dest}", "PK-ESDBAG": "ESD bags for shipments to {dest}",
 "PK-PALLET": "Pallets and packing materials for {wh}", "LG-FREIGHT": "Freight forwarding of finished goods to {dest}",
}
SERVICE = {"EQ-CALIB", "EQ-THERM-CH", "LG-FREIGHT"}
ELECTRONIC = {c for c in ITEMS if c.startswith("RM-")} - {"RM-ENC-ABS"}
MOISTURE = {"RM-MCU48", "RM-SNS-CHIP", "RM-PCB4L"}


def derive_text(pos, keep_purpose=(), keep_note=()):
    """Set each PO's purpose and note from its line items. Planted names stay unique: no 'AOI camera upgrade',
    'Ho Chi Minh City', 'Engineering team', 'reflow oven' or 'MANTA' outside the planted POs."""
    for n, p in enumerate(pos, 1):
        r = random.Random(978_000 + n)
        codes = [l["code"] for l in p["lines"]]
        if n not in keep_purpose:
            t = PURPOSE[codes[0]]
            t = t.get(p["department"], next(iter(t.values()))) if isinstance(t, dict) else t
            text = t.format(so=f"SO-2026-{r.randint(1000, 1999)}", ln=r.randint(1, 4), cust=r.choice(CUSTS),
                            proj=r.choice([x for x in PROJS if x != "MANTA"]),
                            area=r.choice(AREAS[:2] if codes[0] in ("CN-HEPA", "CN-CLEANROOM") else AREAS),
                            eq=r.choice([e for e in EQUIP if "reflow" not in e and "thermal chamber" not in e]),
                            team=r.choice([x for x in TEAMS if x != "Engineering"]), wh=r.choice(list(WH)),
                            dest=r.choice([d for d in DESTS if d != "Ho Chi Minh City"]))
            covered = {NOUN[codes[0]]} | {NOUN[c] for c in codes if PURPOSE[c] == PURPOSE[codes[0]]}
            extra = []
            for c in codes[1:]:
                w = NOUN[c]
                if w not in covered and w not in extra and w.split()[-1] not in text.lower():
                    extra.append(w)
            if extra:
                text += ", plus " + (" and ".join(extra) if len(extra) < 3 else ", ".join(extra[:-1]) + " and " + extra[-1])
            p["purpose"] = text
        if n not in keep_note:
            notes = [NOTES[4]]                                   # quote the PO number on invoices: always fits
            if any(c in ELECTRONIC for c in codes):
                notes += [NOTES[0], NOTES[3]]                    # CoC/RoHS, ESD-safe packaging
            if any(c in MOISTURE for c in codes):
                notes.append(NOTES[5])
            if not set(codes) <= SERVICE:
                notes += [NOTES[1], NOTES[2]]                    # receiving dock, partial deliveries
            if set(codes) & {"EQ-CALIB", "EQ-THERM-CH"}:
                notes.append("On-site work: schedule the visit with the requester at least 3 working days in advance.")
            if "LG-FREIGHT" in codes:
                notes.append("Send the bill of lading and packing list to Quorvia Logistics before the container departs.")
            p["note"] = r.choice(notes)


def make_pos():
    pos = []
    depts = list(DEPTS)
    weights = [30, 14, 12, 12, 12, 20]
    base = dt.date(2026, 1, 5)
    for i in range(1, N + 1):
        dept = R.choices(depts, weights)[0]
        reqs, hod, mgr, cc, pool, purposes = DEPTS[dept]
        p = R.choice(purposes).format(so=f"SO-2026-{R.randint(1000, 1999)}", ln=R.randint(1, 4), cust=R.choice(CUSTS),
                                      proj=R.choice(PROJS), prod=R.choice(PRODS), eq=R.choice(EQUIP), area=R.choice(AREAS),
                                      team=R.choice(TEAMS), wh=R.choice(list(WH)), dest=R.choice(DESTS))
        for planted in ("AOI camera upgrade", "Ho Chi Minh City", "Engineering team", "reflow oven"):
            if planted in p:     # keep the planted test-question POs unambiguous
                p = f"Safety stock top-up of passive components for Line {R.randint(1, 4)}" if dept == "Production" else \
                    f"Consumables for {R.choice(AREAS)}"
        first = R.choice(pool)
        sup_code = R.choice(ITEMS[first][3])
        sup = next(s for s in SUPPLIERS if s[1] == sup_code)
        cands = [c for c in pool if sup_code in ITEMS[c][3]]
        codes = [first] + R.sample([c for c in cands if c != first], k=min(len(cands) - 1, R.randint(0, 3)))
        lines = []
        for c in codes:
            desc, uom, (lo, hi), _ = ITEMS[c]
            qlo, qhi = QTY_EQUIP.get(c, QTY[uom])
            q = R.randint(qlo, qhi)
            if uom == "pcs" and q > 100:
                q = int(round(q, -2))
            up = round(R.uniform(lo, hi), 2)
            lines.append(dict(code=c, desc=desc, qty=q, uom=uom, unit=up, amount=round(q * up, 2)))
        sub = round(sum(l["amount"] for l in lines), 2)
        date = base + dt.timedelta(days=int((i - 1) * 3.1) + R.randint(0, 2))
        wh = "WH-MY01" if (sup[2] == "MY" and R.random() < 0.6) or dept == "Logistics" and R.random() < 0.3 else "WH-SG01"
        gst_rate = GST if sup[5] else 0.0
        po = dict(po_number=f"PO-{2026}-{i:05d}", po_date=date, department=dept, requester=R.choice(reqs), cost_centre=cc,
                  purpose=p, supplier=sup[0], supplier_code=sup[1], supplier_country=sup[2], supplier_address=sup[3],
                  supplier_contact=sup[4], lines=lines, subtotal=sub, gst_rate=gst_rate,
                  delivery_wh=wh, delivery_date=date + dt.timedelta(days=R.randint(10, 45)),
                  payment_terms=R.choice(TERMS), incoterms="DAP" if sup[2] != "SG" else "Delivered (local)",
                  note=R.choice(NOTES), status=R.choice(STATUS), hod=hod, mgr=mgr)
        pos.append(po)

    # --- planted special cases (deterministic, used by the evaluation questions) ---
    def force(i, **kw):
        pos[i - 1].update(kw)
    big = [(12, "AOI camera upgrade on Line 3 (four camera modules)", "EQ-AOI-CAM", 4, 15240.00, "SUP-1011"),
           (47, "Freight forwarding of finished goods to Ho Chi Minh City for the Q3 rollout", "LG-FREIGHT", 14, 4380.00, "SUP-1012"),
           (83, "Laptop refresh for the whole Engineering department", "IT-LAPTOP", 38, 1720.00, "SUP-1010")]
    for i, purpose, code, q, up, sc in big:
        sup = next(s for s in SUPPLIERS if s[1] == sc)
        desc, uom, _, _ = ITEMS[code]
        dept = {"EQ-AOI-CAM": "Quality", "LG-FREIGHT": "Logistics", "IT-LAPTOP": "IT"}[code]
        reqs, hod, mgr, cc, *_ = DEPTS[dept]
        force(i, purpose=purpose, department=dept, requester=reqs[0], cost_centre=cc, hod=hod, mgr=mgr,
              supplier=sup[0], supplier_code=sc, supplier_country=sup[2], supplier_address=sup[3], supplier_contact=sup[4],
              gst_rate=GST if sup[5] else 0.0,
              lines=[dict(code=code, desc=desc, qty=q, uom=uom, unit=up, amount=round(q * up, 2))])
    force(25, status="Cancelled", note=f"CANCELLED on {fmt_date(pos[24]['po_date'] + dt.timedelta(days=4))} — duplicate of an earlier "
          "requisition; do not deliver.")
    force(58, purpose="Replacement network switches and workstations for the Tuas IT room",
          note="URGENT — replaces the network switches that failed in the Tuas IT room; deliver no later than the required delivery date on this PO.",
          payment_terms="Net 30 days")
    force(64, payment_terms="30% deposit with order, balance Net 30 days", status="Pending approval",
          purpose="Export packaging for the project MANTA field-trial shipment")
    for i in (7, 12, 33, 47, 52, 76, 83, 91):
        if pos[i - 1]["status"] in ("Pending approval", "Cancelled"):
            pos[i - 1]["status"] = "Approved"
    force(71, status="Partially received", note="Partial receipt: 60% received on GRN-2026-0912; balance expected next week.")
    # The purpose and note are DERIVED FROM THE LINE ITEMS (QA run 3, C978 v2.2): the draws above pick the purpose
    # and items independently, so a PO could say "barcode scanners" and carry network switches. A separate RNG per PO
    # keeps R's sequence (and every figure in the answer key) unchanged.
    derive_text(pos, keep_purpose={12, 47, 58, 64, 83}, keep_note={25, 58, 71})
    for p in pos:
        p["subtotal"] = round(sum(l["amount"] for l in p["lines"]), 2)
        p["gst"] = round(p["subtotal"] * p["gst_rate"], 2)
        p["total"] = round(p["subtotal"] + p["gst"], 2)
        p["approval_level"] = approver_level(p["subtotal"])
        p["approver"] = {"Department Manager": p["mgr"], "Head of Department": p["hod"]}.get(p["approval_level"], "Ms Evelyn Quah (CFO)")
    return pos


SS = dict(fontName="Helvetica", fontSize=9.5, leading=12.5)
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=colors.HexColor("#0b5394"))
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, leading=15, spaceBefore=6, spaceAfter=2,
                    textColor=colors.HexColor("#0b5394"))
P = ParagraphStyle("p", **SS)
SMALL = ParagraphStyle("s", fontName="Helvetica-Oblique", fontSize=8, leading=10, textColor=colors.grey)


def fmt_date(d):
    return f"{d.day} {d.strftime('%B %Y')}"


def write_pdf(po, path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
                            title=f"Purchase Order {po['po_number']}", author="Quorvia Electronics Pte Ltd (fictitious)",
                            subject="Sample purchase order for the C978 ERP class edition")
    s = []
    s.append(Paragraph("Quorvia Electronics Pte Ltd — Purchase Order", H1))
    s.append(Paragraph("18 Tuas Avenue 7, Singapore 639XXX · GST Reg. No. M9-0000000-X (fictitious) · Issued from Quorvia ERP", SMALL))
    s.append(Spacer(1, 6))
    s.append(Paragraph("Purchase order details", H2))
    for k, v in [("PO number", po["po_number"]), ("PO date", fmt_date(po["po_date"])), ("PO status", po["status"]),
                 ("Purpose", po["purpose"])]:
        s.append(Paragraph(f"<b>{k}:</b> {_x(str(v))}", P))
    s.append(Paragraph("Supplier", H2))
    for k, v in [("Supplier", po["supplier"]), ("Supplier code", po["supplier_code"]), ("Address", po["supplier_address"]),
                 ("Contact", po["supplier_contact"])]:
        s.append(Paragraph(f"<b>{k}:</b> {_x(str(v))}", P))
    s.append(Paragraph("Requested by", H2))
    for k, v in [("Requester", po["requester"]), ("Department", po["department"]), ("Cost centre", po["cost_centre"])]:
        s.append(Paragraph(f"<b>{k}:</b> {_x(str(v))}", P))
    s.append(Paragraph("Delivery", H2))
    for k, v in [("Deliver to", WH[po["delivery_wh"]]), ("Required delivery date", fmt_date(po["delivery_date"])),
                 ("Incoterms", po["incoterms"])]:
        s.append(Paragraph(f"<b>{k}:</b> {_x(str(v))}", P))
    s.append(Paragraph("Line items", H2))
    rows = [["Line", "Item code", "Description", "Qty", "UoM", "Unit price", "Amount"]]
    for n, l in enumerate(po["lines"], 1):
        rows.append([str(n), l["code"], Paragraph(_x(l["desc"]), P), f"{l['qty']:,}", l["uom"], money(l["unit"]), money(l["amount"])])
    t = Table(rows, colWidths=[10 * mm, 24 * mm, 62 * mm, 14 * mm, 12 * mm, 22 * mm, 26 * mm], repeatRows=1)
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 9), ("FONT", (0, 1), (-1, -1), "Helvetica", 9),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dbe7f5")),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa9bb")),
                           ("ALIGN", (3, 1), (-1, -1), "RIGHT"), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    s.append(t)
    s.append(Paragraph("Totals", H2))
    gst_label = "GST 9%" if po["gst_rate"] else "GST 0% (overseas supplier, zero-rated)"
    for k, v in [("Subtotal (before GST)", money(po["subtotal"])), (gst_label, money(po["gst"])),
                 ("Total amount (including GST)", money(po["total"])), ("Currency", "Singapore dollars (SGD)")]:
        s.append(Paragraph(f"<b>{k}:</b> {_x(str(v))}", P))
    s.append(Paragraph("Terms and instructions", H2))
    s.append(Paragraph(f"<b>Payment terms:</b> {_x(po['payment_terms'])}", P))
    s.append(Paragraph(f"<b>Special instructions:</b> {_x(po['note'])}", P))
    s.append(Paragraph("Approval", H2))
    s.append(Paragraph(f"<b>Approval level required:</b> {po['approval_level']} (Quorvia ERP approval matrix, based on the value before GST)", P))
    if po["status"] == "Pending approval":
        s.append(Paragraph(f"<b>Approver:</b> awaiting approval by {po['approver']}", P))
    else:
        s.append(Paragraph(f"<b>Approved by:</b> {po['approver']} on {fmt_date(po['po_date'] + dt.timedelta(days=1))}", P))
    s.append(Spacer(1, 10))
    s.append(Paragraph("Fictitious sample document for training (C978, ERP class edition). Not a real purchase order.", SMALL))
    doc.build(s)


def lc(t):
    """Lower-case a purpose for mid-sentence use, but keep acronyms such as 'AOI'."""
    return t if t[:2].isupper() else t[0].lower() + t[1:]


def questions(pos):
    by = {p["po_number"]: p for p in pos}
    def P_(i):
        return by[f"PO-2026-{i:05d}"]
    q = []
    # 1-6: questions that name the PO by its PURPOSE and ask for a fact printed in ANOTHER section
    for i, fact in [(12, "total"), (47, "approver"), (83, "total"), (58, "delivery_date"), (64, "payment_terms"), (71, "status")]:
        p = P_(i)
        if fact == "total":
            q.append((f"What is the total amount including GST of the purchase order for the {lc(p['purpose'])}?", p, money(p["total"]), "chunking"))
        elif fact == "approver":
            q.append((f"Who approved the purchase order for the {lc(p['purpose'])}?", p, p["approver"].split(" (")[0], "chunking"))
        elif fact == "delivery_date":
            q.append(("What is the required delivery date on the urgent PO that replaces the failed network switches in the Tuas IT room?", p, fmt_date(p["delivery_date"]), "chunking"))
        elif fact == "payment_terms":
            q.append((f"What are the payment terms on the purchase order for the {lc(p['purpose'])}?", p, "30% deposit", "chunking"))
        else:
            q.append(("How much of the PO that was partially received on GRN-2026-0912 has been received so far?", p, "60%", "chunking"))
    q.append(("Why was purchase order PO-2026-00025 cancelled?", P_(25), "duplicate", "chunking"))
    # 8-12: questions that name the PO by its NUMBER — near-identical IDs are where a reranker helps
    for i, fact in [(7, "supplier"), (33, "total"), (52, "delivery_date"), (76, "approver"), (91, "requester")]:
        p = P_(i)
        val = {"supplier": p["supplier"], "total": money(p["total"]), "delivery_date": fmt_date(p["delivery_date"]),
               "approver": p["approver"].split(" (")[0], "requester": p["requester"]}[fact]
        ask = {"supplier": "Which supplier is purchase order {n} placed with?",
               "total": "What is the total amount including GST on purchase order {n}?",
               "delivery_date": "What is the required delivery date for purchase order {n}?",
               "approver": "Who approved purchase order {n}?",
               "requester": "Who requested purchase order {n}?"}[fact].format(n=p["po_number"])
        q.append((ask, p, val, "reranking"))
    return [dict(id=f"Q{n:02d}", question=a, expected_po=p["po_number"], expected_answer=v, focus=f)
            for n, (a, p, v, f) in enumerate(q, 1)]


def main():
    import io
    from reportlab import rl_config
    from syncfs import write_if_changed
    rl_config.invariant = 1          # same input -> same PDF bytes, so an unchanged PO is not rewritten (iCloud conflicts)
    pos = make_pos()
    os.makedirs(os.path.join(OUT, "pdf"), exist_ok=True)
    names = {f"{p['po_number']}.pdf" for p in pos}
    for f in os.listdir(os.path.join(OUT, "pdf")):
        if f.endswith(".pdf") and f not in names and " " not in f:
            os.remove(os.path.join(OUT, "pdf", f))
    changed = 0
    for p in pos:
        buf = io.BytesIO(); write_pdf(p, buf)
        changed += write_if_changed(os.path.join(OUT, "pdf", f"{p['po_number']}.pdf"), buf.getvalue())
    print(f"PO PDFs: {changed} written, {len(pos) - changed} unchanged")
    cols = ["po_number", "po_date", "status", "department", "requester", "purpose", "supplier", "supplier_code",
            "delivery_warehouse", "required_delivery_date", "subtotal_before_gst", "gst", "total_incl_gst",
            "approval_level", "approver", "payment_terms", "line_items"]
    fh = io.StringIO(newline="")
    w = csv.writer(fh)
    w.writerow(cols)
    for p in pos:
        w.writerow([p["po_number"], p["po_date"].isoformat(), p["status"], p["department"], p["requester"], p["purpose"],
                    p["supplier"], p["supplier_code"], p["delivery_wh"], p["delivery_date"].isoformat(),
                    f"{p['subtotal']:.2f}", f"{p['gst']:.2f}", f"{p['total']:.2f}", p["approval_level"], p["approver"],
                    p["payment_terms"], " | ".join(f"{l['code']} x{l['qty']}" for l in p["lines"])])
    write_if_changed(os.path.join(OUT, "po_index.csv"), fh.getvalue())
    qs = questions(pos)
    fh = io.StringIO(newline="")
    w = csv.DictWriter(fh, fieldnames=list(qs[0]))
    w.writeheader()
    w.writerows(qs)
    write_if_changed(os.path.join(OUT, "eval_questions.csv"), fh.getvalue())
    write_if_changed(os.path.join(OUT, "eval_questions.json"), json.dumps(qs, indent=1, ensure_ascii=False))
    lv = {}
    for p in pos:
        lv[p["approval_level"]] = lv.get(p["approval_level"], 0) + 1
    readme = f"""# Quorvia ERP purchase-order dataset (Labs 5-7, 9, 11 and 12)

*Fictitious sample data for the C978 course. Quorvia Electronics Pte Ltd, its suppliers,
people, item codes, addresses and every figure are invented. Not real purchase orders.*

## What is here

| File | What it is |
|---|---|
| `pdf/PO-2026-00001.pdf` … `pdf/PO-2026-00100.pdf` | 100 purchase orders exported from Quorvia ERP, one PDF each |
| `po_index.csv` | One row per PO: the answer key you check the chatbot against |
| `eval_questions.csv` / `eval_questions.json` | 12 test questions with the expected PO and answer, used in Labs 5, 6 and 11 |

Each PDF has the same sections: purchase order details (PO number, date, status, purpose), supplier,
requested by, delivery, line items, totals (subtotal before GST, GST, total), terms and instructions,
and approval. Approval levels follow the Quorvia ERP approval matrix in
[`../quorvia-erp-knowledge-pack/erp-policies-and-approval-matrix.md`](../quorvia-erp-knowledge-pack/erp-policies-and-approval-matrix.md),
on the value **before GST**: {lv.get('Department Manager', 0)} POs need a Department Manager,
{lv.get('Head of Department', 0)} a Head of Department and {lv.get('Chief Financial Officer (CFO)', 0)} the CFO.

## How the labs use it

- **Lab 5** uploads all 100 PDFs through an n8n form into the built-in Simple Vector Store (one PO per chunk, top 15) and answers PO questions in n8n's chat.
- **Lab 6** answers the same questions on the Quorvia ERP Portal website through a webhook.
- **Lab 7** adds a human in the loop: when the chatbot can't answer, it asks for a name and email and escalates by Gmail with a summary of the chat.
- **Lab 9** loads the same 100 POs into the PO Agent's own store in a multi-agent system (a Text Classifier routes each question).
- **Lab 11** (bonus) compares the top 4 chunks with and without a Cohere reranker on four test questions.
- **Lab 12** (bonus) brings semantic chunking and reranking to the portal chatbot.

In these labs you select **all 100 PDFs at once** in the upload form (click the first file, then Ctrl+A / Cmd+A).

The data is regenerated by `build/build_po_dataset.py` (fixed random seed, so the same files every time).
"""
    write_if_changed(os.path.join(OUT, "README.md"), readme)
    print(f"Wrote {len(pos)} PO PDFs, po_index.csv, {len(qs)} eval questions -> {os.path.relpath(OUT, REPO)}")
    print("approval levels:", lv)


if __name__ == "__main__":
    main()
