from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_COLOR_INDEX

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(1.8)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(15)

def h(t):
    p = doc.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(17)
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(3)
def para(t, bold=False, hl=False):
    p = doc.add_paragraph(); r = p.add_run(t); r.bold = bold
    if hl: r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    p.paragraph_format.space_after = Pt(4); return p
def bl(t, hl=False):
    p = doc.add_paragraph(style='List Bullet'); r = p.add_run(t)
    if hl: r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph(); r = p.add_run("UHL Risk Register: Meridian review"); r.bold = True; r.font.size = Pt(20)
para("For Cuan. Prepared by Meridian, Mon 14 Dec 2026. DRAFT, private mode only. Not independently checked. Nothing sent outside John's systems.")

h("1. Position")
bl("John chairs the UHL Audit and Risk Committee (ARC).")
bl("CFO Dave Geoghegan sent the updated register on Thu 10 Dec to John, Michael O'Driscoll and Keith Cronin (Paul Candon and Hang Zhao copied). CONFIRMED (Gmail).")
bl("His themes: bad debt, volume leakage, brand and EPOS engagement, cyber, warehouse space. CONFIRMED (Gmail).")
bl("Mon 14 Dec 18:02: Dave sent a one-page summary for the Board. John replied 18:17 that he will respond tonight. CONFIRMED (Gmail).")
bl("Papers issue Tue 15 Dec. Board meets Thu 17 Dec, 2pm.")
bl("Register figures are Dave's, not checked. Whether the Committee agreed the summary is UNVERIFIED. The spreadsheet and the one-page summary have not been opened by Meridian.")

h("2. John's comments to Dave: Meridian view")
bl("Bad debt and late payments: keep. Ask for an aged debtor measure (30, 60, 90 days). Reconcile the Amber rating with the summary's own wording.")
bl("Balance sheet resilience: add as a risk. Reserves, provisions, bank facilities.")
bl("Volume leakage, brand adoption, franchise and membership agreements: each needs an owner, an enforcement step and a date.")
bl("Cyber: owner, residual rating, pen testing and insurance in place or not, NIS2 scope.")
bl("Every risk: status, residual rating, review date.")
bl("Summary wording: say 'for discussion', not the Committee's conclusion.")
bl("Add: capital project funding, loss of key staff. Fix the typo in the summary.")

h("3. ARC proposals for the 17 Dec Board")
bl("Spread risk ownership beyond the CFO.")
bl("ARC reviews the register before every Board.")
bl("Quarterly assurance report to the Board.")
bl("A short, simple risk appetite statement.")
bl("Frame the economy point as 'what has changed since the last review'.", hl=False)
bl("John to add his own specific Board concerns here.", hl=True)

h("4. Draft reply to Dave (for John to edit)")
para("To: Dave, Michael O'Driscoll, Keith Cronin only. Not the CEO or Hang Zhao.", bold=True)
para("Dave,")
para("Thanks for the summary. A few points before papers issue:")
for t in [
 "Please call it 'for discussion', not the Committee's conclusion.",
 "Bad debt and late payments: add an aged debtor measure, and make the Amber rating match the summary's wording.",
 "Add a balance sheet resilience risk: reserves, provisions, bank facilities.",
 "Add capital project funding and loss of key staff.",
 "Volume leakage, brand adoption and the franchise and membership agreements: please add an owner, enforcement step and date to each.",
 "Cyber: owner, residual rating, pen testing and insurance status, and NIS2 scope.",
 "Every risk: status, residual rating and review date.",
 "Please fix the typo in the summary.",
]: bl(t)
para("Can you turn it round tomorrow morning so it issues with the papers?")
para("Best, John")

h("5. Held for John")
bl("Reply to Dave is unsent. Meridian has not seen John's own Gmail draft, so check this against it.", hl=True)
bl("Succession: John speaks to Shane Felle (remuneration committee chair) Tue 15 Dec. Keep it out of the reply to Dave.")
bl("Confirm the economy and Board concerns to add to section 3.", hl=True)
bl("UHL material stays out of the Noesis documents and all public posts.")

doc.save("UHL_Risk_Register_Meridian_Review_2026-12-14.docx")
