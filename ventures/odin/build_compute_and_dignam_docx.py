import re
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1f, 0x2d, 0x4a)

def new_doc(footer_text):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Mm(210), Mm(297)
    s.left_margin = s.right_margin = Mm(22); s.top_margin = s.bottom_margin = Mm(20)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    st.paragraph_format.space_after = Pt(6)
    fr = s.footer.paragraphs[0].add_run(footer_text); fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(0x66,0x66,0x66)
    return d

def runs(p, text, size=None):
    # **bold**, [[highlighted to confirm]]
    for part in re.split(r"(\*\*.+?\*\*|\[\[.+?\]\])", text):
        if not part: continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("[["):
            r = p.add_run("[" + part[2:-2] + "]"); r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)

def para(d, text, size=None, after=None, indent=0):
    p = d.add_paragraph(); runs(p, text, size)
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Mm(indent)
    return p

def title(d, text, size=18):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(4)

def h(d, text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = NAVY

def bullet(d, text, size=None):
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2); runs(p, text, size)

def numbered(d, text):
    p = d.add_paragraph(style="List Number"); p.paragraph_format.space_after = Pt(3); runs(p, text)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol); tcPr.append(s)

def table(d, rows, widths, size=9.5):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, r in enumerate(rows):
        for j, txt in enumerate(r):
            c = t.cell(i, j); c.width = Mm(widths[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            if i == 0:
                shade(c, "1F2D4A"); rr = p.add_run(txt); rr.bold = True; rr.font.size = Pt(size); rr.font.color.rgb = RGBColor(255,255,255)
            else:
                runs(p, txt, size)
                if i % 2 == 0: shade(c, "F0F2F6")
    for j, w in enumerate(widths):
        t.columns[j].width = Mm(w)
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[j] * 56.7)))
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)

# =================== 1. COMPUTE REQUIREMENT ===================
OUT1 = "/home/user/Jworcode/ventures/odin/Immediate_Compute_Requirement_DataCentre_Draft_2026-12-09.docx"
d = new_doc("Immediate compute requirement. Draft for discussion, 9 December 2026. Confidential. Not an offer or commitment.")
title(d, "Immediate Compute Requirement")
para(d, "**Indicative data centre specification for discussion with operators**", 12, after=2)
para(d, "Draft for discussion. 9 December 2026. Prospective customer: name withheld. This note is an indicative requirement only. It is not an offer, an order or a commitment of any kind, and the figures are to be confirmed by the customer's technical team before any agreement.", 10)
para(d, "Items shaded yellow are still to be confirmed.", 10)

h(d, "1. What is needed, in one list")
table(d, [
 ["#", "Item", "Requirement", "Basis"],
 ["1", "Equipment to host", "One 8-GPU H100-class server (the \"reserved node\"), running 24 hours a day, 7 days a week. Up to four further high-end GPU servers for local inference and model adaptation [[model and specification to be confirmed]]. Either customer-owned equipment, or operator-supplied GPU capacity [[to be decided]].", "Compute plan"],
 ["2", "19-inch racks", "1 rack for the 8-GPU server, with its network switch and power distribution. Up to 2 racks if the four further servers are hosted as well. Standard 42U racks [[to be confirmed]].", "Derived from items 1 and 3"],
 ["3", "Power (IT load)", "8-GPU server: about 10 kW at full load. Four further servers: up to about 3 kW each. Total: about 10 kW for the node alone, and up to about 22 kW if all five servers are hosted.", "Indicative planning figures. [[Confirm against the server models chosen.]]"],
 ["4", "Power feeds and backup", "Two independent power feeds (A and B), UPS and generator backup.", "Indicative"],
 ["5", "Cooling and density", "Operator to state the maximum kW per rack it can cool. Minimum useful: about 10 kW per rack. Preferred: 20 to 25 kW per rack (high-density air or liquid-assisted), so the whole requirement fits in one or two racks.", "Indicative"],
 ["6", "Connectivity", "At least two diverse carriers. Uplink of at least [[10 Gbps, to be confirmed]]. Cross-connect to major cloud providers and an internet exchange where available.", "Indicative"],
 ["7", "Security and access", "24-hour controlled access, lockable cabinet or cage, CCTV, and remote hands for basic work.", "Indicative"],
 ["8", "Location", "Republic of Ireland. [[Dublin region preferred, to be confirmed.]]", "To be confirmed"],
 ["9", "Start date and term", "From [[January 2027, to be confirmed]]. Initial term of [[12 months]], with the right to extend and to add racks.", "Compute plan: the reserved node is a one-year commitment"],
 ["10", "Burst capacity", "Occasional extra GPU capacity, up to about 30,000 H100 GPU-hours a year, which may come from the operator or from elsewhere.", "Compute plan"],
], [8, 30, 94, 38])

h(d, "2. How the numbers are built")
for b in [
 "**GPUs.** 8 GPUs at about 0.7 kW each is about 5.6 kW. With the CPUs, memory, fans and networking, servers of this class are typically rated at about 10 kW at full load. These are typical manufacturer ratings for this class of server and are to be confirmed against the model chosen.",
 "**CPU.** A server of this class carries two server-class CPUs [[model to be confirmed]]. The GPUs, not the CPUs, drive the power draw.",
 "**Racks.** An 8-GPU server takes about 8U of a 42U rack. Space is not the limit. Power and cooling per rack decide the number of racks.",
 "**Four further servers.** Up to about 3 kW each is a planning allowance [[to be confirmed when the specification is fixed]].",
 "**Total facility power.** The operator's own overhead for cooling and distribution is applied to the IT load (its PUE figure). It is the operator's number, not part of this requirement."]:
    bullet(d, b, 10.5)

h(d, "3. Questions for operators")
for q in [
 "What is the maximum power per rack you can supply and cool, and by what method (air, rear-door or direct-to-chip liquid)?",
 "Can you offer 10 kW and 20 to 25 kW racks, with A and B power feeds?",
 "What capacity is available now, and from what date? Can you reserve a further rack or two next to it?",
 "Price per kW per month, setup costs, cross-connect and remote hands charges, and the notice and minimum term.",
 "Carriers and connectivity available, and cross-connects to cloud and internet exchange.",
 "Do you supply GPU capacity yourselves, or only space and power?",
 "Any restrictions on high-density GPU equipment, on power metering, or on customer access hours."]:
    numbered(d, q)

h(d, "4. Status")
para(d, "Indicative requirement for discussion. The technical team will confirm the server specification, power and cooling needs before any commitment. Nothing in this note commits the customer to space, price or term.", 10)
d.core_properties.title = "Immediate Compute Requirement"; d.core_properties.author = "Meridian Intelligence"
d.save(OUT1); print(OUT1)

# =================== 2. NEIL DIGNAM LETTER ===================
OUT2 = "/home/user/Jworcode/ventures/barber-republic/Letter_to_Neil_Dignam_Funding_Route_and_Platform_DRAFT_2026-12-09.docx"
d = new_doc("DRAFT for John's review. Not sent. Confidential.")
para(d, "**DRAFT FOR REVIEW. Not sent.** Items shaded yellow are for you to confirm or complete before it goes.", 9, after=10)
para(d, "[[Date of sending]]", after=2)
para(d, "Neil Dignam", after=0); para(d, "Operations Director, Barber Barber UK Group", after=0); para(d, "By email", after=10)
para(d, "Dear Neil,")
para(d, "**Funding route and platform update**")
para(d, "Thank you for your note of 25 November, and for the kind words. Apologies for the delay in replying. To be accurate about our own position, our process is still live and not concluded, so I cannot share details of investors, terms or timing, and I would ask you to treat this letter as confidential. What I can do is answer your questions in general terms and say what I would do in your position. [[Adjust any point below to reflect your own experience.]]")

para(d, "**Your questions, in order**", after=3)
qa = [
 ("The route and the order.", "I would work in this order. First, a clear one-page overview and a short deck. Second, evidence that the platform works. Third, approach funders through warm introductions from people who know you, not mass outreach. Fourth, take legal and tax advice before accepting any term sheet or any intermediary. A cold list of investors rarely fits stage, sector and country, and I would not send confidential material to anyone you have not identified."),
 ("What funders need before they seriously consider it.", "Who the founders are, what the product does today, who is using or paying for it, and a clear ask: the amount, the instrument, what it buys and by when."),
 ("Pilot results and trial data.", "Practice varies, but investors at this stage commonly want a live product used by real customers for some weeks, with numbers: users, completed bookings, repeat rate and an early view of return on investment. If you are pre-launch, expect to be asked when that evidence will exist. [[Add specifics from your own conversations if you wish.]]"),
 ("The decks.", "A one-page overview, plus a deck of about ten to fourteen slides: problem, solution, a short demonstration, traction, market, business model, team, the ask and use of funds. Each slide should rest on one number. What helps most is a short live demonstration and a plain statement of what is proven and what is not."),
 ("The financials.", "A simple model with its assumptions stated: monthly for the first eighteen months and yearly to year three, covering revenue, unit costs, hiring and cash runway, with a cautious and an upside case. A little less detail is better than false precision."),
 ("Consultants.", "I would be careful. Ask who the investors are, what the fee is and for two references. Avoid upfront fees, keep any agreement short and non-exclusive, and check the company on Companies House and the FCA register. Help with the deck and the model is a separate and cheaper service than introductions. Send me the names and terms you are comparing and I will give you an honest view."),
 ("Pitfalls.", "Keep the instruments and the cap table clean: one instrument per round and no side deals. Settle the founders' own positions before outside percentages are fixed. Take advice on SEIS and EIS if UK investors are the target, as eligibility has to be confirmed. Do not over-claim. Use a confidentiality agreement before sharing anything sensitive, and agree between the founders before anything is signed or promised."),
]
for i,(a,b) in enumerate(qa,1):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(5)
    r = p.add_run(f"{i}. {a} "); r.bold = True
    runs(p, b)

para(d, "**Where the platform is**", after=3)
para(d, "The current position of the MVP is best given by Shane and the team who built it. I will ask Shane for a one-page status covering what is live today, what still needs to be done to be ready for funders, and what is needed to launch, and I will send it to you once I have it. [[Confirm after speaking to Shane.]] I will not pass on figures or timelines I have not checked with him.")
para(d, "I would also be glad to share a template overview and a model outline [[once cleared with Shane]].")
para(d, "I will come back to you in the next few days and we can agree the best way forward. A call [[proposed day and time]] would be the easiest way to cover it.")
para(d, "Kind regards", after=14)
para(d, "John Webb O'Rourke", after=0)
d.core_properties.title = "Letter to Neil Dignam (draft)"; d.core_properties.author = "Meridian Intelligence"
d.save(OUT2); print(OUT2)
