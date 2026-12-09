from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

OUT = "/home/user/Jworcode/ventures/barber-republic/BarberRepublic_Funding_Options_Note_2026-12-09.pdf"
NAVY = colors.HexColor("#1f2d4a")
GREY = colors.HexColor("#f0f2f6")

base = ParagraphStyle("b", fontName="Helvetica", fontSize=9.3, leading=12.6, spaceAfter=4)
small = ParagraphStyle("s", parent=base, fontSize=8.2, leading=10.8, spaceAfter=0)
cell = ParagraphStyle("c", parent=base, fontSize=8.3, leading=10.6, spaceAfter=0)
cellb = ParagraphStyle("cb", parent=cell, fontName="Helvetica-Bold")
head = ParagraphStyle("h", parent=cellb, textColor=colors.white)
title = ParagraphStyle("t", parent=base, fontName="Helvetica-Bold", fontSize=16, leading=19, textColor=NAVY, spaceAfter=2)
sub = ParagraphStyle("st", parent=base, fontSize=9, textColor=colors.HexColor("#555555"), spaceAfter=8)
h2 = ParagraphStyle("h2", parent=base, fontName="Helvetica-Bold", fontSize=11.2, leading=14, textColor=NAVY, spaceBefore=9, spaceAfter=4)
bul = ParagraphStyle("bl", parent=base, leftIndent=12, bulletIndent=2, spaceAfter=2)

def P(t, s=base): return Paragraph(t, s)
def B(t): return Paragraph(t, bul, bulletText="-")

def table(rows, widths, header=True):
    data = []
    for i, r in enumerate(rows):
        data.append([Paragraph(c, head if (header and i == 0) else cell) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    st = [("VALIGN", (0,0), (-1,-1), "TOP"),
          ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#c4c9d4")),
          ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
          ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4)]
    if header: st.append(("BACKGROUND", (0,0), (-1,0), NAVY))
    for i in range(1, len(rows)):
        if i % 2 == 0: st.append(("BACKGROUND", (0,i), (-1,i), GREY))
    t.setStyle(TableStyle(st))
    return t

def footer(c, d):
    c.saveState()
    c.setFont("Helvetica", 7.5); c.setFillColor(colors.HexColor("#666666"))
    c.drawString(18*mm, 10*mm, "Meridian Intelligence. 9 Dec 2026. Private and confidential. Status IN REVIEW, not investment, legal or tax advice.")
    c.drawRightString(A4[0]-18*mm, 10*mm, "Page %d" % d.page)
    c.restoreState()

S = []
S.append(P("BARBER REPUBLIC: FUNDING OPTIONS NOTE", title))
S.append(P("9 December 2026. For John Webb O'Rourke. Copy for Cuan. Status IN REVIEW (no independent check run, so not DECISION-READY).", sub))
S.append(P("<b>Tags.</b> REPORTED = said by John, Johnny, or in a captured message. ESTIMATE = Meridian modelling (11 Aug 2026 papers), not a quote. CONFIRMED (search) = several public sources agreed on 9 Dec. UNVERIFIED (U) = single source or Meridian judgement. Nothing here is legal, tax or investment advice.", small))

S.append(P("1. The short answer", h2))
S.append(P("There is no single obvious funding route. The material you have shared gives six real options, and the right one depends mainly on what the founders will accept, which is not yet recorded. Most of the investor lists and programmes screened do not fit a UK barber staffing marketplace at this stage. The best-supported path is <b>staged</b>: keep the Ed Lawton bridge clean, prove usage, then raise a small round from warm, UK-based pre-seed or angel investors on light terms. The Wesley Baron / AVM Investments introduction is one warm route within that, not the plan."))

S.append(P("2. Where Barber Republic stands (as far as I can see)", h2))
S.append(B("UK barber staffing marketplace. London first, Manchester held. MVP built by Velocity AI. Pre-revenue. Founder Johnny Shanahan (REPORTED, Meridian files July to Aug)."))
S.append(B("Ed Lawton bridge of £50k is in play. Instrument discussed: convertible note with cap and discount, ASA, or a straight loan. Whether it has closed, and on which terms, is not visible to me (U)."))
S.append(B("Planned seed of £200k to £400k. Haatch's stated entry bar: MVP live for some weeks, real usage, early return on investment (REPORTED)."))
S.append(B("Reuzel letter of intent is non-binding. Investor document and entity names are still being finished (REPORTED, Cuan board 29 Oct and 4 Nov)."))
S.append(B("Shane and John's sweat equity (about 10% milestone-based, REPORTED) is separate from any investor's percentage and not yet sized or split."))
S.append(B("<b>Gap:</b> my latest Barber Republic data is 16 Nov. MVP status, bookings, third-invoice position and current target amount are unknown."))
S.append(B("<b>Founder position (REPORTED, John):</b> Shane and John wanted the founders to follow the startup model. The founders do not want to. Their reasons are not recorded (U)."))

S.append(P("3. The funding ladder already on file (ESTIMATE, 11 Aug)", h2))
S.append(table([
    ["Stage", "When", "Purpose", "Size (ESTIMATE)"],
    ["0 Bridge", "Now", "MVP build (Velocity AI)", "£50,000"],
    ["1 Trial / pre-seed", "Month 4 to 10", "Prove density: about 30 shops and 30+ barbers London, about 15 and 15+ Manchester", "£90k to £150k working range (£75k to £154k itemised)"],
    ["2 Seed", "Month 10 to 12", "Launch both markets", "£300k to £500k"],
    ["3 Series 1", "Month 20 to 24", "Wider UK plus US entry", "£2m to £4m"],
    ["4 and 5", "Month 30+", "Europe, Japan, global, adjacent trades", "£6m to £10m, then £10m+"],
], [28*mm, 26*mm, 76*mm, 44*mm]))
S.append(P("The 11 Aug papers also note that the trial phase is pure cost with no revenue, so the funding for it has to come from somewhere before launch. That is the gap the options below are trying to fill.", small))

S.append(P("4. Every route assessed, from all you have shared", h2))
S.append(table([
    ["Route", "What it is", "Fit for Barber Republic now", "Tag"],
    ["Ed Lawton bridge", "£50k from an existing investor. Note, ASA or loan.", "In play. Terms and instrument need to be clean before anyone else asks. Pro-rata right offered to Ed is a standard answer to dilution.", "REPORTED"],
    ["Founder-led, revenue-funded", "Grow on marketplace fees, no new equity.", "Keeps control, but slow, and the trial phase is cost before revenue.", "Meridian judgement"],
    ["Small angel round, light terms", "A few warm angels. ASA or note, no board seat. SEIS/EIS where eligible.", "Best match to founders' preference plus the seed need. SEIS gives investors 50% income tax relief, EIS 30%. Company eligibility and HMRC advance assurance must be checked.", "CONFIRMED (search) for the reliefs; eligibility U"],
    ["Warm intro: Wesley Baron, AVM Investments Limited", "London. Described as early-stage B2B software investor (Foundersuite) or multi-family office (Altss).", "Worth a call as an information and fit test. Sector may not fit. Cheque size unknown. Officers and FCA status unchecked.", "UNVERIFIED"],
    ["Haatch (named contact)", "Early-stage investor who stated an entry bar.", "Not ready until the MVP shows live usage. Keep the relationship warm.", "REPORTED"],
    ["UK pre-seed and SEIS funds", "SFC Capital, Ascension Ventures (about £100k to £300k for 10 to 20%), Concept Ventures (up to £750k).", "Right stage and country. Single directory source. Expect a proof-first answer.", "CONFIRMED (search), single source"],
    ["Evertrue Capital (UK)", "New London pre-seed fund, about £350k cheques, AI and frontier-tech focus.", "Best stage and cheque match on the 56-fund list, but only if Barber Republic can honestly be presented as AI-driven (matching, pricing, trust).", "CONFIRMED (search)"],
    ["Accelerators: Antler UK, Techstars London, Plug and Play", "Cash for equity plus programme.", "Antler UK is the best programme fit (about £210k for roughly 7 to 10%, sources conflict). Costs equity on top of Ed's note. Intake dates seen have passed, so confirm the next. Techstars and Plug and Play are possible, one source each.", "CONFIRMED (search) for Antler; others U"],
    ["Y Combinator, MassChallenge UK and about 20 other programmes", "Large or themed programmes.", "Poor. YC favours technology and AI. MassChallenge UK 2026 is AI and cyber themed, applications closed. The rest are mostly US, AI or technical-founder programmes.", "CONFIRMED (search) for YC and MassChallenge; rest U"],
    ["Strategic or commercial money (for example Reuzel)", "Partner funding, sponsorship or pilot support.", "Little or no dilution, but the letter of intent is non-binding, so assume no cash from it.", "REPORTED"],
    ["Debt or grant routes", "UK start-up loans, grant schemes.", "No equity, but modest sums and eligibility limits. Not researched in depth.", "UNVERIFIED"],
    ["56 new VC funds list (EverythingStartups)", "Fund size, country and theme only. Check size is members-only.", "Mostly AI, deeptech, biotech, defence, climate and fintech, plus US and Asia. No ready list of investors. Pay for contact data only after a shortlist exists.", "CONFIRMED (search)"],
    ["Matt Smith offer (Instagram)", "Free promise to put a startup in front of 50 to 100 warm investors.", "<b>Do not send material.</b> Identity, address and claims are unverifiable. Only a one-page teaser with no financials or names if tested at all, after asking who the investors are and for references.", "UNVERIFIED"],
], [30*mm, 40*mm, 74*mm, 30*mm]))

S.append(P("5. Strategic fit: the startup model versus what the founders will accept", h2))
S.append(P("The startup model means outside equity, proof first, investor reporting and an eventual institutional round. It is what Haatch, Antler, SFC Capital, Evertrue and AVM all expect. If the founders reject it outright, only these remain realistic: Ed's bridge, revenue, a small angel round on light terms, and strategic money. Each carries a cost:"))
S.append(B("<b>Control versus pace.</b> Staying founder-controlled is slower and may stall the London launch."))
S.append(B("<b>Dilution stacks.</b> Ed (about 9 to 10% on conversion, ESTIMATE), an accelerator (5 to 10%), seed investors and sweat equity (about 10%) together dilute the founder early. Order matters: settle sweat equity before outside percentages are fixed."))
S.append(B("<b>A clean cap table keeps the door open.</b> One instrument for the bridge, no side deals, so a later seed or Series 1 is possible on good terms. Series 1 is where avoiding institutional capital becomes hard."))
S.append(B("<b>Ask the founders why.</b> If the objection is dilution, favour a loan or revenue. If it is control, favour a light-terms angel round. If it is reporting or pace, an accelerator is wrong but angels may be fine."))

S.append(P("6. Options in order, with the recommended path", h2))
S.append(table([
    ["#", "Option", "Pros", "Cons"],
    ["1", "Founder-led and revenue-funded", "Control, no reporting", "Slow, trial phase is pure cost"],
    ["2", "Small angel round, light terms", "Familiar, low friction, SEIS/EIS appeal", "Still dilution, still wants proof"],
    ["3", "Strategic or commercial money", "Little dilution", "Non-binding LOI, partner timing, conditions"],
    ["4", "Debt or grants", "No equity", "Small sums, eligibility, liability"],
    ["5", "Full startup model (accelerator or seed fund)", "Most cash and network", "Exactly what the founders resist"],
    ["6", "<b>Staged hybrid (recommended for discussion, not decided)</b>", "Keeps control and the startup route open", "Needs discipline and evidence"],
], [8*mm, 66*mm, 50*mm, 50*mm]))
S.append(Spacer(1, 4))
S.append(P("<b>The staged hybrid:</b> (a) take the AVM call and any other warm introduction as information only; (b) settle and document the Ed Lawton bridge cleanly; (c) get the MVP live and produce real bookings and a repeat rate, which is what Haatch and UK pre-seed funds price; (d) in parallel, pursue SEIS advance assurance and finish the investor document and one-page teaser with confirmed entity names; (e) then raise a small round from 6 to 8 warm UK angels or pre-seed and SEIS funds on light terms; (f) revisit accelerators or a seed fund only if the founders' appetite changes."))

S.append(P("7. Rules of engagement (apply to every route)", h2))
S.append(B("No commercial or technical commitment without Shane McCarthy's alignment. John speaks to Shane before the Monday evening call."))
S.append(B("A question can be answered live. A material term is not accepted live: \"we will model it and respond in writing.\""))
S.append(B("Share only a one-page teaser, under NDA if more is requested. No financials, names or partner details to unverified contacts."))
S.append(B("Pay nothing up front for introductions. Ask in writing who the investors are, the terms, and for two references."))
S.append(B("Check Companies House officers and the FCA Financial Services Register before engaging any investor intermediary. Take a solicitor's view on financial-promotion rules before any wide distribution."))

S.append(P("8. Open items and decisions", h2))
S.append(B("Barber Republic status since 16 Nov: MVP live, bookings, third invoice, target amount, instrument, and whether Ed's bridge has closed."))
S.append(B("What the founders specifically reject about the startup model, how much cash they need by when, and whether they would accept an angel on light terms."))
S.append(B("Time and attendees of the Monday evening call. Name spelling: John confirms Baron (Johnny wrote Barron)."))
S.append(B("Sweat equity split and whether it is pre or post investor money."))
S.append(B("Adviser checks: SEIS advance assurance, how an accelerator note would sit with Ed's note, financial-promotion rules."))

S.append(P("9. Verification record", h2))
S.append(P("Built from Meridian's Barber Republic papers (3 to 13 Aug 2026) and today's screens: Instagram programme captures (6 searches), the 56-fund list (3 searches), and two searches on Wesley Baron and AVM Investments. Not verified: Barber Republic's position since 16 Nov, each programme's current terms, the other 53 funds on the list, AVM's actual focus, cheque size and regulatory status, and any debt or grant scheme. Full detail and source links are in <font face='Courier'>BarberRepublic_Funding_Routes_From_Instagram_Captures_2026-12-09.md</font>, <font face='Courier'>BarberRepublic_56_New_VC_Funds_Screen_2026-12-09.md</font> and <font face='Courier'>BarberRepublic_Wesley_Barron_AVM_Investments_Review_2026-12-09.md</font> in <font face='Courier'>ventures/barber-republic/</font>.", small))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
                        title="Barber Republic Funding Options Note", author="Meridian Intelligence")
doc.build(S, onFirstPage=footer, onLaterPages=footer)
print(OUT)
