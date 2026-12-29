import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=70, bottom=70, left=110, right=110):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def format_run(run, font_name="Calibri", size_pt=10.5, bold=False, italic=False, color_rgb=(30, 41, 59)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

def add_heading(doc, text, size_pt=14, space_before=8, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    format_run(r, size_pt=size_pt, bold=True, color_rgb=(15, 41, 66))
    return p

def add_body_p(doc, text, size_pt=10.5, space_after=5, bold_prefix=""):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        format_run(rb, size_pt=size_pt, bold=True, color_rgb=(15, 41, 66))
    rt = p.add_run(text)
    format_run(rt, size_pt=size_pt, color_rgb=(30, 41, 59))
    return p

def add_bullet(doc, text, bold_prefix="", size_pt=10):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        format_run(rb, size_pt=size_pt, bold=True, color_rgb=(15, 41, 66))
    rt = p.add_run(text)
    format_run(rt, size_pt=size_pt, color_rgb=(30, 41, 59))
    return p

def add_callout(doc, text, bold_prefix="", border_hex="0284C7", bg_hex="F0F4F8"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.0)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=90, bottom=90, left=150, right=130)
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:left w:val="single" w:sz="36" w:space="0" w:color="{border_hex}"/>'
        f'<w:bottom w:val="none"/><w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        format_run(rb, size_pt=10, bold=True, color_rgb=(15, 41, 66))
    rt = p.add_run(text)
    format_run(rt, size_pt=10, color_rgb=(30, 41, 59))

def add_styled_table(doc, headers, rows, col_widths):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    tblPr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="0F2942"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

    # Header row
    hdr_row = tbl.rows[0]
    for j, htext in enumerate(headers):
        cell = hdr_row.cells[j]
        cell.width = col_widths[j]
        set_cell_background(cell, "0F2942")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htext)
        format_run(r, size_pt=10, bold=True, color_rgb=(255, 255, 255))

    # Data rows
    for i, rdata in enumerate(rows):
        row = tbl.rows[i + 1]
        bg = "FFFFFF" if i % 2 == 0 else "F8FAFC"
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            cell.width = col_widths[j]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=65, bottom=65, left=100, right=100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(val)
            format_run(r, size_pt=9.5, bold=(j == 0), color_rgb=(15, 41, 66) if j == 0 else (30, 41, 59))

def build_layman_brief():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # =========================================================================
    # PAGE 1: COVER OVERVIEW, MAIN BOARD PHOTO & KEY BENEFITS
    # =========================================================================
    # Top Banner Table
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    bcell = banner.cell(0, 0)
    bcell.width = Inches(7.1)
    set_cell_background(bcell, "0F2942")
    set_cell_margins(bcell, top=140, bottom=140, left=180, right=180)
    bp1 = bcell.paragraphs[0]
    bp1.paragraph_format.space_after = Pt(3)
    br1 = bp1.add_run("SMART DAIRY MILK COLLECTION IOT SYSTEM")
    format_run(br1, size_pt=18, bold=True, color_rgb=(255, 255, 255))
    bp2 = bcell.add_paragraph()
    bp2.paragraph_format.space_after = Pt(0)
    br2 = bp2.add_run("Simple Solution Overview, Block Diagram & Functionality Guide")
    format_run(br2, size_pt=11, italic=True, color_rgb=(186, 230, 253))

    # Main Hardware Photo
    img_board = r"images\iot_main_board.jpg"
    if os.path.exists(img_board):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(10)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.add_run().add_picture(img_board, width=Inches(5.6))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(8)
        rc = p_cap.add_run("Figure 1: Smart IoT Controller Board — Connects the Milk Fat Analyser, Weighing Scale, Display, Printer & Internet")
        format_run(rc, size_pt=9, italic=True, color_rgb=(100, 116, 139))

    add_callout(
        doc,
        "This Smart IoT System automates your entire milk collection process. It connects directly to your "
        "Milk Fat Analyser and Weighing Scale (optional), reads the Fat %, SNF %, and Milk Weight automatically "
        "without any manual typing, shows the details on the front display screen, prints an instant payment receipt "
        "for the farmer, and sends live reports to the Cloud and Android/iOS Mobile App.",
        bold_prefix="What This System Does (In Simple Words): "
    )

    add_heading(doc, "Why Use This System in Your Dairy?", size_pt=13, space_before=10, space_after=4)
    add_bullet(doc, "Fat %, SNF %, and Weight are captured directly from the machines — no manual entry mistakes or tampering.", bold_prefix="100% Accurate & Honest: ")
    add_bullet(doc, "Works smoothly with a Weighing Scale connected, or even without a scale (weight can be entered manually when needed).", bold_prefix="Optional Weighing Scale Support: ")
    add_bullet(doc, "Every farmer gets a printed paper slip immediately plus an instant message/passbook update on their Android or iOS phone.", bold_prefix="Instant Receipt & Mobile App: ")
    add_bullet(doc, "Even if the 4G network or Wi-Fi goes down in the village, the box saves all records safely and uploads them automatically later.", bold_prefix="Never Loses Data (Offline Safe): ")

    # =========================================================================
    # PAGE 2: SYSTEM BLOCK DIAGRAM & HOW IT WORKS STEP-BY-STEP
    # =========================================================================
    doc.add_page_break()

    add_heading(doc, "1. System Block Diagram", size_pt=14, space_before=2, space_after=4)
    add_body_p(doc, "The diagram below shows how all parts connect together — from testing the milk to printing the bill and updating the mobile app (click any box in Word to edit):", size_pt=10, space_after=6)

    p_anchor = doc.add_paragraph()
    p_anchor.paragraph_format.space_before = Pt(0)
    p_anchor.paragraph_format.space_after = Pt(288)
    r_anc = p_anchor.add_run(" ")
    format_run(r_anc, size_pt=2)

    p_dc = doc.add_paragraph()
    p_dc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dc.paragraph_format.space_after = Pt(10)
    rdc = p_dc.add_run("Figure 2: Editable Block Diagram of the Smart Dairy IoT Setup")
    format_run(rdc, size_pt=9, italic=True, color_rgb=(100, 116, 139))

    add_heading(doc, "2. How It Works — 4 Easy Steps", size_pt=13.5, space_before=8, space_after=6)

    steps_headers = ["Step", "What Happens at the Collection Center", "Result"]
    steps_rows = [
        ["Step 1:\nWeigh Milk", "Farmer pours milk on the Weighing Scale (optional). Once the milk settles, the exact weight is read automatically.", "Exact Milk Weight (kg / Litres) captured."],
        ["Step 2:\nTest Quality", "A small milk sample goes into the Milk Fat Analyser. It measures Fat %, SNF %, and checks for added water.", "Fat %, SNF %, and Water % sent to the Smart Box."],
        ["Step 3:\nScreen & Print", "The Smart IoT Box calculates the Rate/Litre and Total Amount (₹), shows it on the Front Screen, and prints a paper receipt.", "Farmer sees live reading & gets printed bill slip."],
        ["Step 4:\nCloud & App", "The box sends the record via 4G SIM, Ethernet cable, or Wi-Fi to the Cloud Server and updates the Android/iOS Mobile App.", "Farmer gets instant alert; Owner sees live report."]
    ]
    add_styled_table(doc, steps_headers, steps_rows, [Inches(1.1), Inches(3.8), Inches(2.2)])

    # =========================================================================
    # PAGE 3: BRIEF FUNCTIONALITY OF EACH PART & RELIABILITY
    # =========================================================================
    doc.add_page_break()

    add_heading(doc, "3. Brief Functionality of Each Component", size_pt=14, space_before=2, space_after=6)
    add_body_p(doc, "Here is a simple summary of what each part in the setup does:", size_pt=10, space_after=6)

    comp_headers = ["Component", "What It Does", "Benefit to Your Dairy"]
    comp_rows = [
        ["Milk Fat Analyser", "Tests the milk sample and sends Fat %, SNF %, and Water % through its serial cable.", "Fast, accurate milk quality testing with zero manual typing."],
        ["Weighing Scale\n(Optional)", "Weighs the milk can and sends the stable net weight automatically through its serial cable.", "Prevents weight errors; can also be omitted if not needed."],
        ["Smart IoT\nController Box", "The central brain: reads both machines, applies your Rate Chart, calculates total ₹, and saves data safely.", "Automates everything in one compact, reliable unit."],
        ["Front Display\nScreen (ST7920)", "Clear graphical screen on the box showing Farmer ID, Weight, Fat %, Rate/L, and Total Amount.", "Both the operator and farmer can clearly see the numbers live."],
        ["Billing Receipt\nPrinter", "Connected thermal printer that prints a neat receipt slip with date, shift, quality, and payout.", "Farmer receives instant proof of every milk pour."],
        ["4G GSM, Ethernet\n& Local Wi-Fi", "Sends data to the online Cloud via 4G SIM card or Internet cable; connects nearby phones via Wi-Fi.", "Always stays connected in both village and town locations."],
        ["Android / iOS\nApp & Cloud", "Mobile app for farmers (passbook, daily alerts) and dashboard for dairy owners (shift totals, payments).", "Complete live visibility of your dairy from anywhere."]
    ]
    add_styled_table(doc, comp_headers, comp_rows, [Inches(1.5), Inches(3.1), Inches(2.5)])

    add_heading(doc, "4. Offline Safety & Power Backup", size_pt=13, space_before=12, space_after=6)
    add_callout(
        doc,
        "Rural areas often face weak mobile signals or sudden power cuts. This system is built to handle both:\n"
        "• No Internet? No Problem: All milk records are saved inside the box's memory. As soon as 4G or Wi-Fi comes back, it automatically sends all saved records to the Cloud.\n"
        "• Power Cut Protection: The unit supports battery backup so morning and evening milk collection shifts finish smoothly without interruption.",
        bold_prefix="Built for Real-World Dairy Conditions:\n",
        border_hex="16A34A",
        bg_hex="F0FDF4"
    )

    out_path = "Smart_Dairy_IoT_System_Overview_Brief.docx"
    try:
        doc.save(out_path)
        print(f"Layman Brief saved successfully at: {os.path.abspath(out_path)}")
    except PermissionError:
        alt_path = "Smart_Dairy_IoT_System_Overview_Brief_v2.docx"
        doc.save(alt_path)
        print(f"Primary locked; saved at: {os.path.abspath(alt_path)}")

if __name__ == "__main__":
    build_layman_brief()
