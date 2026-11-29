import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# (shop name as shown, address as shown, town/area, county or Dublin district, setting, format fit, reason)
R = [
("Ardee","Ashwalk, Ardee, Co. Louth","Ardee","Louth","Town (development address)","Assess","Town address in a county market town. Ashwalk may be a parade or development, so check frontage."),
("Ardkeen","Unit 1 Beech House, Ardkeen SC, Dunmore Road, Co. Waterford, X91 DD27","Ardkeen, Waterford","Waterford","Shopping centre unit","Weaker","Centre unit: mall rules, limited loading and trading hours, small floor typical (U)."),
("Athlone","2 Dublin Gate Street, Athlone, Co Westmeath, N37 D789","Athlone","Westmeath","Town centre street","Priority","Main-street frontage in a large midlands town."),
("Baggot Street Upper","40 Upper Baggot Street, Baggot Street, Dublin 4, D04 H920","Baggot St, Dublin 4","Dublin 4","Dublin city street","Weaker","Prime office and residential area, very high rent, little loading. Low likelihood of a hardware store working (U)."),
("Ballymun Plaza","Unit 2B, Ballymun Plaza, Ballymun Rd, Dublin 11, Ballymun, Dublin 11, D09 AC9 (cut off in photo)","Ballymun","Dublin 11","Shopping centre unit","Weaker","Centre unit. Eircode truncated in the photo."),
("Blanchardstown Village","Adj Kasks Public House, Main Street, Blanchardstown, Dublin 15, D15 NHP1","Blanchardstown Village","Dublin 15","Village main street","Assess","Village main street frontage in a large suburb. Check parking and loading."),
("Bogside House","Ennis Rd, Limerick, Co. Limerick, V94 CP70","Ennis Road, Limerick","Limerick","Arterial road","Assess","Arterial road in Limerick city. Could suit if parking and size allow. Check."),
("Boyne Centre Drogheda","Unit A Boyne Shopping Centre, Drogheda, Co Louth, A92 DA00","Drogheda","Louth","Shopping centre unit","Weaker","Centre unit."),
("Carlow","Unit 12, Haddens Centre, Kennedy Ave, Carlow, Co Carlow, R93 K6P5","Carlow","Carlow","Shopping centre unit","Weaker","Centre unit in a county town. Check whether it fronts the street."),
("Cavan","James Connolly Street, Cavan, Co Cavan, H12 P2D2","Cavan","Cavan","Town centre street","Priority","County town street frontage."),
("Claremorris","Main Street, Claremorris, Co. Mayo, F12 VO52","Claremorris","Mayo","Town main street","Priority","Main-street frontage in a Mayo market town. Eircode may read V052 (zero)."),
("Fergus Drive Shannon","13 A Fergus Drive, Shannon, Co Clare, V14 CK85","Shannon","Clare","Neighbourhood parade","Assess","Neighbourhood parade in Shannon. Check footfall and parking."),
("Greeg Court","Unit 2, Greeg Court, Parnell St, Dublin 1, D01 F205","Parnell St, Dublin 1","Dublin 1","Dublin city unit","Weaker","Inner-city unit in a court. Small, little loading (U)."),
("Greystones","Church Road, Greystones, Co Wicklow, A63 T609","Greystones","Wicklow","Town street","Assess","Affluent commuter town. DIY and home-improvement demand likely, but check competition and rent."),
("Hanlons Corner","6/8 Old Cabra Road, Phibsborough, Dublin 7, D07 HN36","Phibsborough / Cabra","Dublin 7","Dublin suburban street","Assess (overlap)","A directory lists an Expert Hardware on New Cabra Road, Dublin 7 (U). Check overlap."),
("Huntsman","The Huntsman, Lough Atalia Road, Galway, H91 WF60","Lough Atalia, Galway","Galway","Edge of city","Assess","City edge, check passing trade and size."),
("John Street Kilkenny","John Street, Kilkenny, Co. Kilkenny, R95 H568","Kilkenny","Kilkenny","Town centre street","Priority","Main-street frontage in a county town."),
("Letterkenny","51 Upper Main Street, Letterkenny, Co Donegal, F92 CXF1","Letterkenny","Donegal","Town main street","Priority","Main street in the largest Donegal town."),
("Meath Street","6-7 Meath Street, Dublin 8, Dublin 8, D08 C903","Meath St, Dublin 8","Dublin 8","Dublin traditional street","Assess","Liberties street market area. Footfall good. Loading difficult (U)."),
("Navan","28 A Trimgate Street, Navan, Co Meath, C15 T447","Navan","Meath","Town centre street","Priority","Main-street frontage in a large, fast-growing Meath town (U)."),
("Phibsboro","369 North Circular Road, Phibsboro, Dublin 7, D07 YR74","Phibsborough","Dublin 7","Dublin suburban street","Assess (overlap)","Near Cabra. Directory lists an Expert Hardware in Cabra (U)."),
("Raheen","Unit 2 Race Field Centre, Father Russell Street, Dooradoyle, Co Limerick, V94 PT67","Dooradoyle, Limerick","Limerick","Shopping centre unit","Weaker","Centre unit."),
("Salthill","149-151 Salthill Upper, Salthill, Co Galway, H91 NP89","Salthill, Galway","Galway","Seaside suburb main street","Assess","Larger double-width frontage (149-151). Seasonal and residential, check."),
("Santry","Unit 247, Swords Road, Santry, Dublin 9, D09 EW26","Santry","Dublin 9","Unit on Swords Road","Assess (overlap)","A directory lists an Expert Hardware at Omni Park, Santry (U). Check overlap."),
("Selskar","Unit 3, Selskar Street, Wexford Town, Co. Wexford, Y35 CX74","Wexford Town","Wexford","Town centre street","Priority","Town centre. Check unit size and loading."),
("Smithfield","Unit 17, Block C, Smithfield Market, Dublin 7, D07 XH31","Smithfield, Dublin 7","Dublin 7","Apartment-block commercial unit","Weaker","Residential block commercial unit."),
("St Johns Park","19-20 St John's Park, German Road, Waterford, Co Waterford, X91 VHY6","St John's Park, Waterford","Waterford","Suburban","Assess","Suburban double unit. Check parking."),
("The Goblet Artane","5 Mornington Park, Artane, Dublin 5, D05 R5P9","Artane","Dublin 5","Dublin suburban parade","Assess","Residential catchment. Check size and parking."),
("Tramore","Turkey Road, Tramore, Co Waterford, X91 TR83","Tramore","Waterford","Town street","Assess","Seaside town. A column marked F/ may mean freehold (U)."),
("Ballincolling West","Unit 4 Ballincollig Shopping Centre, Cork, Co. Cork, P31 H583","Ballincollig","Cork","Shopping centre unit","Weaker","Centre unit. Name appears as Ballincolling in the sheet."),
("Bantry","New Street, Bantry, Co Cork, P75 RY89","Bantry","Cork","Town street","Assess","West Cork town street."),
("Glanmire","Adjoining Castle Tavern, Riverstown, Glanmire, Co Cork, T45 TY48","Glanmire","Cork","Suburban","Assess","Cork commuter suburb. Check."),
("Macroom","6 Main St, Macroom, Co Cork, P12 DA06","Macroom","Cork","Town main street","Priority","Main-street frontage."),
("Mitchelstown","New Market Square & Lwr Cork St, Mitchelstown, Co Cork, P67 NP40","Mitchelstown","Cork","Town square","Priority","Town square corner. Check size."),
("Park Road Killarney","Units 1 & 2, Countess Shopping Centre, Park Road, Killarney, Co. Kerry, V93 XN29","Killarney","Kerry","Shopping centre units","Weaker","Two units in a centre. Larger combined floor may help."),
("Ringsend","7-9 Irishtown Road, Dublin 4, D04 XY90","Ringsend","Dublin 4","Dublin suburban street","Assess","Double frontage (7-9). Dense residential, check loading."),
("Rush","Main Street, Rush, Co Dublin, K56 CX97","Rush","Dublin (north county)","Town main street","Assess","North Dublin town. Check population and competition."),
("Crumlin - Clonard Rd.","1 Clonard Road, Crumlin, Dublin 12, D12 XH73","Crumlin","Dublin 12","Dublin suburban","Assess (overlap)","A directory lists an Expert Hardware in Crumlin (U). A column marked F/H may mean freehold (U)."),
("Sarsfield Road","Sarsfield Road, Ballyfermot, Dublin 10, D10 EA31","Ballyfermot","Dublin 10","Dublin suburban","Assess (overlap)","A directory lists an Expert Hardware in Ballyfermot (U). Check overlap."),
("The Cottage Inn Bluebell","Bluebell Avenue, Bluebell, Dublin 12, D12 Y954","Bluebell","Dublin 12","Dublin suburban","Assess","Check."),
("Rathfarnham","52 Main Street, Rathfarnham, Dublin 14, D14 P2HP","Rathfarnham","Dublin 14","Village main street","Assess","Affluent village main street. Check rent and loading."),
("Sandymount","2A Seafort Avenue, Sandymount, Dublin 4., D04 P9V6","Sandymount","Dublin 4","Village street","Weaker","Small premium village unit. Rent high (U)."),
]
wb=openpyxl.Workbook(); ws=wb.active; ws.title="Sites (first pass)"
hdr=["#","Shop name (as shown)","Address (as shown)","Town or area","County or Dublin district","Setting","First-pass format fit","Reason (location type only)","Checks before any view is formed"]
ws.append(hdr)
checks="Unit size, floor plan, loading, parking, lease term and break dates, rent, rent review, freehold or leasehold, planning history, local hardware competition, population and catchment, existing UH or Expert store within 10 km"
for i,r in enumerate(R,1):
    ws.append([i,r[0],r[1],r[2],r[3],r[4],r[5],r[6],checks])
fill=PatternFill("solid",fgColor="1F3A5F")
for c in ws[1]:
    c.font=Font(bold=True,color="FFFFFF"); c.fill=fill; c.alignment=Alignment(wrap_text=True,vertical="top")
widths=[4,22,52,22,18,24,16,60,60]
for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
colors={"Priority":"C6E0B4","Assess":"FFF2CC","Assess (overlap)":"FCE4D6","Weaker":"E7E6E6"}
for row in ws.iter_rows(min_row=2):
    row[6].fill=PatternFill("solid",fgColor=colors[row[6].value])
ws.freeze_panes="C2"
ws2=wb.create_sheet("Read me")
notes=["First-pass screen of the shop list John supplied (photograph of a spreadsheet, 29 Nov 2026).",
"Transcribed from a photograph. Eircodes may contain misreads (letter O versus zero). The Ballymun Eircode is cut off. Verify against the source file.",
"The fit column is based ONLY on the type of location shown by the address. It is NOT a suitability finding. The list gives no unit size, rent, lease term, tenure, trading history or catchment data.",
"Priority = main-street or town-centre frontage in a county or market town. Assess = could work, needs the checks. Assess (overlap) = a directory listing shows an Expert Hardware nearby (unverified). Weaker = shopping centre unit or very high rent area.",
"Two rows in the photo show partial notes in a further column (F/ at Tramore, F/H at Crumlin). If these mean freehold, there is no lease to assign. Check the missing columns.",
"Expert Hardware is a co-operative buying group for independently owned hardware and DIY stores. It is not itself a store operator. A taken-over unit would be run by an independent member.",
"Tags: (U) unverified. Meridian Intelligence, private and confidential, status IN REVIEW."]
for n in notes: ws2.append([n])
ws2.column_dimensions["A"].width=150
for row in ws2.iter_rows():
    for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
wb.save("Paddy_Power_Sites_First_Pass_Screen_2026-11-29.xlsx")
from collections import Counter
print(len(R), Counter(r[5] for r in R))
