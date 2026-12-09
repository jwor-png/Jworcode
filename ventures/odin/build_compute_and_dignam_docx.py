import re
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_COLOR_INDEX

NAVY = RGBColor(0x1f, 0x2d, 0x4a)

def new_doc(footer_text, body_pt=15):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Mm(210), Mm(297)
    s.left_margin = s.right_margin = Mm(18); s.top_margin = s.bottom_margin = Mm(16)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(body_pt)
    st.paragraph_format.space_after = Pt(8)
    for name in ("List Bullet", "List Number"):
        d.styles[name].font.size = Pt(body_pt); d.styles[name].font.name = "Calibri"
    fr = s.footer.paragraphs[0].add_run(footer_text); fr.font.size = Pt(10); fr.font.color.rgb = RGBColor(0x66,0x66,0x66)
    return d

def runs(p, text):
    for part in re.split(r"(\*\*.+?\*\*|\[\[.+?\]\])", text):
        if not part: continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("[["):
            r = p.add_run("[" + part[2:-2] + "]"); r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        else:
            p.add_run(part)

def para(d, text, after=None, size=None):
    p = d.add_paragraph(); runs(p, text)
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if size:
        for r in p.runs: r.font.size = Pt(size)
    return p

def title(d, text, size=24):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(6)

def bullet(d, text):
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(7); runs(p, text)

# =================== 1. MALACHY NOTE ===================
OUT1 = "/home/user/Jworcode/ventures/odin/Immediate_Compute_Requirement_DataCentre_Draft_2026-12-09.docx"
d = new_doc("Indicative only. Not an offer or commitment. 9 December 2026.")
title(d, "Immediate compute requirement")
para(d, "Indicative, for discussion. Figures to be confirmed by our technical team.", after=12, size=13)
for b in [
 "**What we host:** one 8-GPU server (H100 class), running 24/7. Possibly four more GPU servers later [[to be confirmed]].",
 "**19-inch racks:** 1 rack. Up to 2 if we host the four extra servers.",
 "**Power:** about 10 kW for the main server. Up to about 22 kW in total with the four extra.",
 "**CPU:** two server-class CPUs per server [[model to be confirmed]]. The GPUs use most of the power.",
 "**Power feeds:** two independent feeds with UPS and generator backup.",
 "**Cooling:** needs at least 10 kW per rack. Ideally 20 to 25 kW per rack.",
 "**Connectivity:** two diverse carriers.",
 "**Security:** controlled access, lockable cabinet, remote hands.",
 "**Location:** Ireland [[Dublin preferred]].",
 "**Start and term:** from [[January 2027]], for [[12 months]] with the option to extend.",
]:
    bullet(d, b)
para(d, "**What we need to know:** maximum kW per rack you can supply and cool, when space is available, and price per kW per month.", after=0)
d.core_properties.title = "Immediate compute requirement"; d.core_properties.author = "Meridian Intelligence"
d.save(OUT1); print(OUT1)

# =================== 2. NEIL LETTER ===================
OUT2 = "/home/user/Jworcode/ventures/barber-republic/Letter_to_Neil_Dignam_Funding_Route_and_Platform_DRAFT_2026-12-09.docx"
d = new_doc("DRAFT for John's review. Not sent.")
para(d, "Items in yellow are for you to confirm. Not sent.", after=12, size=12)
para(d, "Hi Neil,")
para(d, "Thanks for your note, and sorry for the slow reply. Our own process is still live, so I can't share detail on investors or terms. Please keep this between us. Here is what I would do in your shoes:")
for b in [
 "**Start with a one-page overview** and a short deck.",
 "**Show it working.** Real users, real bookings, repeat use. Funders keep asking for this.",
 "**Use warm introductions**, not mass emails.",
 "**Be careful with consultants.** No upfront fees. Ask who the investors are and get two references. Send me the names you're comparing and I'll give you my view.",
 "**Keep the structure clean.** Take advice on SEIS and EIS if you're aiming at UK investors. Nothing signed until the founders agree.",
]:
    bullet(d, b)
para(d, "On where the platform is, Shane is the best person to say. I'll ask him for a one-page status of what's live and what's still needed, and send it on. [[Confirm after speaking to Shane.]]")
para(d, "Happy to talk it through. Are you free [[day and time]]?")
para(d, "Cheers,", after=2)
para(d, "John", after=0)
d.core_properties.title = "Letter to Neil Dignam (draft)"; d.core_properties.author = "Meridian Intelligence"
d.save(OUT2); print(OUT2)
