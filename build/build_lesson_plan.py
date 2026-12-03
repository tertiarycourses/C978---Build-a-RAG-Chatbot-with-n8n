#!/usr/bin/env python3
"""Generate the non-WSQ Lesson Plan (LP) DOCX in the Tertiary house format.

Cover page + Document Version Control Record + auto TOC + Arial 11pt body +
colour-coded daily schedule tables (9:30am-6:30pm, 8 training hours/day, 1h
lunch, tea within). NO assessment, funding, SSG or TRAQOM content. Day themes,
topics, schedule and labs all come from course_data + the domain data files so
the LP stays aligned with the deck, guide and labs.
"""
import os, sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import course_data as C
# Dynamic domain import — supports ANY number of data_domainN.py files.
import importlib, glob as _glob
def _load_domains():
    acts=[]
    for f in sorted(_glob.glob(os.path.join(HERE,"data_domain[0-9]*.py")),
                    key=lambda q:int("".join(c for c in os.path.basename(q) if c.isdigit()) or 0)):
        n="".join(c for c in os.path.basename(f) if c.isdigit())
        acts+=getattr(importlib.import_module(os.path.basename(f)[:-3]),f"DOMAIN{n}",[])
    return sorted(acts, key=lambda a: a.get("num", 0))   # lab order, not file order (C978 v3.0: bonus Lab 12 sat in DOMAIN1)
ACT=_load_domains()
import prodoc
def _find_repo(start):
    env=os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d=start
    for _ in range(8):
        d=os.path.dirname(d)
        if os.path.isdir(os.path.join(d,"courseware")) and os.path.isdir(os.path.join(d,"labs")): return d
    return os.path.dirname(os.path.dirname(HERE))
REPO=_find_repo(HERE); ASSETS=os.path.join(os.path.dirname(HERE),"assets")

BRAND=RGBColor(0x1F,0x6F,0xEB); DARK=RGBColor(0x11,0x18,0x27); GREY=RGBColor(0x55,0x5B,0x66)
HEADER_FILL="1F6FEB"; TOPIC_FILL="E8F0FE"; BREAK_FILL="FFF4E5"; LUNCH_FILL="FDE9D9"; ASSESS_FILL="E8F7EE"

def lab_titles(nums):
    return "; ".join(f"Lab {a['num']}: {a['title']}" for a in ACT if a['num'] in nums)

# ------------------------------------------------ schedule
# NON-WSQ: no assessment blocks. The schedule is supplied by course_data.SCHEDULE
# as {day: (theme, [(start, end, mins, kind, text), ...])} where kind is one of
# admin/topic/lab/break/lunch/recap. `lab_titles([...])` is available to course
# authors for building the activity text from the lab data.
SCHEDULE=C.SCHEDULE(lab_titles) if callable(getattr(C,"SCHEDULE",None)) else getattr(C,"SCHEDULE",{})
if not SCHEDULE:
    raise SystemExit("course_data.py must define SCHEDULE (dict or callable taking lab_titles)")

# ------------------------------------------------ build document
doc=Document()
normal=doc.styles["Normal"]; normal.font.name="Arial"; normal.font.size=Pt(11)
prodoc.style_headings(doc)

prodoc.add_cover_page(doc,"LESSON PLAN",C.TITLE,C.VERSION.lstrip("v"),
                      org_logo=os.path.join(ASSETS,"tertiary-infotech-logo.png"),
                      course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc,getattr(C,"VERSION_HISTORY",[(C.VERSION.lstrip("v"),C.VERSION_DATE,"Initial release.",C.TRAINER)]))
prodoc.add_toc(doc)

def H(text,level=1):
    h=doc.add_heading(text,level=level); return h

def _daily_timing():
    """Day start-end read from the SAME schedule the LP tables are built from
    (C978 QA fail, 2 Dec 2026: a hard-coded 9:30-6:30 contradicted a 9:00-18:00 day).
    course_data.DAILY_TIMING overrides."""
    t=getattr(C,"DAILY_TIMING",None)
    if t: return t
    try:
        sc=C.SCHEDULE(lambda nums:"") if callable(getattr(C,"SCHEDULE",None)) else C.SCHEDULE
        rows=sc[min(sc)][1]
        return f"{rows[0][0]}–{rows[-1][1]}"
    except Exception:
        return "9:30–18:30"
from docx.oxml import OxmlElement as _OE
from docx.oxml.ns import qn as _qn
def _repeat_header(table):
    """First row repeats on every page; no row splits across a page."""
    for i,row in enumerate(table.rows):
        trPr=row._tr.get_or_add_trPr()
        if i==0 and trPr.find(_qn("w:tblHeader")) is None: trPr.append(_OE("w:tblHeader"))
        if trPr.find(_qn("w:cantSplit")) is None: trPr.append(_OE("w:cantSplit"))
def _keep_table_together(table):
    """A short table never strands its last row(s) on the next page: every row but the last keeps with the next."""
    _repeat_header(table)
    for row in table.rows[:-1]:
        for cell in row.cells:
            for p in cell.paragraphs: p.paragraph_format.keep_with_next=True
H("Course Information",1)
info=[("Course Title",C.TITLE),("Course Reference",C.COURSE_CODE),
      ("Training Provider",C.ORG+"  ("+C.UEN.replace('UEN: ','UEN ')+")"),
      ("Duration",f"{C.DAYS} day{'s' if C.DAYS>1 else ''} · 7.5 instructional hours" + (f" per day ({C.DAYS*7.5:g} hours)" if C.DAYS>1 else "")),
      ("Daily Timing",f"{_daily_timing()} (1-hour lunch; tea breaks outside instructional time)"),
      ("Mode",getattr(C,"MODE","Instructor-led, hands-on practical labs")),
      ("Trainer",C.TRAINER)]
t=doc.add_table(rows=0,cols=2); t.style="Table Grid"
for k,v in info:
    c=t.add_row().cells; c[0].text=""; r=c[0].paragraphs[0].add_run(k); r.bold=True; r.font.size=Pt(10)
    prodoc._shade_cell(c[0],TOPIC_FILL)
    c[1].text=""; c[1].paragraphs[0].add_run(v).font.size=Pt(10)

H("Learning Outcomes",1)
doc.add_paragraph("On completion of this course, learners will be able to:")
for lo in C.LEARNING_OUTCOMES:
    p=doc.add_paragraph(style="List Bullet"); p.add_run(lo).font.size=Pt(10.5)

# NON-WSQ: there is NO assessment for this course. Learning is reinforced through
# the hands-on labs and their verification steps instead.
H("Learning Reinforcement",1)
for a_ in ["Every topic is followed by hands-on labs that learners complete on their own machine.",
           "Each lab ends with a 'Test it' verification step so learners can confirm their own progress.",
           "The trainer circulates during lab time to give individual feedback and unblock learners.",
           "Each topic closes with a recap mapped back to the course learning outcomes."]:
    p_=doc.add_paragraph(style="List Bullet"); p_.add_run(a_).font.size=Pt(10.5)

def set_cell(cell,text,bold=False,size=9.5,color=None,fill=None,align=None):
    cell.text=""; p=cell.paragraphs[0]
    if align: p.alignment=align
    r=p.add_run(text); r.bold=bold; r.font.size=Pt(size); r.font.name="Arial"
    if color: r.font.color.rgb=color
    if fill: prodoc._shade_cell(cell,fill)

KIND_FILL={"topic":TOPIC_FILL,"break":BREAK_FILL,"lunch":LUNCH_FILL,
           "admin":"F3F5F8","recap":"F3F5F8","lab":None,"bonus":"FFF4E5"}

H("Course Schedule",1)
for day,(theme,rows) in SCHEDULE.items():
    H(f"Day {day} — {theme}",2)
    tbl=doc.add_table(rows=0,cols=3); tbl.style="Table Grid"; tbl.alignment=WD_TABLE_ALIGNMENT.CENTER
    hdr=tbl.add_row().cells
    for i,htext in enumerate(["Time","Duration","Topic / Activity"]):
        set_cell(hdr[i],htext,bold=True,size=10,color=RGBColor(0xFF,0xFF,0xFF),fill=HEADER_FILL)
    training=0
    for start,end,mins,kind,text in rows:
        cells=tbl.add_row().cells; fill=KIND_FILL.get(kind)
        set_cell(cells[0],f"{start}–{end}",bold=(kind=="topic"),size=9.5,fill=fill)
        set_cell(cells[1],f"{mins} min",size=9.5,fill=fill)
        set_cell(cells[2],text,bold=(kind=="topic"),size=9.5,fill=fill)
        if kind not in ("lunch","bonus"): training+=mins   # the bonus topic is optional, after class
    # widths
    tbl.autofit=False
    for i,wd in enumerate((Inches(1.15),Inches(0.9),Inches(4.75))):
        tbl.columns[i].width=wd                      # writes w:gridCol, which LibreOffice uses
    for row in tbl.rows:
        row.cells[0].width=Inches(1.15); row.cells[1].width=Inches(0.9); row.cells[2].width=Inches(4.75)
    # `training` excludes lunch but still counts tea breaks, so report both it and
    # the instructional total (tea breaks removed) — the latter is the figure the
    # advertised course duration is based on.
    tea=sum(m for _s,_e,m,k,_t in rows if k=="break")
    inst=training-tea
    r=doc.add_paragraph().add_run(
        f"Total scheduled time: {training} minutes ({training//60} hours) excluding lunch — "
        f"of which {inst} minutes ({inst/60:g} hours) are instructional, plus {tea} minutes of tea breaks.")
    r.italic=True; r.font.size=Pt(9.5); r.font.color.rgb=GREY
    assert training==480, f"Day {day} scheduled minutes = {training}, expected 480"

H("Lab Reference (aligned to course topics)",1)
tt=doc.add_table(rows=0,cols=3); tt.style="Table Grid"
hdr=tt.add_row().cells
for i,htext in enumerate(["Topic","Coverage","Labs"]):
    set_cell(hdr[i],htext,bold=True,size=10,color=RGBColor(0xFF,0xFF,0xFF),fill=HEADER_FILL)
for tp in C.TOPICS:
    acts=[a for a in ACT if a["topic"]==tp["num"]]
    cells=tt.add_row().cells
    set_cell(cells[0],f"Topic {tp['code']}: {tp['title']}",bold=True,size=9.5,fill=TOPIC_FILL)
    set_cell(cells[1],tp.get("weighting","—"),size=9.5,fill=TOPIC_FILL)
    set_cell(cells[2],", ".join(f"Lab {a['num']}" for a in acts),size=9.5)
_keep_table_together(tt)

prodoc.add_page_numbers(doc)
prodoc.enable_update_fields(doc)
OUT=os.path.join(REPO,"courseware",f"LP-{C.SHORT_TITLE}.docx")
for _t in doc.tables[1:]: _repeat_header(_t)   # [0] is the version-control record
doc.core_properties.title=f"Lesson Plan — {C.TITLE}"; doc.core_properties.author=C.ORG
doc.core_properties.last_modified_by=C.ORG
doc.save(OUT)
print("Saved",OUT)
