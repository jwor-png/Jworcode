import re
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/home/user/Jworcode/ventures/noesis/Noesis_Group_NDA_Meridian_Review_and_Draft2_2026-12-09.docx"
NAVY = RGBColor(0x1f, 0x2d, 0x4a)
BLUE = RGBColor(0x0b, 0x4f, 0xb3)

d = Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Mm(210), Mm(297)
sec.left_margin = sec.right_margin = Mm(22)
sec.top_margin, sec.bottom_margin = Mm(20), Mm(20)
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.space_after = Pt(6)

def add_runs(p, text, size=None, base_color=None):
    # **bold**, {{inserted text}} in blue, `code`
    for part in re.split(r"(\*\*.+?\*\*|\{\{.+?\}\})", text):
        if not part: continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("{{"):
            inner = part[2:-2]
            # allow bold inside inserted text
            for sub in re.split(r"(\*\*.+?\*\*)", inner):
                if not sub: continue
                if sub.startswith("**"):
                    r = p.add_run(sub[2:-2]); r.bold = True
                else:
                    r = p.add_run(sub)
                r.font.color.rgb = BLUE
                if size: r.font.size = Pt(size)
            continue
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if base_color: r.font.color.rgb = base_color

def para(text, size=None, indent=0, after=None, align=None, keep=False):
    p = d.add_paragraph()
    if indent: p.paragraph_format.left_indent = Mm(indent)
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if align: p.alignment = align
    if keep: p.paragraph_format.keep_with_next = True
    add_runs(p, text, size); return p

def title(text, size=17):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(6)

def h1(text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(13.5); r.font.color.rgb = NAVY

def h2(text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(11.5)

def bullet(text, size=None):
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2); add_runs(p, text, size); return p

def pagebreak():
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol); tcPr.append(s)

def table(rows, widths, size=9):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, r in enumerate(rows):
        for j, txt in enumerate(r):
            c = t.cell(i, j); c.width = Mm(widths[j]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            if i == 0:
                shade(c, "1F2D4A"); rr = p.add_run(txt); rr.bold = True; rr.font.size = Pt(size); rr.font.color.rgb = RGBColor(255,255,255)
            else:
                add_runs(p, txt, size)
                if i % 2 == 0: shade(c, "F0F2F6")
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    d.add_paragraph().paragraph_format.space_after = Pt(2)

fp = sec.footer.paragraphs[0]
fr = fp.add_run("Noesis Group NDA: Meridian review and Draft 2. 9 Dec 2026. Private and confidential. Not legal advice.")
fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(0x66,0x66,0x66)

# ====================== PART A ======================
title("NOESIS GROUP CONFIDENTIALITY AND NON-DISCLOSURE AGREEMENT")
title("Meridian Review of Draft 1, with Revised Draft 2", 13)
para("**Date:** 9 December 2026. **For:** John Webb O'Rourke, to pass to Jürgen for review. **Reviewed:** Draft 1 dated 9 December 2026, prepared by Cuan (9 pages: notes page, agreement, three schedules). **Status:** IN REVIEW. Meridian is not a solicitor. No independent check has been run, so this is not DECISION-READY. The group's solicitors must review before anyone signs, and nobody signs without Shane McCarthy's alignment.")
para("**Revision note (9 December).** This version includes John's answers of 9 December: party names corrected (John Webb O'Rourke, with the CRO name shown as an alias; Jeremiah Hudner, known as Diarmuid Hudner; Colin Clarke), Andrew Sharkey is a full Participant (joining as public relations officer), Mainly Velocity Limited is in the group, a non-circumvention clause (2.12) is added, and Schedule 4 is drafted in full. The document is aimed at the seven people at the top table.", 10)
para("**Tags.** UNVERIFIED (U) marks an Irish-law or factual point that I believe is right but could not confirm here, so counsel must confirm it. REPORTED means taken from your instructions or the earlier Noesis papers on file. **How to read Part B:** text in {{blue}} is new or changed from Draft 1. Black text is unchanged.", 10)

h1("Part A. Review notes")
h2("A1. Verdict")
para("**Do not sign Draft 1 as it stands, but it is a sound base and close.** The structure is good: one agreement for the whole group, a broad definition, return and deletion, a protected-disclosure carve-out, a Company-held trust for the group companies, and a deed of accession for newcomers. I recommend you **do not approve it as final**. Instead, send **Draft 2 (Part B)** to Jürgen, then to the group's solicitors. Draft 2 fixes eight issues I think matter before signing (A3), adds more than a dozen smaller improvements (A4, including non-circumvention and the clauses added on 9 December), and gives my view on the open choices the draft left to you (A5).")
para("The two points I would not leave to the lawyers at the end are **item 1 (the AI tools clause, which as drafted catches your own use of Cuan and Meridian)** and **item 2 (who is allowed to see the investor identity)**.")

h2("A2. What Draft 1 does well")
for b in [
 "Broad definition of Confidential Information, covering information received before signing and the existence of discussions (clause 1).",
 "Public statements and media need the Company's written approval (clause 2.5). Good for a private raise.",
 "Protected disclosures, reporting to the Gardaí or a regulator, and compulsion by law are carved out (clauses 4.2 and 4.3). A court would look for these.",
 "No authority to bind the group, and directors' and secretary's own legal duties are preserved (clauses 8.2 and 8.3).",
 "Existing agreements continue (clause 11), and the Company holds the benefit for each group company on trust (clause 10.2).",
 "Notes page is honest about open points. No home addresses are included, as you asked."]: bullet(b, 10.5)

h2("A3. Priority changes (in order)")
items = [
 ("1. Clause 2.7 (approved channels and AI tools) catches your own use of Cuan and Meridian.",
  "As drafted, nobody may put Confidential Information into any messaging app, cloud service or AI tool the Company has not approved, and the approved list is blank. On day one, ordinary WhatsApp traffic and any use of AI tools for group work would be a technical breach, including the work you do through Cuan and Meridian on Noesis matters.",
  "Do not sign until Schedule 4 (approved channels) is filled in. Draft 2 adds Schedule 4, says no AI tool is approved by default, and requires written confirmation of the tool's data-handling terms (storage, retention, whether inputs train a model, who can access) before approval. You, Shane and Jürgen need to decide which tools go on the list. Meridian and Cuan should be assessed on the same basis as any other tool, not assumed to be approved."),
 ("2. No tiering: Draft 1 lets any Participant share anything with any other Participant who 'needs it for their role'.",
  "Seven people, including an external PR adviser, would be able to pass investor identity, bank details and term sheets among themselves. Your 16 Nov comments on the Sharkey NDA said to check investor-side confidentiality before more is shared. Investor and counterparty confidentiality terms are often narrower than this NDA, and the investor or its London lawyers may restrict who can see the raise.",
  "Draft 2 adds 'Restricted Information' (clause 3.3): the Company can mark information as restricted to named people, and nobody may pass it on under clause 3.1(a). Use it for investor identity, term sheets, FDI filings and bank credentials. Schedule 2 now also lists information received from third parties under their own confidentiality terms."),
 ("3. Execution and enforcement are tangled with the Participants' own interests.",
  "Shane signs as director and Participant, you sign as secretary and Participant, and under clause 10 the Company decides whether to sue a Participant. If the alleged breach is by a director or the secretary, those same people control the Company's decision. This is also the 'independent director' point from the 12 Nov governance papers. Whether a company contracting with its own officers needs a board resolution or disclosure of interests is a point for counsel (U, Companies Act 2014).",
  "Draft 2 adds clause 10.3 (decision to enforce against a director, secretary or officer is taken by the other directors or an independent director) and a clause 13.10 (independent legal advice). Add a board resolution approving the NDA that records each director's and the secretary's interest. Counsel to confirm the execution formalities for the Company (U)."),
 ("4. Consideration and the deed question (the notes page choice 4(a)).",
  "The draft recites one euro and 'mutual promises', but covers information already received. Past benefit is a weak form of consideration in Irish contract law (U). A one euro payment must also actually be paid to each of eight people.",
  "Recommend **executing as a deed**, witnessed. It avoids the consideration question and the one euro mechanics, and it suits the retrospective cover. Draft 2 keeps the one euro wording as a bracketed alternative so counsel can choose. Counsel to confirm (U)."),
 ("5. Group companies: the trustee mechanism is the weakest link (choice 4(c)).",
  "A company that has not signed generally cannot enforce a contract in Ireland (U), and the notes page itself says so. A trust of the Company's rights for each group company is a recognised workaround but is less certain than direct rights, and Schedule 1 includes a company not yet incorporated (Asterial Labs Limited).",
  "Recommend the Company signs as drafted, **and each active group company signs a short accession** (Schedule 3 can be adapted), with new companies added on incorporation. Counsel decides. Draft 2 leaves the trust wording and adds a bracketed note."),
 ("6. Scope reaches into your other interests, and theirs.",
  "'Directly or indirectly about any group company' plus 'personal gain outside the Group' could be read to reach information about each Participant's other ventures, offices and investments. For you that includes Meridian, Velocity, the UHL and AHL roles and Ambrion. The earlier Noesis governance paper said UHL and AHL material must stay out of the group. It also does not say that a Participant may discuss their own pay, equity and personal data with their own adviser or family.",
  "Draft 2 adds clause 2.10: this is not a non-compete, information about a Participant's other businesses that is not also about the Group is not Confidential Information, and a Participant may discuss their own terms with their own advisers. It also adds a new carve-out 3.1(e) for their own solicitor. Velocity is inside the group, so your interest in it should be recorded in the group's register of interests (counsel to confirm the mechanism, U), and Barber Republic material should be kept out."),
 ("7. A day-one breach and no baseline.",
  "Clause 9.1 covers information received before signing, but nothing records what each person has already done with it. The Sharkey review made the same point (the gap since 14 Nov).",
  "Draft 2 adds clause 2.11: each Participant confirms they have not disclosed Confidential Information other than as the Agreement would have allowed, or has told the Company in writing before signing. Anything disclosed to the PR adviser, the investor side or elsewhere should be listed before the date of signature."),
 ("8. Whistleblowing carve-out should override everything, and be complete.",
  "Clause 4.3 is good, but clause 11 ('the stricter obligation applies') could be read to import a stricter clause from another agreement and cut across it. It also names the Gardaí and 'a regulator' but not the main Irish bodies, and a Participant has no express right to take their own legal advice.",
  "Draft 2 makes 4.3 prevail over any other agreement, refers to the Protected Disclosures Act 2014 'as amended' (U on the amending Act), lists the Corporate Enforcement Authority, the Data Protection Commission, Revenue, the Central Bank and other regulators, and allows disclosure to a Participant's own solicitor."),
]
for ttl, issue, fix in items:
    h2(ttl)
    para("**Issue.** " + issue, 10.5, after=3)
    para("**Fix in Draft 2.** " + fix, 10.5, after=6)

h2("A4. Smaller points (all reflected in Draft 2)")
for b in [
 "**Parties list formatting.** Draft 1 runs parties 2 to 8 together in one paragraph. Draft 2 sets each party on its own line.",
 "**Define 'involved'.** Clause 9.2 runs five years from when a person 'stops being involved'. Draft 2 defines it as the end of the last of any office, employment, engagement or shareholding.",
 "**Permitted Purpose** now expressly includes a director's, secretary's or officer's duties.",
 "**Return and deletion (clause 6).** Former directors and the secretary may keep board papers and records needed to defend a claim or inquiry, and backups that cannot be deleted may remain until overwritten, kept confidential.",
 "**Public domain exception (clause 4.1).** Does not apply to personal data, and a combination of items is not public just because each item is.",
 "**Prospective investors and banks.** New clause 3.1(d) permits disclosure to actual or prospective investors, lenders and banks, and their advisers, under a written confidentiality undertaking the Company has approved. Needed for the raise and for the Bank of Ireland or AIB process.",
 "**No-contact clause (new 2.9)**, as recommended for Sharkey: no contact with investors, banks, regulators (other than protected disclosures) or journalists about group funding or banking unless it is part of the role the Company has agreed.",
 "**Variation and lists.** The Company can update Schedules 1, 2 and 4 by written notice. New Participants are approved by a director other than the person being added, and the Company keeps a register of Participants.",
 "**Notices.** Draft 2 adds the Company's own address (registered office) and email addresses.",
 "**Non-circumvention (new clause 2.12, at John's request).** Each Participant must not use Confidential Information or an introduction made through the Group to bypass the Group with its investors, banks, partners or customers, or take an opportunity the Group is pursuing, while Involved and for [twelve] months after. Counterparties the Participant already knew before the Group introduced them are excluded. A non-compete is left to each individual agreement.",
 "**Added on John's instruction (9 December):** non-solicitation of people (2.13), no third-party information (2.14), no partnership or employment created (8.5), each person liable for their own breach only (10.4), 24-hour security incident notice with data-protection handling (2.6), and survival and ending (9.3).",
 "**Added in full on John's instruction (9 December):** family and household rule (2.15), declaration of interests with a new Schedule 5 (2.16), inside information and listing (2.17), group intellectual property (5.3), escalation before court (13.11) and Company board approval (13.12). Each is drafted as a firm clause for Jürgen and counsel to confirm or remove.",
 "**Title.** Now 'Confidentiality, Non-Disclosure and Non-Circumvention Agreement', since it contains restraints beyond confidentiality.",
 "**Cross-enforcement (clause 10.2).** Draft 1 lets any Participant enforce against any other. That could be used in disputes between individuals. Draft 2 brackets it for counsel."]: bullet(b, 10.5)

h2("A5. My view on the open choices in the notes page")
table([
 ["Choice in Draft 1", "My recommendation", "Tag"],
 ["4(a) Simple contract with one euro, or a deed with a witness", "Deed. Draft 2 keeps the one euro wording as a bracketed alternative.", "Counsel to confirm (U)"],
 ["4(b) Five years after involvement ends, with trade secrets protected for as long as they stay confidential", "Keep. Five years is a common and defensible figure. Counsel to confirm the trade secrets wording against the Irish rules (U).", "U"],
 ["4(c) Whether group companies also sign", "Yes. Company signs as trustee and each active group company signs a short accession.", "Counsel to confirm (U)"],
 ["4(d) Whether to name Matheson as the reviewing firm", "Not until its fee terms are settled, as Cuan suggested. Leave the firm unnamed.", "Cuan's note"],
 ["5 Existing agreements continue, stricter term wins", "Keep, but the protected-disclosure carve-out must override any stricter clause (clause 11 in Draft 2).", ""],
 ["8 People not covered (Mike Molloy, Malachy Harkin, others)", "Agree. They sign the Schedule 3 accession (or a one-to-one NDA) before receiving anything. Consider a lighter form for staff.", ""],
 ["Andrew Sharkey as a Participant", "Decided by John: he joins this agreement as public relations officer, under a contract with Noesis or Asterial. His earlier NDA continues as an addition (clause 11). Use Restricted Information (clause 3.3) to keep investor identity and term sheets away from him, and clause 2.5 now lets him make Company-approved statements.", "Decided"],
], [58, 88, 24])

h2("A6. Still open")
for b in [
 "**Schedule 4 decisions** (John, Shane, Jürgen): the group's official email accounts and domain; the messaging app accepted for coordination and whether a more secure second channel is wanted for Restricted Information; the one shared workspace for documents; whether any AI tool is approved now and on what terms; the transition date for tools already in use; and who approves additions.",
 "**Independent director.** None has been appointed. Clause 10.3 and Schedule 4 approvals sit with the other directors for now. Appointing one would strengthen both.",
 "**Execution.** Counsel to confirm how the Company executes (two directors, or a director and the secretary) given that the signatories are also Participants.",
 "**Non-circumvention period** (12 months in brackets) and whether each individual agreement carries a matching clause.",
 "**Non-compete.** Not in this document. Any non-compete belongs in each Participant's individual agreement.",
 "**Clauses added on 9 December** (2.15, 2.16, 2.17, 5.3, 13.11, 13.12 and Schedule 5) are drafted in full. Counsel and the Participants still need to confirm each one stays in, especially 5.3 (which duplicates the individual agreements if they already assign IP) and 2.15."]: bullet(b, 10.5)

h2("A7. Questions for Jürgen")
for b in [
 "Is a deed the right route, and how should the Company execute it (two directors, or a director and secretary) given the signatories' own interests?",
 "Should the trust-for-group-companies wording stay, or should each active group company accede directly?",
 "Are the scope and period of the non-circumvention clause (2.12) and the non-solicitation clause (2.13) reasonable and enforceable as restraints on trade, and should each individual agreement carry matching clauses (U)? Do the restraints bind employees and directors differently from contractors (U)?",
 "Does every individual agreement, including the Performance B agreement, already assign intellectual property to the right company, so clause 5.3 can be deleted? Do any individual agreements contain confidentiality, non-compete or non-solicit terms that conflict with this Agreement?",
 "Should there be a mediation step before court (13.11), and what does the board need to record to approve an agreement with its own directors and secretary (13.12, U)?",
 "Is a family and household rule (2.15) wanted, and is the declaration of interests (2.16 and Schedule 5) better placed in this document or in a separate governance document?",
 "Should Participants be able to enforce against each other, or only the Company and the group companies?",
 "Is five years after involvement the right period, and is the trade secrets wording adequate under the Irish trade secrets rules (U)?",
 "Are the protected-disclosure and regulator references complete, and correct as to the amending legislation (U)?",
 "Does clause 3.3 (Restricted Information) fit with what the investor side will require? If the investor has its own confidentiality terms, which prevails?",
 "If the group later considers a listing, are further insider-information and market-abuse controls needed beyond this NDA (U)?"]: bullet(b, 10.5)

h2("A8. Table of changes, Draft 1 to Draft 2")
table([
 ["Clause", "Change", "Why"],
 ["Parties", "Each party on its own line. Names corrected per John (9 Dec).", "Formatting, confirmed names"],
 ["1 Definitions", "Added 'Involved', 'Restricted Information'. Widened 'Permitted Purpose'.", "Clarity, tiering"],
 ["2.2", "Cross-refers to 2.10.", "Other interests"],
 ["2.7", "Approved channels recorded in Schedule 4. No AI tool approved by default.", "Item 1"],
 ["2.9 (new)", "No-contact with investors, banks, regulators, media.", "Sharkey review point"],
 ["2.10 (new)", "Not a non-compete. Other ventures and own terms excluded.", "Item 6"],
 ["2.11 (new)", "Pre-signing disclosure confirmation.", "Item 7"],
 ["2.12 (new)", "Non-circumvention, while Involved and [12] months after.", "John's request"],
 ["2.13 (new)", "Non-solicitation of people, [12] months.", "Pairs with 2.12"],
 ["2.14 (new)", "No third-party information brought in.", "UHL, AHL, former employers"],
 ["2.15, 2.16, 2.17 (new)", "Family and household rule. Declaration of interests (Schedule 5). Inside information and listing.", "Gaps, added 9 Dec"],
 ["2.6", "24-hour notice. Company handles regulator notifications.", "Security incidents"],
 ["5.3 (new)", "Group IP confirmation. Counsel to remove if the individual agreements already assign it.", "IP ownership"],
 ["8.5, 9.3, 10.4 (new)", "No partnership or employment. Survival and ending. Several liability.", "Completeness"],
 ["13.11, 13.12 (new)", "Escalation before court. Company board approval.", "Governance"],
 ["2.5", "Carve-out for Company-approved statements by a PR role.", "Sharkey as PR officer"],
 ["3.1", "Added investors, lenders and banks (d) and own solicitor (e). Approval by a director other than the Participant.", "Raise, advice"],
 ["3.3 (new)", "Restricted Information.", "Item 2"],
 ["4.1, 4.3", "Narrower public domain exception. Fuller protected disclosures, overriding other agreements.", "Item 8"],
 ["6", "Records for former officers. Backups.", "Practicality"],
 ["7.2 (new)", "Company's own data protection notice to Participants.", "Data protection (U)"],
 ["9.2", "Uses 'Involved'.", "Clarity"],
 ["10.2, 10.3 (new)", "Cross-enforcement bracketed. Independent decision to enforce against an officer.", "Item 3"],
 ["11", "Greater protection applies, subject to 4.3. Performance B bracketed.", "Item 8"],
 ["12", "Approval by another director. Register of Participants.", "Control"],
 ["13.2, 13.6, 13.10 (new)", "Update of Schedules. Notices. Independent legal advice.", "Practicality"],
 ["Schedules 1 to 4", "Mainly Velocity included. Items 10 and 11 added to Schedule 2. New Schedule 4 written in full.", "Items 1, 2, 5"]
], [30, 86, 54])

h2("A9. Additional comments")
for b in [
 "**Send Part B only to the group.** Part A contains my commentary, including conflicts-of-interest points about individual Participants. It is for you and Jürgen. Before the agreement goes to the seven, remove Part A, and remove the blue marking and the square-bracketed drafting notes once decisions are made.",
 "**Restraints must be reasonable.** Clauses 2.12 and 2.13 are restraints on trade. Irish courts generally enforce them only if they protect a legitimate interest and go no further than needed (U). I kept them to people and counterparties met through the Group, with a twelve-month tail and an exclusion for relationships that pre-date the Group. A wider clause risks being void. Counsel should test the periods and the consideration, which is another reason to execute as a deed.",
 "**Employees, directors and contractors.** Courts treat restraints on employees more strictly than on commercial parties (U). Sharkey is joining under a contract with Noesis or Asterial, and the employer mapping in the 12 Nov papers shows who is employed by which company. Counsel should check each person's status against the restraints.",
 "**Harmonise with the individual agreements.** This Agreement says the stricter or more protective term applies (clause 11). That avoids gaps but can create inconsistency over time. Counsel should read this Agreement alongside each individual agreement and the Performance B agreement, align definitions, and decide which document is the home for each restraint.",
 "**Pat Carroll's practice.** If information passes to his firm's staff as Representatives, clause 2.8 makes him answerable for them. Confirm his firm's staff are bound by written confidentiality terms and his professional duties, and that bookkeeping is on an approved system (Schedule 4).",
 "**Signing logistics, if the seven sign tomorrow.** A deed needs a witness for each signature, preferably someone who is not a party (U). Counterparts and electronic signature are allowed under clause 13.7, but counsel should confirm they work for a deed (U). Schedule 4 Part 3 may not be complete by then. Part 4 (transitional use) covers tools already in use, provided each person lists them under clause 2.11 before signing. My recommendation is that nobody signs until Jürgen and the solicitors have reviewed it, and that you do not rush the signature because the table is meeting.",
 "**Record keeping.** Clause 12.2 requires a register of Participants and Restricted Information designations. Appoint who keeps it (you, as secretary, is the natural owner) and keep all seven signed originals together.",
 "**Your own tools and Meridian.** Clause 2.7 and Schedule 4 treat the assistants behind Cuan and Meridian like any other AI tool. Assess them against the Schedule 4 checks and record the outcome. Meridian's own working files for group matters sit in this repository, so the repository's access controls also need to be on the approved list."]: bullet(b, 10.5)

h2("A10. Verification record")
para("Read in full: all nine pages of Draft 1, including the notes page. Cross-checked against the Noesis governance overview (12 Nov), the Noesis briefing check, and the Sharkey NDA comments (16 Nov) already on file. I did not search for or confirm any Irish statute, case or CRO record for this review. Every legal statement above marked U comes from my general understanding and must be confirmed by counsel. Part B is a proposal for a solicitor to settle, not a finished legal document.", 10)

pagebreak()

# ====================== PART B ======================
title("NOESIS GROUP: CONFIDENTIALITY, NON-DISCLOSURE AND NON-CIRCUMVENTION AGREEMENT")
para("**DRAFT 2 FOR REVIEW.** Revised by Meridian Intelligence from Draft 1 prepared by Cuan, 9 December 2026. Not legal advice. To be reviewed by Jürgen, then by the group's solicitors, before anyone signs. Text in {{blue}} is new or changed from Draft 1.", 10)
para("**Dated [ ] December 2026**")

h2("Parties")
for t in [
 "1. **NOESIS AI AGENT SYSTEM LIMITED**, a company registered in Ireland (company number 805939) (\"**the Company**\"), acting for itself and as trustee for each Group Company; {{[counsel to confirm whether each active Group Company should also sign or accede directly]}} and",
 "2. **Shane McCarthy**;",
 "3. **John Webb O'Rourke** {{(also recorded in the Companies Registration Office as John Michael Webb O'Rourke)}};",
 "4. **Patrick (Pat) Carroll**;",
 "5. **Thomas (Tom) Stapleton**;",
 "6. {{**Andrew Sharkey**;}}",
 "7. {{**Colin Clarke**}}; and",
 "8. {{**Jeremiah Hudner, known as Diarmuid Hudner**}}",
]:
    para(t, indent=6, after=2)
para("(each a \"**Participant**\" and together \"**the Participants**\").")

h2("Background")
para("A. The Company and the other Group Companies are developing, financing and preparing to launch a group of artificial intelligence companies and their technology, in which the Participants have roles or interests.")
para("B. Each Participant has received or will receive information about the Group that is confidential, commercially sensitive and valuable, including information about banking, investment and funding, intellectual property and the identities of the people and organisations the Group deals with.")
para("C. The parties wish to protect that information, for the benefit of each Group Company and of each other, on the terms of this Agreement.")

h2("Agreed terms")
h2("1. Definitions")
para("1.1 In this Agreement:")
para("\"**Authorised Person**\" means a person to whom disclosure is permitted under clause 3.")
para("\"**Confidential Information**\" means all information, in any form (written, oral, electronic, visual or otherwise), that relates directly or indirectly to the Group, any Group Company, its business, affairs, finances, owners, officers, people, plans, technology or dealings, that a Participant receives or obtains, whether before or after the date of this Agreement, and whether or not marked confidential. It includes everything in Schedule 2, the existence and content of discussions and negotiations, and any notes, analyses or copies made from such information. It does not include information that falls within clause 4.1{{, or information excluded by clause 2.10}}.")
para("\"**Group**\" means the Company and each Group Company.")
para("\"**Group Company**\" means each company listed in Schedule 1 and any other company that is, from time to time, owned or controlled (directly or indirectly) by the Company or formed to form part of the Noesis group of companies.")
para("{{\"**Involved**\" means holding any office, employment, engagement, shareholding or other interest in any Group Company, and a person stops being Involved on the date the last of those ends.}}")
para("\"**Permitted Purpose**\" means carrying out the Participant's role in, {{(including their duties as a director, secretary or officer of any Group Company)}} or protecting the Participant's {{lawful}} interest in, the Group, as agreed with the Company from time to time.")
para("\"**Representatives**\" means a person's employees, agents, advisers and anyone acting for or at the direction of that person.")
para("{{\"**Restricted Information**\" means Confidential Information that the Company has designated in writing (email is enough) as restricted to named persons.}}")
para("1.2 References to a \"company\" include a company formed after the date of this Agreement. References to \"writing\" include email.")

h2("2. Confidentiality obligations")
para("2.1 Each Participant shall keep all Confidential Information strictly confidential and shall not disclose it to any person except as permitted by this Agreement.")
para("2.2 Each Participant shall use Confidential Information only for the Permitted Purpose and for no other purpose, and shall not use it to the disadvantage of the Group or for personal gain outside the Group{{, subject to clause 2.10}}.")
para("2.3 Each Participant shall apply to Confidential Information at least the same care as they apply to their own most sensitive information, and no less than reasonable care.")
para("2.4 Each Participant shall not copy, photograph, record, forward or summarise Confidential Information beyond what the Permitted Purpose needs, and shall keep copies in secure places.")
para("2.5 Without the Company's prior written approval, no Participant shall make any public statement, post, interview, press release or social media comment, or give any briefing to the media, that refers to the Group, its funding, its banking, its technology or its plans, or that identifies any investor, bank, adviser or counterparty. {{This clause does not stop a Participant whose role includes public relations from making a statement that the Company has approved in advance in writing, within the terms of that approval.}}")
para("2.6 Each Participant shall tell the Company at once{{, and in any event within twenty-four (24) hours,}} in writing, if they become aware of any actual or suspected loss, theft or unauthorised use or disclosure of Confidential Information, and shall give reasonable help to contain and remedy it. {{Where personal data is affected, the Company decides what notifications are made to regulators and individuals, and the Participant shall give it the information it needs to make them on time.}}")
para("2.7 Each Participant shall use only the communication channels, accounts, devices and storage that the Company has approved from time to time {{and recorded in Schedule 4}} for Confidential Information, and shall not put Confidential Information into any messaging application, cloud service or artificial intelligence tool that the Company has not approved. {{No artificial intelligence tool is approved unless Schedule 4 lists it. The Company shall approve a tool only after it has the tool's written data-handling terms (including storage location, retention, access, and whether inputs are used to train any model).}} [Approved channels to be agreed and recorded by the Company {{before this Agreement is signed}}.]")
para("2.8 Each Participant is responsible for any breach of this Agreement by their Representatives, and shall make sure each Representative who receives Confidential Information from them is told of, and bound to, equivalent obligations.")
para("{{2.9 Unless it is part of the role the Company has agreed with the Participant in writing, no Participant shall contact any actual or prospective investor, lender, bank, regulator, journalist or other counterparty of the Group about the Group's funding, banking or transactions. This clause does not restrict anything permitted by clause 4.3.}}")
para("{{2.10 This Agreement is not a non-compete and does not stop a Participant carrying on any business, office or investment of their own outside the Group, subject to clause 2.12. [Any non-compete belongs in each Participant's individual agreement with the Group.] Information about a Participant's other businesses, offices and investments, and information that a Participant owns or holds under separate duties, is not Confidential Information unless it is also information about the Group. A Participant may discuss their own terms of engagement, remuneration, equity and personal data with their own advisers and with the Company. A Participant may not use or disclose Confidential Information in doing any of these things.}}")
para("{{2.11 Each Participant confirms that, before signing, they have not disclosed Confidential Information to any person other than as this Agreement would have permitted, except for the disclosures they have listed to the Company in writing before signing. [Disclosures to the PR adviser, the investor side and any other person to be listed before signature.]}}")

para("{{2.12 **Non-circumvention.** While a Participant is Involved, and for [twelve (12)] months after they stop being Involved, they shall not, directly or indirectly, use Confidential Information, or any introduction made to them through the Group, to: (a) deal with or solicit any investor, lender, bank, partner, customer, supplier or other counterparty of the Group, for any funding, financing, banking, transaction or commercial arrangement within the scope of the Group's business, in a way that bypasses the Group or reduces or excludes its opportunity; or (b) take for themselves or for any other person any opportunity, transaction or relationship that the Group is pursuing or has pursued and that they learned of through the Group. This clause does not apply to: a counterparty with whom the Participant had a relationship before it was introduced through the Group; anything the Company has agreed in writing; or anything permitted by clause 4.3. [Counsel to confirm that the scope and period are reasonable and enforceable in Ireland as a restraint on trade (U), and whether each Participant's individual agreement should carry a matching clause.]}}")

para("{{2.13 **Non-solicitation of people.** While a Participant is Involved, and for [twelve (12)] months after they stop being Involved, they shall not, directly or indirectly, solicit, induce or hire any employee, officer or contractor of the Group with whom they worked, or about whom they learned through the Group, to leave or reduce their work for the Group. A general advertisement not aimed at those people is not a breach. This clause does not apply to anything the Company has agreed in writing or anything permitted by clause 4.3. [Counsel to confirm scope and period (U), as for clause 2.12.]}}")
para("{{2.14 **No third-party information.** No Participant shall bring into the Group, or use for the Group, confidential information that belongs to another person (including a current or former employer, client, or any other business or office of the Participant) and that they are not free to use or disclose. A Participant who believes they hold any such information shall tell the Company at once and shall not share it.}}")
para("{{2.15 **Family and household.** A Participant shall not disclose Confidential Information to a spouse, partner, family member or any other member of their household, except to say that they hold a role in the Group.}}")
para("{{2.16 **Declaration of interests.** Each Participant shall declare to the Company in writing, before signing and promptly after any change, each outside business, office or investment of theirs that could conflict or overlap with the Group, in the form in Schedule 5.}}")
para("{{2.17 **Inside information and listing.** Each Participant acknowledges that if any Group Company, or a company in which the Group holds an interest, seeks to have its securities admitted to trading, or is party to a transaction involving such securities, Confidential Information may be inside information under market abuse law. A Participant shall not deal in any such securities, or encourage or help another person to deal, on the basis of Confidential Information. Each Participant shall follow any insider list, closed period or dealing rule the Company notifies, and acknowledges that this Agreement does not replace those rules. [Counsel to confirm the market abuse requirements that would apply (U).]}}")

h2("3. Permitted disclosure")
para("3.1 A Participant may disclose Confidential Information only:")
for t in [
 "(a) to another Participant, to the extent that person needs it for their role in the Group {{(but not Restricted Information, see clause 3.3)}};",
 "(b) to the Group's solicitors, accountants, bankers and other professional advisers, to the extent they need it and are bound by a duty of confidence;",
 "(c) to a bank, the Companies Registration Office, the Revenue Commissioners {{or any other}} regulator or public body, to the extent the Group's own compliance or a transaction approved by the Company requires; {{(including any foreign direct investment screening filing),}}",
 "{{(d) to an actual or prospective investor, lender or bank, or their advisers, under a written confidentiality undertaking that the Company has approved;}}",
 "{{(e) to the Participant's own solicitor or accountant, to obtain advice on this Agreement or on their own position, if that adviser is bound by a duty of confidence; and}}",
 "{{(f)}} to any other person the Company has approved in advance in writing, signed by a director of the Company {{other than the Participant seeking the approval}}.",
]:
    para(t, indent=8, after=3)
para("3.2 A disclosure under clause 3.1{{(a) to (f)}} does not change the confidential nature of the information.")
para("{{3.3 The Company may designate Confidential Information as Restricted Information by written notice to the persons named in it. A Participant who receives Restricted Information shall pass it only to the persons named, or to advisers under clause 3.1(b) or regulators under clause 3.1(c), and not to any other Participant, even if clause 3.1(a) would otherwise apply. Information about the identity of any investor, a term sheet, a foreign direct investment filing and any bank credentials is intended to be designated as Restricted Information.}}")

h2("4. Exceptions, legal compulsion and protected disclosures")
para("4.1 Clause 2 does not apply to information that the Participant can show: (a) is or becomes public other than through a breach of this Agreement or another duty of confidence; (b) was lawfully known to the Participant, free of any duty of confidence, before they received it from or through the Group; (c) was independently developed by the Participant without use of Confidential Information; or (d) was lawfully received from a third party who was free to disclose it. {{This clause does not apply to personal data, and a combination of items of information is not public just because each item is.}}")
para("4.2 A Participant may disclose Confidential Information to the extent required by law, a court or a regulator. Where the law allows, they shall tell the Company first, and give it a reasonable opportunity to object, and shall disclose only what is required.")
para("4.3 Nothing in this Agreement {{or in any other agreement between a Participant and any Group Company}} prevents or restricts a Participant from making a protected disclosure under the Protected Disclosures Act 2014 {{(as amended)}}, from reporting a suspected offence to the Gardaí, {{the Corporate Enforcement Authority, the Data Protection Commission, the Revenue Commissioners, the Central Bank of Ireland}} or any other regulator{{, from taking legal advice}}, or from doing anything the law requires or protects. {{This clause overrides any other provision of this Agreement or of any other agreement.}}")

h2("5. Ownership and no licence")
para("5.1 All Confidential Information, and all intellectual property in it, stays with the Group Company that owns it or the person who disclosed it. This Agreement does not transfer or license any right to any Participant.")
para("5.2 This Agreement does not change who owns any work or idea a Participant has created, which is governed by the Participant's separate agreements with the Group.")
para("{{5.3 **Group intellectual property.** Each Participant confirms that any intellectual property they create for the Group is, or on creation will be, owned by the Group Company the Company designates, and shall sign any document reasonably needed to confirm this. [Counsel to check each Participant's individual agreement and remove this clause if it already assigns this.]}}")

h2("6. Return and destruction")
para("6.1 On the Company's written request, and in any event when a Participant stops being {{Involved}} in the Group, the Participant shall promptly return or permanently delete all Confidential Information and copies in their possession or control, and confirm in writing that they have done so.")
para("6.2 A Participant may keep copies that the law requires them to keep, or that their professional rules require, {{and, in the case of a former director, secretary or officer, minutes, board papers and records of their own decisions to the extent they reasonably need them to defend or respond to a claim or inquiry. A Participant may also keep electronic backups that cannot reasonably be deleted, until they are overwritten. All such copies}} {{remain subject to this Agreement and shall be kept confidential.}}")

h2("7. Personal data")
para("7.1 Where Confidential Information includes personal data, each Participant shall handle it in line with the General Data Protection Regulation and the Data Protection Act 2018, shall use it only for the Permitted Purpose, and shall keep it secure.")
para("{{7.2 The Company shall give each Participant the information about its own handling of their personal data that data protection law requires. [Counsel to confirm.]}}")

h2("8. No commitment, no authority, no waiver")
para("8.1 This Agreement does not oblige any party to enter into any transaction or relationship, to disclose any particular information, or to invest in or fund the Group.")
para("8.2 No Participant has authority, because of this Agreement, to bind any Group Company or make any commitment on its behalf.")
para("8.3 This Agreement adds to, and does not replace, the legal and fiduciary duties of any Participant who is a director, secretary or officer of a Group Company.")
para("8.4 Disclosure of legal advice or privileged material between the parties or to their advisers is not intended to waive privilege, and the parties shall take reasonable steps to preserve it.")
para("{{8.5 Nothing in this Agreement makes any party the partner, agent or employee of another, or creates any employment relationship.}}")

h2("9. Duration")
para("9.1 This Agreement takes effect on the date written above and covers Confidential Information received before and after that date.")
para("9.2 A Participant's obligations continue for five (5) years after the date they stop being {{Involved}} in the Group, except that obligations about trade secrets, source code, models, prompts, data sets and personal data continue for as long as that information stays confidential. [Duration to be confirmed with counsel.]")
para("{{9.3 **Survival and ending.** A Participant who stops being Involved remains bound as set out in clause 9.2, and this Agreement continues between the Company and the other Participants. If the Company ends this Agreement by written notice, the obligations for Confidential Information already received continue under clause 9.2. Ending this Agreement, or a Participant ceasing to be bound, does not affect any right or liability that arose before it, and clauses 4, 5, 6, 7, 10, 11 and 13 continue for as long as needed to give effect to those obligations.}}")

h2("10. Remedies")
para("10.1 Each party agrees that damages alone may not be an adequate remedy for breach of this Agreement, and that the Company, any Group Company and any Participant may seek an injunction, an order for specific performance, an account of profits and any other relief, in addition to damages.")
para("10.2 Each Participant gives these promises to the Company (for itself and as trustee for each Group Company) [and to each other Participant, and each of them may enforce them]{{ [counsel to confirm whether Participants should be able to enforce against each other, or only the Company and the Group Companies]}}. The Company holds the benefit of this Agreement for each Group Company on trust and may enforce it on their behalf.")
para("{{10.3 Where the alleged breach is by a director, the secretary or an officer of the Company, any decision to enforce this Agreement, or to waive a breach, is taken on behalf of the Company by the directors other than that person, or by an independent director where one has been appointed.}}")
para("{{10.4 Each Participant is liable only for their own breach and for the breach of their Representatives under clause 2.8, and not for the breach of any other Participant. This does not limit the Company's rights.}}")

h2("11. Other agreements")
para("11.1 This Agreement is additional to any other confidentiality or non-disclosure agreement or clause between a Participant and the Company or any Group Company, including the confidentiality agreement with Andrew Sharkey, each Participant's individual agreement with the Group {{[and the Performance B agreement]}}. If any of them conflicts with this Agreement, the provision giving greater protection to Confidential Information applies, {{but nothing in any of them overrides clause 4.3.}}")

h2("12. New Participants")
para("12.1 The Company may, by written approval signed by a director {{other than the person being added}}, add any person as a Participant. The new Participant shall sign a deed of accession in the form in Schedule 3, and from then on is a party to this Agreement.")
para("{{12.2 The Company shall keep a register of the Participants, their signed copies, the date each became a Participant, and any Restricted Information designations.}}")

h2("13. General")
para("13.1 **Entire agreement.** This Agreement is the whole agreement between the parties about its subject matter, subject to clause 11.")
para("13.2 **Variation.** A change to this Agreement has effect only if it is in writing and signed by the Company and by each Participant it affects{{, except that the Company may update Schedule 1, Schedule 2 and Schedule 4 by written notice to the Participants}}.")
para("13.3 **Assignment.** No Participant may assign or transfer any right or obligation under this Agreement without the Company's written consent.")
para("13.4 **Severance.** If any provision is found invalid or unenforceable, the rest continues, and the provision shall be read down to the extent needed to make it valid.")
para("13.5 **Waiver.** A failure or delay in exercising a right is not a waiver of it.")
para("13.6 **Notices.** A notice under this Agreement shall be in writing and sent to {{the Company at its registered office from time to time, and to a Participant at}} the address or email address that the recipient last gave the Company in writing.")
para("13.7 **Counterparts and electronic signature.** This Agreement may be signed in counterparts and by electronic signature, and each signed counterpart is an original. {{[If executed as a deed, counsel to confirm that electronic signature and witnessing arrangements are valid.]}}")
para("13.8 **Consideration.** {{[If executed as a simple contract:]}} In consideration of the Participants' access to Confidential Information and of the mutual promises in this Agreement, and of the sum of one euro paid by the Company to each Participant (receipt acknowledged), the parties agree to be bound by this Agreement. {{[Recommended alternative: execute as a deed. To be decided with counsel.]}}")
para("13.9 **Governing law and courts.** This Agreement and any dispute arising from it are governed by the laws of Ireland, and the courts of Ireland have exclusive jurisdiction.")
para("{{13.10 **Independent advice.** Each Participant confirms that they have had the opportunity to take independent legal advice before signing, and that the Company's solicitors act for the Company only.}}")
para("{{13.11 **Escalation.** Before starting court proceedings (other than for urgent interim relief), the parties involved shall try in good faith to resolve a dispute by discussion between the directors who are not involved, and then by mediation if that fails.}}")
para("{{13.12 **Company approval.** The Company confirms that its board has approved this Agreement by resolution recording the interests of each director and the secretary. [Counsel to confirm what the Companies Act 2014 requires (U).]}}")

pagebreak()
h2("Signatures")
para("**Signed for and on behalf of NOESIS AI AGENT SYSTEM LIMITED, for itself and as trustee for each Group Company:**")
para("Director: Shane McCarthy")
para("Signature: ______________________________ Date: ______________")
para("Secretary: John Webb O'Rourke")
para("Signature: ______________________________ Date: ______________")
para("{{[Counsel to confirm the execution formalities for the Company. Consider a board resolution approving this Agreement and recording each director's and the secretary's interest. If an independent director is appointed before signing, consider executing by that director.]}}", 10)
para("**Signed by each Participant:**")
for n in ["Shane McCarthy", "John Webb O'Rourke", "Patrick (Pat) Carroll", "Thomas (Tom) Stapleton",
          "Andrew Sharkey", "Colin Clarke", "Jeremiah Hudner, known as Diarmuid Hudner"]:
    para(n, after=2)
    para("Signature: ______________________________ Date: ______________", after=6)
para("[If executed as a deed: each signature to be witnessed. Witness name, signature and date to be added under each.]", 10)

pagebreak()
h2("Schedule 1: Group Companies")
para("The Group Companies at the date of this Agreement are:")
for t in [
 "1. Noesis AI Agent System Limited (805939)",
 "2. Asterial Limited (804907)",
 "3. Asterial Labs Limited (ordered for incorporation, not yet incorporated)",
 "4. Phronethos LLM Limited", "5. Zubelsala Limited", "6. Sancelvio Limited", "7. Soliditas AI Limited",
 "8. Praeco AI Media Limited", "9. Táirseach AI Limited", "10. Sensai Personalised Intelligence Limited",
 "11. Inneall AI Limited", "12. Fabrica AI Limited", "13. Verdeur AI Limited", "14. Matutina AI Limited", "15. Paritas AI Limited",
 "16. Mainly Velocity Limited (804908)"]:
    para(t, indent=8, after=1)
para("together with any other company that is later owned or controlled by the Company or formed as part of the group.")

h2("Schedule 2: Examples of Confidential Information")
para("This list is for illustration. It does not limit the definition in clause 1.")
for t in [
 "1. **Banking and finance:** bank accounts, applications, mandates, signatories, identification and tax details, account numbers, credit and funding arrangements, cash positions, payments and budgets.",
 "2. **Investment and funding:** any actual or possible investor, lender, grant body or funder, and its identity; offers, indications, term sheets, valuations, share prices, shareholdings, cap tables, option pools, fees, negotiations and their timing.",
 "3. **Intellectual property and technology:** ODIN and any organism, brain, agent, model, prompt, architecture, design, source code, data set, method, research, test result, roadmap, name, brand, logo and any application to protect them.",
 "4. **Corporate and legal:** ownership, structure, constitutions, resolutions, filings, contracts, legal advice, disputes, regulatory matters and insurance.",
 "5. **People and organisation:** the identity, terms, pay, equity and performance of any officer, employee, adviser or candidate, and hiring plans.",
 "6. **Commercial:** business plans, partners, customers, suppliers, pricing, pipelines, pilots, demonstrations and the terms of any dealings.",
 "7. **Infrastructure and security:** compute capacity, data centre and property plans and locations, suppliers, security measures, vulnerabilities and incident information.",
 "8. **Communications:** launch and announcement plans, public relations strategy, drafts of any public material, and the content of internal meetings, messages and calls.",
 "9. **Personal information** about any person connected with the Group.",
 "{{10. **Third-party information:** information the Group receives from an investor, bank, adviser or other third party under that party's own confidentiality terms, and the terms themselves.}}",
 "{{11. **Regulatory filings:** any foreign direct investment screening or other regulatory filing, correspondence and the timing of any filing.}}"]:
    para(t, indent=8, after=3)

h2("Schedule 3: Deed of accession (form)")
para("THIS DEED is made on [date] by [full name] of the address notified to the Company (\"**the New Participant**\") in favour of Noesis AI Agent System Limited (for itself and as trustee for each Group Company) and each existing Participant.")
for t in [
 "1. The New Participant confirms that they have read the Noesis Group Confidentiality, Non-Disclosure and Non-Circumvention Agreement dated [date] (the \"**Agreement**\") {{and Schedule 4}} and agrees, from the date of this Deed, to be bound by it as a Participant, as if named in it and having signed it on its date.",
 "2. The Agreement covers all Confidential Information the New Participant has received or receives, whether before or after the date of this Deed. {{The New Participant confirms that, before signing, they have not disclosed Confidential Information other than as the Agreement would have permitted.}}",
 "3. This Deed is governed by the laws of Ireland, and the courts of Ireland have exclusive jurisdiction."]:
    para(t, indent=8, after=3)
para("Executed as a deed by the New Participant:")
para("Signature: ______________________________ Date: ______________")
para("In the presence of (witness): Name ______________________ Signature ______________________ Date ______________")
para("Approved by the Company (director other than the New Participant): ______________________ Date ______________")

para("{{**Schedule 4: Approved channels, devices, storage and tools**}}", size=12, keep=True)
para("{{**Part 1. Rules**}}", keep=True)
for t in [
 "1. Confidential Information may be handled only on the items listed in Part 3, and only for the purposes stated there.",
 "2. Restricted Information (clause 3.3) may be handled only on items marked \"Restricted OK\" in Part 3.",
 "3. No artificial intelligence tool is approved unless it is listed in Part 3. This includes chat assistants, writing and translation tools, transcription and meeting note-takers, browser extensions that summarise pages, and AI features inside other software.",
 "4. A Participant must not use a personal or free account of any tool for Confidential Information. Group work uses group or business accounts only.",
 "5. A Participant must not photograph, screenshot or forward investor, bank or term sheet documents into any messaging app or AI tool.",
 "6. A lost, stolen or compromised device or account is reported to the Company at once (clause 2.6)."]:
    para("{{"+t+"}}", indent=8, after=2)
para("{{**Part 2. How an item is approved**}}", keep=True)
for t in [
 "1. The Participant asks in writing, naming the item and what they want to use it for.",
 "2. The Company obtains the item's written terms and checks them against the lists below.",
 "3. A director of the Company, other than the person asking, approves in writing. Until an independent director is appointed, approval is by [Shane McCarthy and one other director, to be agreed].",
 "4. The Company records the item in Part 3 with its conditions and tells the Participants."]:
    para("{{"+t+"}}", indent=8, after=2)
para("{{**Checks for any artificial intelligence tool** (all answered in writing before approval): are our inputs used to train or improve any model (this must be no); where, and in which country, inputs and outputs are stored; how long they are kept and whether they can be deleted, including backups; who at the provider and its sub-processors can see them; whether it is a business account controlled by the Company, with access limits and logging; whether there is a data processing agreement that meets the General Data Protection Regulation; and who in the group owns the account.}}", indent=8)
para("{{**Checks for any messaging, email or storage service:** data location, encryption, retention and backups, who administers accounts, and how access is removed when a person leaves.}}", indent=8)
para("{{**Part 3. Approved list (to be completed before signing)**}}", keep=True)
table([
 ["Category", "Item", "Approved for", "Restricted OK?", "Conditions"],
 ["Email", "[group email accounts, domain to be named]", "All Confidential Information", "[Yes or No]", "Group accounts only. No forwarding or auto-forwarding to personal accounts."],
 ["Messaging", "[the app the team already uses]", "Day-to-day coordination", "No", "No investor identity, bank details, term sheets, filings or credentials. No screenshots of documents. Group chats limited to Participants."],
 ["Messaging, secure", "[optional secure channel]", "Restricted Information", "Yes", "Business account. Retention and backups checked."],
 ["Document storage", "[one shared workspace, to be named]", "All Confidential Information", "[Yes for locked folders]", "Data location in the EU. Named access only. Restricted folders limited to the persons named under clause 3.3. No personal cloud storage."],
 ["Calls and meetings", "[service to be named]", "Discussion", "No", "No recording or transcription without the Company's written consent. No AI note-takers or meeting bots."],
 ["Devices", "Participants' own or group devices", "Access to the above", "n/a", "Disk encryption on. Passcode or biometric lock with auto-lock. No shared family devices. Updates installed. Remote wipe where available."],
 ["AI tools", "None approved until listed here", "[ ]", "[ ]", "Written data-handling terms on file before approval."],
], [24, 34, 30, 22, 60], 8.5)
para("{{**Part 4. Transitional use.** Under clause 2.11, each Participant lists before signing any channel or tool they have already used for Confidential Information. Items on that list may continue until [date to be agreed] unless the Company withdraws approval sooner, but must not be used for Restricted Information. By that date each is either added to Part 3 or stopped, and the Confidential Information on it is moved or deleted.}}")

para("{{**Schedule 5: Declaration of interests (see clause 2.16)**}}", size=12, keep=True)
para("{{Each Participant completes this form before signing and updates it promptly after any change.}}")
table([
 ["Participant", "Outside business, office or investment", "Possible overlap with the Group", "Date"],
 ["[name]", "[ ]", "[ ]", "[ ]"],
 ["[name]", "[ ]", "[ ]", "[ ]"],
], [38, 64, 52, 16], 9)

d.core_properties.title = "Noesis Group NDA: Meridian Review and Draft 2"
d.core_properties.author = "Meridian Intelligence"
d.save(OUT); print(OUT)
