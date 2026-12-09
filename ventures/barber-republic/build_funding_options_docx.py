import re
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/home/user/Jworcode/ventures/barber-republic/BarberRepublic_Funding_Options_Note_2026-12-09.docx"
NAVY = RGBColor(0x1f, 0x2d, 0x4a)

d = Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Mm(210), Mm(297)
for m in ("left_margin", "right_margin"): setattr(sec, m, Mm(18))
sec.top_margin, sec.bottom_margin = Mm(16), Mm(18)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
st.paragraph_format.space_after = Pt(4)

def runs(p, text, size=None, color=None):
    # **bold** markup, `code` markup
    for part in re.split(r"(\*\*.+?\*\*|`.+?`)", text):
        if not part: continue
        if part.startswith("**"): r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"): r = p.add_run(part[1:-1]); r.font.name = "Consolas"
        else: r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color

def para(text, size=None, style=None):
    p = d.add_paragraph(style=style); runs(p, text, size); return p
def h(text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12.5); r.font.color.rgb = NAVY
def bullet(text): 
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2); runs(p, text)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol); tcPr.append(s)

def table(rows, widths):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, r in enumerate(rows):
        for j, txt in enumerate(r):
            c = t.cell(i, j); c.width = Mm(widths[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            if i == 0:
                shade(c, "1F2D4A"); rr = p.add_run(txt); rr.bold = True; rr.font.size = Pt(9); rr.font.color.rgb = RGBColor(255,255,255)
            else:
                runs(p, txt, size=9)
                if i % 2 == 0: shade(c, "F0F2F6")
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)

# footer
fp = sec.footer.paragraphs[0]
fr = fp.add_run("Meridian Intelligence. 9 Dec 2026. Private and confidential. Status IN REVIEW, not investment, legal or tax advice.")
fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(0x66,0x66,0x66)

p = d.add_paragraph(); r = p.add_run("BARBER REPUBLIC: FUNDING OPTIONS NOTE"); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = NAVY
para("9 December 2026. For John Webb O'Rourke. Copy for Cuan. Status IN REVIEW (no independent check run, so not DECISION-READY).", 9.5)
para("**Tags.** REPORTED = said by John, Johnny, or in a captured message. ESTIMATE = Meridian modelling (11 Aug 2026 papers), not a quote. CONFIRMED (search) = several public sources agreed on 9 Dec. UNVERIFIED (U) = single source or Meridian judgement. Nothing here is legal, tax or investment advice.", 8.5)

h("1. The short answer")
para("There is no single obvious funding route. The material you have shared gives six real options, and the right one depends mainly on what the founders will accept, which is not yet recorded. Most of the investor lists and programmes screened do not fit a UK barber staffing marketplace at this stage. The best-supported path is **staged**: keep the Ed Lawton bridge clean, prove usage, then raise a small round from warm, UK-based pre-seed or angel investors on light terms. The Wesley Baron / AVM Investments introduction is one warm route within that, not the plan.")

h("2. Where Barber Republic stands (as far as I can see)")
for b in [
 "UK barber staffing marketplace. London first, Manchester held. MVP built by Velocity AI. Pre-revenue. Founder Johnny Shanahan (REPORTED, Meridian files July to Aug).",
 "Ed Lawton bridge of £50k is in play. Instrument discussed: convertible note with cap and discount, ASA, or a straight loan. Whether it has closed, and on which terms, is not visible to me (U).",
 "Planned seed of £200k to £400k. Haatch's stated entry bar: MVP live for some weeks, real usage, early return on investment (REPORTED).",
 "Reuzel letter of intent is non-binding. Investor document and entity names are still being finished (REPORTED, Cuan board 29 Oct and 4 Nov).",
 "Shane and John's sweat equity (about 10% milestone-based, REPORTED) is separate from any investor's percentage and not yet sized or split.",
 "**Gap:** my latest Barber Republic data is 16 Nov. MVP status, bookings, third-invoice position and current target amount are unknown.",
 "**Founder position (REPORTED, John):** Shane and John wanted the founders to follow the startup model. The founders do not want to. Their reasons are not recorded (U)."]: bullet(b)

h("3. The funding ladder already on file (ESTIMATE, 11 Aug)")
table([
 ["Stage","When","Purpose","Size (ESTIMATE)"],
 ["0 Bridge","Now","MVP build (Velocity AI)","£50,000"],
 ["1 Trial / pre-seed","Month 4 to 10","Prove density: about 30 shops and 30+ barbers London, about 15 and 15+ Manchester","£90k to £150k working range (£75k to £154k itemised)"],
 ["2 Seed","Month 10 to 12","Launch both markets","£300k to £500k"],
 ["3 Series 1","Month 20 to 24","Wider UK plus US entry","£2m to £4m"],
 ["4 and 5","Month 30+","Europe, Japan, global, adjacent trades","£6m to £10m, then £10m+"]],
 [30,28,72,44])
para("The 11 Aug papers also note that the trial phase is pure cost with no revenue, so the funding for it has to come from somewhere before launch. That is the gap the options below are trying to fill.", 8.5)

h("4. Every route assessed, from all you have shared")
table([
 ["Route","What it is","Fit for Barber Republic now","Tag"],
 ["Ed Lawton bridge","£50k from an existing investor. Note, ASA or loan.","In play. Terms and instrument need to be clean before anyone else asks. Pro-rata right offered to Ed is a standard answer to dilution.","REPORTED"],
 ["Founder-led, revenue-funded","Grow on marketplace fees, no new equity.","Keeps control, but slow, and the trial phase is cost before revenue.","Meridian judgement"],
 ["Small angel round, light terms","A few warm angels. ASA or note, no board seat. SEIS/EIS where eligible.","Best match to founders' preference plus the seed need. SEIS gives investors 50% income tax relief, EIS 30%. Company eligibility and HMRC advance assurance must be checked.","CONFIRMED (search) for the reliefs; eligibility U"],
 ["Warm intro: Wesley Baron, AVM Investments Limited","London. Described as early-stage B2B software investor (Foundersuite) or multi-family office (Altss).","Worth a call as an information and fit test. Sector may not fit. Cheque size unknown. Officers and FCA status unchecked.","UNVERIFIED"],
 ["Haatch (named contact)","Early-stage investor who stated an entry bar.","Not ready until the MVP shows live usage. Keep the relationship warm.","REPORTED"],
 ["UK pre-seed and SEIS funds","SFC Capital, Ascension Ventures (about £100k to £300k for 10 to 20%), Concept Ventures (up to £750k).","Right stage and country. Single directory source. Expect a proof-first answer.","CONFIRMED (search), single source"],
 ["Evertrue Capital (UK)","New London pre-seed fund, about £350k cheques, AI and frontier-tech focus.","Best stage and cheque match on the 56-fund list, but only if Barber Republic can honestly be presented as AI-driven (matching, pricing, trust).","CONFIRMED (search)"],
 ["Accelerators: Antler UK, Techstars London, Plug and Play","Cash for equity plus programme.","Antler UK is the best programme fit (about £210k for roughly 7 to 10%, sources conflict). Costs equity on top of Ed's note. Intake dates seen have passed, so confirm the next. Techstars and Plug and Play are possible, one source each.","CONFIRMED (search) for Antler; others U"],
 ["Y Combinator, MassChallenge UK and about 20 other programmes","Large or themed programmes.","Poor. YC favours technology and AI. MassChallenge UK 2026 is AI and cyber themed, applications closed. The rest are mostly US, AI or technical-founder programmes.","CONFIRMED (search) for YC and MassChallenge; rest U"],
 ["Strategic or commercial money (for example Reuzel)","Partner funding, sponsorship or pilot support.","Little or no dilution, but the letter of intent is non-binding, so assume no cash from it.","REPORTED"],
 ["Debt or grant routes","UK start-up loans, grant schemes.","No equity, but modest sums and eligibility limits. Not researched in depth.","UNVERIFIED"],
 ["56 new VC funds list (EverythingStartups)","Fund size, country and theme only. Check size is members-only.","Mostly AI, deeptech, biotech, defence, climate and fintech, plus US and Asia. No ready list of investors. Pay for contact data only after a shortlist exists.","CONFIRMED (search)"],
 ["Matt Smith offer (Instagram)","Free promise to put a startup in front of 50 to 100 warm investors.","**Do not send material.** Identity, address and claims are unverifiable. Only a one-page teaser with no financials or names if tested at all, after asking who the investors are and for references.","UNVERIFIED"]],
 [30,40,74,26])

h("5. Strategic fit: the startup model versus what the founders will accept")
para("The startup model means outside equity, proof first, investor reporting and an eventual institutional round. It is what Haatch, Antler, SFC Capital, Evertrue and AVM all expect. If the founders reject it outright, only these remain realistic: Ed's bridge, revenue, a small angel round on light terms, and strategic money. Each carries a cost:")
for b in [
 "**Control versus pace.** Staying founder-controlled is slower and may stall the London launch.",
 "**Dilution stacks.** Ed (about 9 to 10% on conversion, ESTIMATE), an accelerator (5 to 10%), seed investors and sweat equity (about 10%) together dilute the founder early. Order matters: settle sweat equity before outside percentages are fixed.",
 "**A clean cap table keeps the door open.** One instrument for the bridge, no side deals, so a later seed or Series 1 is possible on good terms. Series 1 is where avoiding institutional capital becomes hard.",
 "**Ask the founders why.** If the objection is dilution, favour a loan or revenue. If it is control, favour a light-terms angel round. If it is reporting or pace, an accelerator is wrong but angels may be fine."]: bullet(b)

h("6. Options in order, with the recommended path")
table([
 ["#","Option","Pros","Cons"],
 ["1","Founder-led and revenue-funded","Control, no reporting","Slow, trial phase is pure cost"],
 ["2","Small angel round, light terms","Familiar, low friction, SEIS/EIS appeal","Still dilution, still wants proof"],
 ["3","Strategic or commercial money","Little dilution","Non-binding LOI, partner timing, conditions"],
 ["4","Debt or grants","No equity","Small sums, eligibility, liability"],
 ["5","Full startup model (accelerator or seed fund)","Most cash and network","Exactly what the founders resist"],
 ["6","**Staged hybrid (recommended for discussion, not decided)**","Keeps control and the startup route open","Needs discipline and evidence"]],
 [10,64,50,50])
para("**The staged hybrid:** (a) take the AVM call and any other warm introduction as information only; (b) settle and document the Ed Lawton bridge cleanly; (c) get the MVP live and produce real bookings and a repeat rate, which is what Haatch and UK pre-seed funds price; (d) in parallel, pursue SEIS advance assurance and finish the investor document and one-page teaser with confirmed entity names; (e) then raise a small round from 6 to 8 warm UK angels or pre-seed and SEIS funds on light terms; (f) revisit accelerators or a seed fund only if the founders' appetite changes.")

h("7. Rules of engagement (apply to every route)")
for b in [
 "No commercial or technical commitment without Shane McCarthy's alignment. John speaks to Shane before the Monday evening call.",
 "A question can be answered live. A material term is not accepted live: \"we will model it and respond in writing.\"",
 "Share only a one-page teaser, under NDA if more is requested. No financials, names or partner details to unverified contacts.",
 "Pay nothing up front for introductions. Ask in writing who the investors are, the terms, and for two references.",
 "Check Companies House officers and the FCA Financial Services Register before engaging any investor intermediary. Take a solicitor's view on financial-promotion rules before any wide distribution."]: bullet(b)

h("8. Open items and decisions")
for b in [
 "Barber Republic status since 16 Nov: MVP live, bookings, third invoice, target amount, instrument, and whether Ed's bridge has closed.",
 "What the founders specifically reject about the startup model, how much cash they need by when, and whether they would accept an angel on light terms.",
 "Time and attendees of the Monday evening call. Name spelling: John confirms Baron (Johnny wrote Barron).",
 "Sweat equity split and whether it is pre or post investor money.",
 "Adviser checks: SEIS advance assurance, how an accelerator note would sit with Ed's note, financial-promotion rules."]: bullet(b)

h("9. Verification record")
para("Built from Meridian's Barber Republic papers (3 to 13 Aug 2026) and today's screens: Instagram programme captures (6 searches), the 56-fund list (3 searches), and two searches on Wesley Baron and AVM Investments. Not verified: Barber Republic's position since 16 Nov, each programme's current terms, the other 53 funds on the list, AVM's actual focus, cheque size and regulatory status, and any debt or grant scheme. Full detail and source links are in `BarberRepublic_Funding_Routes_From_Instagram_Captures_2026-12-09.md`, `BarberRepublic_56_New_VC_Funds_Screen_2026-12-09.md` and `BarberRepublic_Wesley_Barron_AVM_Investments_Review_2026-12-09.md` in `ventures/barber-republic/`.", 8.5)

d.core_properties.title = "Barber Republic Funding Options Note"; d.core_properties.author = "Meridian Intelligence"
d.save(OUT); print(OUT)
