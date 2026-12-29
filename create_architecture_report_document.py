import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
import os

def set_cell_background(cell, hex_color):
    """Sets background color of a table cell."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    """Sets internal padding (in dxa) of a cell."""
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

def add_callout(doc, text, bold_prefix=""):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F0F4F8")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=140)
    
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="36" w:space="0" w:color="0284C7"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.bold = True
        r_bold.font.name = "Calibri"
        r_bold.font.size = Pt(10)
        r_bold.font.color.rgb = RGBColor(15, 41, 66)
    r_text = p.add_run(text)
    r_text.font.name = "Calibri"
    r_text.font.size = Pt(10)
    r_text.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_run(run, font_name="Calibri", size_pt=10, bold=False, italic=False, color_rgb=(30, 41, 59)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

def add_heading_1(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(16)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=14.5, bold=True, color_rgb=(15, 41, 66))
    return h

def add_heading_2(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=12, bold=True, color_rgb=(2, 132, 199))
    return h

def add_heading_3(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(8)
    h.paragraph_format.space_after = Pt(2)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=10.5, bold=True, color_rgb=(51, 65, 85))
    return h

def add_body_p(doc, text="", space_after=5, bold=False, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if text:
        r = p.add_run(text)
        format_run(r, font_name="Calibri", size_pt=10, bold=bold, italic=italic)
    return p

def add_bullet(doc, text, bold_prefix="", space_after=3):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r1 = p.add_run(bold_prefix)
        format_run(r1, font_name="Calibri", size_pt=10, bold=True, color_rgb=(15, 41, 66))
    r2 = p.add_run(text)
    format_run(r2, font_name="Calibri", size_pt=10, color_rgb=(30, 41, 59))
    return p

def create_styled_table(doc, headers, data, col_widths):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "0F2942")
        set_cell_margins(hdr_cells[i], top=70, bottom=70, left=100, right=100)
        p = hdr_cells[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(title)
        format_run(r, font_name="Calibri", size_pt=9.5, bold=True, color_rgb=(255, 255, 255))
    
    # Data Rows
    for row_idx, row_data in enumerate(data):
        row = tbl.add_row()
        bg_col = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=55, bottom=55, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(str(text))
            is_bold = (col_idx == 0)
            format_run(r, font_name="Calibri", size_pt=9, bold=is_bold, color_rgb=(15, 23, 42))
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return tbl

def add_page_number_to_run(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def add_numpages_to_run(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> NUMPAGES </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def setup_header_footer(section, doc_title="CEL SSBPAC Data Logger Technical Architecture Report"):
    header = section.header
    p_head = header.paragraphs[0]
    p_head.text = ""
    p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_head = p_head.add_run(f"Central Electronics Limited  |  {doc_title}")
    format_run(r_head, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139), italic=True)
    
    footer = section.footer
    p_foot = footer.paragraphs[0]
    p_foot.text = ""
    p_foot.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    r_foot_left = p_foot.add_run("Hbeonlabs Technologies Pvt. Ltd.  |  Technical Architecture Report        ")
    format_run(r_foot_left, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    
    r_foot_right = p_foot.add_run("                                                      Page ")
    format_run(r_foot_right, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    add_page_number_to_run(r_foot_right)
    
    r_of = p_foot.add_run(" of ")
    format_run(r_of, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    add_numpages_to_run(r_of)

def build_architecture_report():
    doc = Document()
    
    for s in doc.sections:
        s.top_margin = Inches(0.85)
        s.bottom_margin = Inches(0.85)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        setup_header_footer(s)
        
    # Title
    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(0)
    p_pre.paragraph_format.space_after = Pt(2)
    r_pre = p_pre.add_run("TECHNICAL ARCHITECTURE REPORT")
    format_run(r_pre, font_name="Calibri", size_pt=22, bold=True, color_rgb=(15, 41, 66))

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("ATSAMD21 Microcontroller Architecture, Firmware Execution Flow, & Railway Deployment Design")
    format_run(r_sub, font_name="Calibri", size_pt=12, bold=True, color_rgb=(2, 132, 199))

    meta_headers = ["Attribute", "System Engineering Details"]
    meta_data = [
        ["Project", "CEL / Sanrok Railway SSBPAC Data Logger Demonstration System"],
        ["Microcontroller Target", "Microchip ATSAMD21J18A / ATSAMD21G18A (ARM Cortex-M0+ @ 48 MHz)"],
        ["Software Framework", "MPLAB Harmony v3 / Bare-Metal Non-Blocking State Machine"],
        ["Prepared By", "Hbeonlabs Technologies Pvt. Ltd."],
        ["Prepared For", "Central Electronics Limited (CEL), Sahibabad"],
        ["Firmware Codebase", "V4_25_August_2025_SD_CARD/CODE/firmware/"],
        ["Document Revision", "Revision 2.1 (Enhanced with Quectel L89 Multi-Constellation GNSS)"]
    ]
    create_styled_table(doc, meta_headers, meta_data, [Inches(2.2), Inches(4.8)])

    add_callout(doc,
        "This Technical Architecture Report details the internal electronic design, peripheral interconnects, "
        "firmware state machines, memory layout, and railway field deployment interfaces for the Central Electronics Limited (CEL) "
        "SSBPAC Data Logger platform.",
        bold_prefix="System Executive Summary: "
    )

    # Section 1: System Architecture
    add_heading_1(doc, "1. System Hardware Architecture")
    add_body_p(doc,
        "The Data Logger unit is engineered around the Microchip ATSAMD21 32-bit ARM Cortex-M0+ microcontroller, integrating "
        "dedicated SERCOM serial channels for telemetry ingestion, technician configuration, real-time clock synchronization, "
        "and SD card storage."
    )

    img_arch1 = r"C:\Users\vidit\.gemini\antigravity\brain\11b8ad1b-3283-426a-8f86-abc3f4967292\atsamd21_railway_datalogger_architecture_1793619036397.jpg"
    if os.path.exists(img_arch1):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_arch1, width=Inches(6.4))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        r_cap = p_cap.add_run("Figure 1: ATSAMD21 Railway Data Logger Hardware Architecture & Peripherals")
        format_run(r_cap, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "1.1 Subsystem Interconnect Details")
    add_bullet(doc, "Configured on SERCOM3 USART (RX/TX) receiving continuous telemetry frames formatted with '%' SOF and '$' EOF delimiters from the SSBPAC Block Instrument.", bold_prefix="Railway Equipment / Sensor Stream: ")
    add_bullet(doc, "Configured on SERCOM0 USART (RX/TX) for RS232 terminal communication with technician laptops, accepting '#'-prefixed commands for parameter setup.", bold_prefix="Technician Configuration Terminal: ")
    add_bullet(doc, "GPIO PA04 (Active Low) sensed at boot. When grounded, the device enters technician interactive terminal mode; otherwise, it boots into autonomous event logging mode.", bold_prefix="Config Switch Input: ")
    add_bullet(doc, "SERCOM2 I2C bus communicating with Maxim DS3231SN high-precision TCXO RTC for sub-second timestamping (HH:MM:SS DD-MM-YYYY).", bold_prefix="Hardware Real-Time Clock: ")
    add_bullet(doc, "Push-push MicroSD socket connected via SERCOM SPI bus running SDSPI driver and FAT32 file system for logging to 'Dir1/sdlog.csv'.", bold_prefix="Local MicroSD Storage: ")
    add_bullet(doc, "Full-speed USB Controller operating as a USB Host Mass Storage class, automatically dumping logs in reverse chronological order to connected USB drives.", bold_prefix="USB Mass Storage Host: ")
    add_bullet(doc, "TCC0 Timer callback periodically strobing PB05 to feed an external hardware supervisory watchdog IC, triggering automatic MCU reset upon software stall.", bold_prefix="External Supervisory Watchdog: ")

    # Section 2: Railway Deployment
    add_heading_1(doc, "2. Railway Network Integration, Actors & Use Cases")
    add_body_p(doc,
        "The Data Logger is installed inside railway coaches / relay rooms adjacent to the SSBPAC Block Instrument. It operates "
        "non-intrusively, providing real-time data visibility to train drivers, station masters, maintenance technicians, and divisional headquarters."
    )

    img_rail = r"C:\Users\vidit\.gemini\antigravity\brain\11b8ad1b-3283-426a-8f86-abc3f4967292\railway_datalogger_architecture_1793951304099.jpg"
    if os.path.exists(img_rail):
        p_img_rail = doc.add_paragraph()
        p_img_rail.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img_rail.paragraph_format.space_before = Pt(4)
        p_img_rail.paragraph_format.space_after = Pt(4)
        run_img_rail = p_img_rail.add_run()
        run_img_rail.add_picture(img_rail, width=Inches(6.4))
        
        p_cap_rail = doc.add_paragraph()
        p_cap_rail.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap_rail.paragraph_format.space_after = Pt(10)
        r_cap_rail = p_cap_rail.add_run("Figure 2: Railway Track Network Deployment, System Actors, and Operational Use Cases")
        format_run(r_cap_rail, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "2.1 Key Actors & Operational Use Cases")
    use_cases = [
        ["Field Maintenance Technician", "Extracts encrypted logs via front-panel USB port using one-touch button; connects via diagnostic serial port to calibrate parameters."],
        ["Station Master / Signal Operator", "Monitors block section occupancy and clearance telemetry; receives audible/visual alerts on system health."],
        ["Railway Divisional Headquarters", "Receives real-time cloud telemetry over Ethernet; monitors fleet-wide SSBPAC health and tracks coach positions via Quectel L89 GNSS."],
        ["Safety & Accident Investigation Board", "Utilizes tamper-proof, timestamped, GPS-verified MicroSD CSV records as legal black-box evidence during audit inquiries."]
    ]
    create_styled_table(doc, ["Actor / Stakeholder", "Primary Use Case & Operational Function"], use_cases, [Inches(2.4), Inches(4.6)])

    # Section 3: Firmware Operational Flow
    add_heading_1(doc, "3. Firmware Architecture & Source Code Mapping")
    add_body_p(doc, "The firmware codebase is located in 'firmware/src/' and follows a modular task execution model:")

    firmware_headers = ["Subsystem", "Operational Function in Code", "Source File & Function"]
    firmware_data = [
        ["Telemetry Ingestion", "Parses RS232 serial packets bounded by '%' SOF and '$' EOF; strips delimiters and validates checksum.", "main.c: ProcessUSARTbuffer()"],
        ["Precision Timestamping", "Queries DS3231 RTC over I2C, converts BCD time registers to formatted 'HH:MM:SS DD-MM-YYYY' string.", "app.c: GetTimestamp()"],
        ["MicroSD FAT32 Logging", "Maintains rolling serial counter (1 to 10,000 in SERIAL_NUMBER.TXT) and appends rows in Dir1/sdlog.csv.", "app.c: ProcessLogBuffer()"],
        ["USB Data Offloading", "When USB pen drive is mounted, reads sdlog.csv and exports records in reverse chronological order to usbdata.csv.", "app.c: COPY_FROM_SD_TO_USB()"],
        ["Technician Terminal", "When boot switch PA04 is LOW, enters configuration menu to update Coach No, Panel ID, or synchronize RTC clock.", "main.c: UART_Config_Ring_Buffer0()"],
        ["Hardware Watchdog", "TCC0 timer interrupt continuously strobes PB05 at fixed intervals, preventing firmware lockups in field conditions.", "main.c: TCC0_Callback_InterruptHandler()"]
    ]
    create_styled_table(doc, firmware_headers, firmware_data, [Inches(1.8), Inches(3.2), Inches(2.0)])

    # Section 4: Telemetry Protocol & Delimiters
    add_heading_1(doc, "4. Telemetry Protocol & Data Packet Structures")
    add_body_p(doc, "The SSBPAC transmits specific ASCII telemetry frames during boot and ongoing operation:")

    add_heading_2(doc, "4.1 System Initialization / Failsafe Packets")
    add_bullet(doc, "%S24:01:01:00:00:000004000600060007AAAAA$", bold_prefix="S Packet (System Status): ")
    add_bullet(doc, "%T24:01:01:00:00:00I11D$", bold_prefix="T Packet (Time / Diagnostic): ")
    add_bullet(doc, "%D24:01:01:00:00:000000$", bold_prefix="D Packet (Data / Fault Code): ")

    add_heading_2(doc, "4.2 Normal Operation Packets")
    add_bullet(doc, "%T24:01:01:00:00:00I11D$", bold_prefix="T Packet (Heartbeat): ")
    add_bullet(doc, "%D24:01:01:00:00:0099513DCUCD$", bold_prefix="D Packet (Relay State Change): ")

    add_heading_2(doc, "4.3 Delimiter Handling Justification")
    add_body_p(doc,
        "Framing delimiters ('%' and '$') are strictly retained inside the MCU ring buffer for packet boundary validation "
        "and dropped-byte recovery. Once validated, delimiters are stripped before writing to the MicroSD CSV file and cloud server "
        "to ensure sanitized, standards-compliant database ingestion."
    )

    # Section 5: Debug & Flashing Interface
    add_heading_1(doc, "5. MPLAB SNAP In-Circuit Debugger Connection")
    add_body_p(doc,
        "The board provides a standard 5-pin programming header to interface with Microchip MPLAB SNAP or PICkit 4/5 programmers "
        "over the Serial Wire Debug (SWD) protocol:"
    )

    snap_headers = ["Pin #", "Signal Name", "ATSAMD21 Pin", "Function / Description"]
    snap_data = [
        ["Pin 1", "VREF / VDD", "VDDCORE / VDDANA (3.3V)", "Target voltage sense reference (mandatory for SNAP level shifters)"],
        ["Pin 2", "SWDIO", "PA31 / SWDIO", "Bidirectional Serial Wire Data Input/Output line with pull-up"],
        ["Pin 3", "GND", "GND / Ground Plane", "Common reference ground connection"],
        ["Pin 4", "SWCLK", "PA30 / SWCLK", "Serial Wire Clock signal driven by MPLAB SNAP"],
        ["Pin 5", "nRESET", "/RESET", "Target bidirectional hardware reset line with 10k pull-up and 100nF filter"]
    ]
    create_styled_table(doc, snap_headers, snap_data, [Inches(0.8), Inches(1.4), Inches(2.0), Inches(2.8)])

    out_file = "CEL_Datalogger_Architecture_Report.docx"
    doc.save(out_file)
    print(f"Architecture Report successfully created at: {os.path.abspath(out_file)}")

if __name__ == "__main__":
    build_architecture_report()
