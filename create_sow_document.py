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
    """Adds a stylish callout box with a left border and soft background."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F0F4F8")
    set_cell_margins(cell, top=100, bottom=100, left=160, right=140)
    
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
        r_bold.font.size = Pt(9.5)
        r_bold.font.color.rgb = RGBColor(15, 41, 66)
    r_text = p.add_run(text)
    r_text.font.name = "Calibri"
    r_text.font.size = Pt(9.5)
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
    format_run(r, font_name="Calibri", size_pt=14, bold=True, color_rgb=(15, 41, 66))
    return h

def add_heading_2(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=11.5, bold=True, color_rgb=(2, 132, 199))
    return h

def add_heading_3(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(8)
    h.paragraph_format.space_after = Pt(2)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=10, bold=True, color_rgb=(51, 65, 85))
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

def create_styled_table(doc, headers, data, col_widths, align_left=True):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "0F2942")
        set_cell_margins(hdr_cells[i], top=60, bottom=60, left=90, right=90)
        p = hdr_cells[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(title)
        format_run(r, font_name="Calibri", size_pt=9, bold=True, color_rgb=(255, 255, 255))
    
    # Data Rows
    for row_idx, row_data in enumerate(data):
        row = tbl.add_row()
        bg_col = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=50, bottom=50, left=90, right=90)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(str(text))
            is_bold = (col_idx == 0 or (col_idx == 1 and len(headers) > 3))
            format_run(r, font_name="Calibri", size_pt=8.5, bold=is_bold, color_rgb=(15, 23, 42))
            
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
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

def setup_header_footer(section, doc_title="Statement of Work (SOW) — SSBPAC Data Logger"):
    header = section.header
    p_head = header.paragraphs[0]
    p_head.text = ""
    p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_head = p_head.add_run(f"Central Electronics Limited (CEL)  |  {doc_title}")
    format_run(r_head, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139), italic=True)
    
    footer = section.footer
    p_foot = footer.paragraphs[0]
    p_foot.text = ""
    p_foot.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    r_foot_left = p_foot.add_run("Hbeonlabs Technologies Pvt. Ltd.  |  Commercial-in-Confidence          ")
    format_run(r_foot_left, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    
    r_foot_right = p_foot.add_run("                                                      Page ")
    format_run(r_foot_right, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    add_page_number_to_run(r_foot_right)
    
    r_of = p_foot.add_run(" of ")
    format_run(r_of, font_name="Calibri", size_pt=8.5, color_rgb=(100, 116, 139))
    add_numpages_to_run(r_of)

def build_sow_doc():
    doc = Document()
    
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        setup_header_footer(s, doc_title="Statement of Work (SOW) — SSBPAC Data Logger")
        
    # ------------------ FIRST PAGE: COVER & METADATA ------------------
    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(0)
    p_pre.paragraph_format.space_after = Pt(2)
    r_pre = p_pre.add_run("STATEMENT OF WORK (SOW)")
    format_run(r_pre, font_name="Calibri", size_pt=20, bold=True, color_rgb=(15, 41, 66))

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(8)
    r_sub = p_sub.add_run("Design, Development, Testing, and Supply of Industrial-Grade Ethernet, Quectel L89 GNSS, ST7920 128×64 SPI Graphic Display & MicroSD-Enabled Data Logger Unit for SSBPAC Systems")
    format_run(r_sub, font_name="Calibri", size_pt=11, bold=True, color_rgb=(2, 132, 199))

    # Document Control Metadata Table
    meta_headers = ["Field", "Project Metadata Specification"]
    meta_data = [
        ["Project Title", "SSBPAC Railway Data Logger Unit with Quectel L89 GNSS & ST7920 SPI Display"],
        ["SOW Reference ID", "HBE-CEL-SOW-2026-V1.2"],
        ["Effective Date", "November 30, 2026"],
        ["Client / Buyer", "Central Electronics Limited (CEL), A Govt. of India Enterprise, Sahibabad - 201010 (U.P.)"],
        ["Contractor / Vendor", "Hbeonlabs Technologies Pvt. Ltd., Knowledge Park / Sector 63, Noida (U.P.)"],
        ["Document Classification", "Commercial-in-Confidence / Engineering Statement of Work"],
        ["Target End Application", "Indian Railways Solid State Block Proving by Axle Counter (SSBPAC / SSDPSC)"],
        ["Front Panel Display", "ST7920 128×64 Graphic LCD (Native 3-Wire SPI Serial Mode: CS, SID, SCLK; PSB=GND)"],
        ["Project Period", "15 Weeks from Contract Signing / Official Purchase Order"]
    ]
    create_styled_table(doc, meta_headers, meta_data, [Inches(2.1), Inches(4.9)])

    # 1. UPLOAD IOT MAIN BOARD IMAGE ON FIRST PAGE
    img_main_board = r"images\iot_main_board.jpg"
    if os.path.exists(img_main_board):
        p_img_mb = doc.add_paragraph()
        p_img_mb.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img_mb.paragraph_format.space_before = Pt(4)
        p_img_mb.paragraph_format.space_after = Pt(2)
        run_mb = p_img_mb.add_run()
        run_mb.add_picture(img_main_board, width=Inches(6.2))
        
        p_cap_mb = doc.add_paragraph()
        p_cap_mb.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap_mb.paragraph_format.space_after = Pt(6)
        r_cap_mb = p_cap_mb.add_run("Figure 1: Industrial IoT Main Controller Board (Core Hardware Engine for Railway SSBPAC Data Logger)")
        format_run(r_cap_mb, font_name="Calibri", size_pt=9, italic=True, color_rgb=(100, 116, 139))

    add_callout(doc,
        "This Statement of Work (SOW) defines the comprehensive technical scope, contractual responsibilities, "
        "engineering deliverables, milestone schedules, acceptance criteria, and terms of engagement governing the design, "
        "firmware development, hardware prototyping, environmental validation, and supply of the Industrial Data Logger "
        "Unit to Central Electronics Limited (CEL) by Hbeonlabs Technologies Pvt. Ltd. The unit features the industrial IoT "
        "Main Controller Board (shown above) paired with an ST7920 128×64 Graphic LCD operating in Native SPI Serial mode.",
        bold_prefix="Contractual Intent & Scope: "
    )

    # PAGE BREAK TO START SECTION 1 CLEANLY ON NEXT PAGE
    doc.add_page_break()

    # ------------------ 1. PROJECT OBJECTIVES & BACKGROUND ------------------
    add_heading_1(doc, "1. Project Background & Business Objectives")
    add_body_p(doc,
        "Central Electronics Limited (CEL), a premier Government of India enterprise under the Ministry of Science & Technology, "
        "manufactures and deploys mission-critical railway signalling and safety systems, including Solid State Block Proving by "
        "Axle Counter (SSBPAC) and Solid State Digital Axle Counter (SSDPSC) equipment across the Indian Railways network."
    )
    add_body_p(doc,
        "To satisfy Indian Railways' stringent safety compliance, preventative maintenance mandates, and continuous asset monitoring "
        "needs, CEL requires a dedicated, ruggedized, non-intrusive Data Logger Unit. The Data Logger must tap the SSBPAC serial diagnostic "
        "stream without interfering with primary signalling safety logic, capture all relay state transitions and power-on events, tag every "
        "record with authoritative satellite time and geographical coordinates, store logs on encrypted local media, stream real-time telemetry "
        "over Ethernet, and enable rapid one-touch USB log retrieval by field personnel."
    )
    add_body_p(doc,
        "Under this SOW, Hbeonlabs Technologies Pvt. Ltd. will architect, engineer, manufacture, validate, and supply production-ready "
        "Data Logger Units. These units incorporate an industrial 32-bit ARM Cortex-M0+ microcontroller, an integrated Quectel L89 "
        "multi-constellation GNSS positioning engine, an ST7920 128×64 dot-matrix graphic LCD in native 3-wire SPI serial mode for local operator "
        "telemetry, precision dual-tier timekeeping, 10/100M Ethernet, encrypted MicroSD storage, and a companion Windows Desktop Configuration Tool."
    )

    # ------------------ 2. DETAILED SCOPE OF WORK ------------------
    add_heading_1(doc, "2. Detailed Scope of Work (Work Breakdown)")
    add_body_p(doc,
        "The project encompasses five core engineering work packages covering hardware design, embedded firmware, mechanical enclosure, "
        "desktop configuration software, and pre-compliance testing."
    )

    add_heading_2(doc, "2.1 Work Package 1 (WP-1): Hardware Engineering & Circuit Design")
    add_bullet(doc, "Selection of Microchip ATSAMD21G18A 32-bit ARM Cortex-M0+ microcontroller (48 MHz, 256 KB Flash, 32 KB SRAM) or pin-compatible industrial equivalent.", bold_prefix="Core Processing Subsystem: ")
    add_bullet(doc, "Optically isolated RS232 receiver via DB9 Female connector with 2.5 kV isolation barrier and TVS diode transient suppression (protecting against railway traction surges). Default 1200 Baud, 8-N-1.", bold_prefix="Host Serial Interface: ")
    add_bullet(doc, "Integration of Quectel L89 multi-constellation GNSS module (GPS L1, NavIC/IRNSS L5, GLONASS, Galileo, BDS) connected via dedicated hardware UART (9600 baud) plus Pulse-Per-Second (PPS) output routed to an External Interrupt Controller (EIC) pin.", bold_prefix="GNSS Positioning & Timing: ")
    add_bullet(doc, "Integration of ST7920 128×64 Monochrome Graphic LCD operating in Native 3-Wire SPI Serial mode (CS, SID/MOSI, SCLK, and /RST with PSB strapped to GND). Utilizing native serial mode frees up 10 GPIOs on the ATSAMD21 MCU compared to legacy 14-pin parallel KS0108 LCDs, while maintaining full bitmap and alphanumeric text rendering for field status display.", bold_prefix="Operator Graphic Display (ST7920 Native SPI): ")
    add_bullet(doc, "Wide-range input DC-DC converter accepting 9V to 36V DC (nominal 24V DC railway supply) featuring reverse polarity protection, 2 kV surge protection, brown-out supervision, and low-dropout secondary rails (3.3V, 1.8V).", bold_prefix="Power Supply & Conditioning: ")
    add_bullet(doc, "Maxim DS3231SN high-precision TCXO Real-Time Clock with CR2032 coin cell holder for backup timekeeping (drift < ±2 ppm over -40°C to +85°C).", bold_prefix="Dual-Tier Hardware RTC: ")
    add_bullet(doc, "Push-push industrial MicroSD card slot interfaced via SPI / SDIO bus, supporting FAT32/exFAT industrial cards (16GB / 32GB / 64GB).", bold_prefix="Local Storage Subsystem: ")
    add_bullet(doc, "WIZnet W5500 hardwired TCP/IP SPI controller paired with an industrial RJ45 jack with integrated magnetics and status LEDs.", bold_prefix="Ethernet Network Subsystem: ")
    add_bullet(doc, "Embedded USB 2.0 Host interface with Type-A connector and high-side power distribution switch with current limiting (500mA) for USB flash drives.", bold_prefix="USB Host Interface: ")
    add_bullet(doc, "Dedicated external Texas Instruments / Microchip hardware Watchdog Timer (WDT) IC with physical reset line to prevent MCU lockups.", bold_prefix="Supervisory Watchdog IC: ")
    add_bullet(doc, "Tactile push-button for one-touch data extraction and LED cluster: Power (Red), System Status (Green), SSBPAC Rx (Yellow), GNSS Fix (Blue), SD Write (Orange), USB Dump (Dual-color Blinking Green/Orange).", bold_prefix="Front-Panel Controls & Telemetry: ")
    add_bullet(doc, "4-layer FR4 industrial PCB layout with optimized RF microstrip for GNSS antenna, isolated ground zones, conformal coating, and compliance with IPC-A-610 Class 3.", bold_prefix="PCB Design & Layout: ")

    add_heading_2(doc, "2.2 Work Package 2 (WP-2): Embedded Firmware Development")
    add_bullet(doc, "Interrupt-driven, DMA-assisted circular ring buffer receiving incoming RS232 characters. Parser state machine reliably synchronizes on '%' (Start of Frame) and '$' (End of Frame) delimiters, isolating payloads even in high-noise environments.", bold_prefix="SSBPAC Telemetry Engine: ")
    add_bullet(doc, "Full protocol decoding for System Initialization / Failsafe sequence (S, T, and D packets) and Normal Relay Transition cycles (T and D packets). Automatically strips '%' and '$' delimiters prior to structured storage.", bold_prefix="Packet Decoding & Sanitization: ")
    add_bullet(doc, "Continuous NMEA 0183 sentence parsing ($GNRMC, $GNGGA). Firmware executes cold satellite acquisition upon coach power-on, tags baseline location (Lat/Long/Alt/Speed), calibrates DS3231 RTC, and schedules recurring synchronization every 4 to 6 hours.", bold_prefix="Quectel L89 GNSS & Time Sync Driver: ")
    add_bullet(doc, "High-performance SPI graphic driver for ST7920 128×64 LCD rendering live diagnostic telemetry: Coach ID, Station Name, Section Relay State (Clear/Occupied), Quectel L89 Fix (3D/2D/No-Fix, Satellites, Lat/Long), RTC Timestamp, SD Write Activity, and USB Export Progress.", bold_prefix="ST7920 Graphic Display GUI Engine: ")
    add_bullet(doc, "Industrial FatFs integration generating daily log files (YYYY-MM-DD.csv). Implements automated file encryption / password-protected archive containers to prevent unauthorized data tampering if the SD card is extracted.", bold_prefix="MicroSD FAT32 Driver & Encryption: ")
    add_bullet(doc, "Driver detects insertion of standard FAT32 USB Pen Drives. Upon pressing the front-panel button, firmware copies missing/all daily logs into a dedicated folder (COACH_<No>_LOGS/), drives LED blinking telemetry, and cleanly unmounts.", bold_prefix="One-Touch USB Mass Storage Host: ")
    add_bullet(doc, "Embedded TCP/IP client supporting static IP or DHCP, streaming telemetry frames (JSON / CSV formatted) to the CEL Central Railway Server over raw TCP sockets, HTTP POST, or lightweight MQTT.", bold_prefix="Ethernet Telemetry Stack: ")
    add_bullet(doc, "Software heartbeat pinging the external hardware watchdog every 200 ms; automatic fallback to DS3231 RTC when GPS signal is shadowed (e.g. tunnels/sheds); non-volatile parameter storage in internal Flash EEPROM emulation.", bold_prefix="Failsafe Management & Watchdog: ")

    add_heading_2(doc, "2.3 Work Package 3 (WP-3): Mechanical Enclosure & Thermal Engineering")
    add_bullet(doc, "Custom extruded aluminum or 1.2 mm cold-rolled steel enclosure designed for harsh railway environments, featuring anodized / powder-coated finish.", bold_prefix="Chassis Construction: ")
    add_bullet(doc, "Dual mounting capability: Standard 35 mm DIN-Rail mount clips on rear chassis and detachable brackets for 19-inch rack / wall panel mounting.", bold_prefix="Mounting Flexibility: ")
    add_bullet(doc, "ST7920 128×64 Graphic LCD window, diagnostic LED indicators, USB Type-A port, Extraction Push-Button, and MicroSD card slot (secured behind a tamper-evident dust cover).", bold_prefix="Front Panel Interface: ")
    add_bullet(doc, "DB9 RS232 female connector, 3-pin pluggable Phoenix terminal block for 24V DC power, RJ45 Ethernet port, SMA female connector for active GNSS antenna, and M4 earth grounding stud.", bold_prefix="Rear Panel Connectors: ")
    add_bullet(doc, "IP54 ingress protection rating against dust and water spray; passive conduction cooling with no internal moving parts (fans), operating from -10°C to +70°C.", bold_prefix="Thermal & Ingress Protection: ")

    add_heading_2(doc, "2.4 Work Package 4 (WP-4): Desktop Configuration & Diagnostic Software Utility")
    add_bullet(doc, "Standalone Windows 10/11 64-bit desktop GUI application (packaged as a lightweight single-file executable or installer).", bold_prefix="Platform & Architecture: ")
    add_bullet(doc, "Form-based interface to read/write Station ID, Station Name, Rail Coach Number, Panel ID, Quectel L89 GNSS Sync Interval (4 to 6 hours), Device Static IP / Subnet / Gateway, and Central Server IP / Port.", bold_prefix="Configuration Management: ")
    add_bullet(doc, "Integrated AES decryption / password module to unlock and import encrypted CSV logs from USB drives or direct SD card readers.", bold_prefix="Encrypted Log Importer: ")
    add_bullet(doc, "Interactive tabular log grid with filtering (date range, relay state, failsafe S/T/D packets), graphical timeline plotting, GPS track visualization, and one-click export to unencrypted CSV, Microsoft Excel (.xlsx), or PDF audit reports.", bold_prefix="Analytics & Visualization: ")
    add_bullet(doc, "Real-time serial/Ethernet packet sniffer displaying live hex/ASCII data stream for field commissioning and maintenance engineers.", bold_prefix="Live Diagnostic Monitor: ")

    add_heading_2(doc, "2.5 Work Package 5 (WP-5): System Integration, Testing & Environmental Pre-Compliance")
    add_bullet(doc, "Integration of hardware, firmware, ST7920 display, enclosure, and desktop utility followed by 72-hour continuous burn-in testing under simulated 100% bus utilization.", bold_prefix="In-Lab Verification: ")
    add_bullet(doc, "Joint functional testing at CEL R&D facility with real SSBPAC Block Instruments and simulated railway track relay transitions.", bold_prefix="SSBPAC Hardware-in-the-Loop (HIL): ")
    add_bullet(doc, "Pre-compliance environmental testing adhering to RDSO/SPN/144 guidelines: Dry Heat (+70°C), Cold (-10°C), Damp Heat (95% RH), Dielectric Voltage Withstand (2 kV), and Vibration/Shock endurance.", bold_prefix="Pre-Compliance Environmental Screening: ")

    # ------------------ 3. ARCHITECTURE & BLOCK DIAGRAMS ------------------
    add_heading_1(doc, "3. System Architecture & Technical Specifications")
    add_body_p(doc,
        "Figure 2 illustrates the complete hardware architecture of the proposed Data Logger Unit, highlighting "
        "the signal pathways between the SSBPAC Block Instrument, ATSAMD21 MCU core, Quectel L89 GNSS engine, ST7920 SPI Display, "
        "power supply, and peripheral communication interfaces."
    )

    img_arch = r"images\ssbpac_data_logger_architecture_st7920.png"
    if os.path.exists(img_arch):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_arch, width=Inches(6.4))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        r_cap = p_cap.add_run("Figure 2: SSBPAC & Railway Coach Data Logger - System Hardware Architecture (with Quectel L89 GNSS & ST7920 SPI Display)")
        format_run(r_cap, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "3.1 Telemetry Processing Pipeline & Framing Rule")
    add_body_p(doc,
        "Figure 3 illustrates the three-stage data processing pipeline. Delimiters '%' (SOF) and '$' (EOF) are strictly retained "
        "inside the UART ring buffer for frame boundary validation and stream synchronization, but are stripped during storage "
        "to ensure structured, clean CSV/database logging."
    )

    img_pipe = r"images\ssbpac_telemetry_pipeline.jpg"
    if os.path.exists(img_pipe):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(4)
        p_img2.paragraph_format.space_after = Pt(4)
        run_img2 = p_img2.add_run()
        run_img2.add_picture(img_pipe, width=Inches(6.4))
        
        p_cap2 = doc.add_paragraph()
        p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap2.paragraph_format.space_after = Pt(10)
        r_cap2 = p_cap2.add_run("Figure 3: Telemetry Pipeline & Protocol Framing Flow (Retained in Buffer, Stripped in Storage)")
        format_run(r_cap2, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "3.2 Technical Specifications Summary Table")
    spec_headers = ["Subsystem / Parameter", "Engineering Specification", "Railway Standard Reference"]
    spec_data = [
        ["Processing Unit", "Microchip ATSAMD21G18A 32-bit ARM Cortex-M0+ (48 MHz, 256 KB Flash, 32 KB SRAM)", "Industrial Grade (-40°C to +85°C)"],
        ["Front Panel Display", "ST7920 128×64 Monochrome Graphic LCD (Native 3-Wire SPI Serial: CS, SID, SCLK; PSB=GND)", "High-Contrast Field Diagnostics (3 Pins)"],
        ["Operating Voltage", "Nominal 24V DC (operating range: 9V to 36V DC) via isolated DC-DC converter", "RDSO/SPN/144 Railway Power Compliance"],
        ["Power Consumption", "< 5.0 W during active GNSS lock and Ethernet transmission (< 1.5 W standby)", "Energy Efficient Railway Norms"],
        ["SSBPAC Serial Interface", "RS232 via DB9 Female connector; 1200 Baud, 8-N-1; 2.5 kV Galvanic Isolation", "EIA/TIA-232-F / Railway Signalling Isolation"],
        ["GNSS Positioning Engine", "Quectel L89 Multi-Constellation (GPS L1, NavIC L5, GLONASS, Galileo, BDS)", "IRNSS / NavIC Compliant (ISRO / RDSO)"],
        ["GNSS Timekeeping Accuracy", "Pulse-Per-Second (PPS) output synchronized to UTC within ±20 nanoseconds", "ITU-T G.8272 / Absolute Telemetry Timestamping"],
        ["Local Real-Time Clock", "Maxim DS3231SN TCXO RTC with CR2032 coin cell; accuracy ±2 ppm", "Holdover timing during tunnel transits"],
        ["GNSS Sync Frequency", "Power-On immediate baseline fix; automated recurring sync every 4 to 6 hours", "Custom CEL Railway Specification"],
        ["Local Storage", "Push-push MicroSD Card slot supporting 16GB / 32GB / 64GB industrial cards", "FAT32/exFAT; 100,000+ rolling records"],
        ["Storage Security", "Encrypted / password-protected CSV archive containers on MicroSD card", "Tamper-Proof Railway Audit Integrity"],
        ["Network Interface", "10/100 Mbps Ethernet RJ45 with magnetics; TCP Sockets / HTTP POST / MQTT", "IEEE 802.3 / Divisional Server Telemetry"],
        ["Offline Data Export", "USB 2.0 Host Type-A port; one-touch push button extraction with LED telemetry", "High-speed FAT32 dump to standard USB drives"],
        ["Watchdog Supervision", "External hardware Watchdog Timer IC with autonomous hardware reset trigger", "Failsafe Reliability / Zero Firmware Hangup"],
        ["Enclosure & Ingress", "Extruded Aluminum / MS sheet housing; DIN-rail and 19\" rack mount; IP54", "RDSO/SPN/144 Environmental Enclosure"],
        ["Operating Temperature", "-10°C to +70°C operating; -20°C to +85°C storage; 95% RH non-condensing", "RDSO Climatic Severity Class B"]
    ]
    create_styled_table(doc, spec_headers, spec_data, [Inches(1.8), Inches(3.4), Inches(1.8)])

    # ------------------ 4. DELIVERABLES MATRIX ------------------
    add_heading_1(doc, "4. Deliverables & Work Products")
    add_body_p(doc,
        "Hbeonlabs Technologies will supply the following deliverables to Central Electronics Limited (CEL) "
        "categorized by Hardware, Firmware, Software, Documentation, and Support."
    )

    deliv_headers = ["ID", "Category", "Deliverable Item Description", "Quantity / Format"]
    deliv_data = [
        ["D-01", "Hardware", "Fully assembled Data Logger Units with ST7920 SPI Graphic Display (Prototype Batch)", "2 Units"],
        ["D-02", "Hardware", "Production-grade Pilot Batch Data Logger Units in rugged IP54 enclosures", "5 Units (or per PO)"],
        ["D-03", "Hardware", "External Active GNSS Rooftop/Window Patch Antenna with 3m low-loss SMA cable", "1 per Unit"],
        ["D-04", "Hardware", "Industrial-grade 32GB MicroSD Card pre-formatted with FAT32 security structure", "1 per Unit"],
        ["D-05", "Hardware", "Pluggable Phoenix 24V power terminal block & DB9 serial interface cable", "1 per Unit"],
        ["D-06", "Firmware", "Production Firmware Binaries (.HEX and .ELF files) for ATSAMD21 MCU", "Electronic (Git Repository)"],
        ["D-07", "Firmware", "Documented C/C++ firmware source code, ST7920 SPI display drivers, and MPLAB X project", "Electronic (Git Repository)"],
        ["D-08", "Software", "Desktop Configuration & Diagnostic Software Utility (Windows 10/11 64-bit installer)", "Electronic Executable + Source"],
        ["D-09", "Design Files", "Hardware Schematic Schematics (PDF & Altium/OrCAD native files)", "Electronic (PDF + CAD)"],
        ["D-10", "Design Files", "PCB Layout Gerber Files, Drill Files, Pick-and-Place files, and Stackup specs", "RS-274X Standard"],
        ["D-11", "Design Files", "Comprehensive Bill of Materials (BOM) with manufacturer part numbers (MPN)", "Excel (.xlsx)"],
        ["D-12", "Design Files", "3D CAD STEP / DXF mechanical drawings for chassis and mounting brackets", "STEP / 3D CAD"],
        ["D-13", "Reports", "Factory Acceptance Test (FAT) Procedure & In-Lab Validation Test Reports", "Signed PDF Document"],
        ["D-14", "Reports", "Pre-Compliance Environmental Screening Test Reports (Temp, Vibration, Surge)", "Signed PDF Document"],
        ["D-15", "Manuals", "User Manual, Field Commissioning Guide, and Troubleshooting Procedures", "Word (.docx) & PDF"]
    ]
    create_styled_table(doc, deliv_headers, deliv_data, [Inches(0.5), Inches(1.0), Inches(4.1), Inches(1.4)])

    # ------------------ 5. WORK BREAKDOWN & TIMELINE ------------------
    add_heading_1(doc, "5. Project Schedule, Milestones & Work Breakdown Structure (WBS)")
    add_body_p(doc,
        "The project will be executed over a duration of 15 weeks from the date of contract signing or receipt of official "
        "Purchase Order (PO), structured across seven sequential milestones."
    )

    ms_headers = ["Milestone", "Phase Description", "Timeline", "Key Output / Sign-Off Deliverable"]
    ms_data = [
        ["MS-1", "System Requirements & Architecture Freeze", "Weeks 1–2", "SRS document, finalized pinout, ST7920 SPI display spec, CEL parameter freeze"],
        ["MS-2", "Hardware Schematics & PCB Design Freeze", "Weeks 3–5", "Altium schematics, 4-layer PCB Gerbers, preliminary BOM, 3D enclosure CAD"],
        ["MS-3", "PCB Prototyping & Board Bring-Up", "Weeks 6–7", "Bare PCB fab, assembly of 2 prototype boards, power-on test, ST7920 display test"],
        ["MS-4", "Firmware Development & GNSS Integration", "Weeks 8–9", "ATSAMD21 firmware v1.0, UART %...$ parser, Quectel L89 NMEA parser, PPS sync"],
        ["MS-5", "Desktop Tool & Full System Integration", "Weeks 10–11", "Windows GUI configuration tool, encrypted SD logging, USB dump integration"],
        ["MS-6", "Pre-Compliance Testing & Burn-In", "Weeks 12–13", "72h continuous stress test, thermal cycling (-10°C to +70°C), FAT report"],
        ["MS-7", "Pilot Delivery & Field Trial Sign-Off", "Weeks 14–15", "Supply of Pilot Units, field demonstration at CEL/Railway site, Final SAT Sign-off"]
    ]
    create_styled_table(doc, ms_headers, ms_data, [Inches(0.8), Inches(2.5), Inches(1.1), Inches(2.6)])

    add_callout(doc,
        "Note on Acceleration: Hbeonlabs Technologies has already deployed a functioning proof-of-concept prototype unit at CEL "
        "offices. This pre-validated baseline reduces R&D risks and guarantees firm adherence to the 15-week delivery window.",
        bold_prefix="Demonstrated Capability: "
    )

    # ------------------ 6. ROLES & RESPONSIBILITIES (RACI MATRIX) ------------------
    add_heading_1(doc, "6. Roles & Responsibilities (RACI Matrix)")
    add_body_p(doc,
        "The following RACI matrix specifies organizational accountability between Central Electronics Limited (CEL) and "
        "Hbeonlabs Technologies Pvt. Ltd. [R = Responsible, A = Accountable, C = Consulted, I = Informed]."
    )

    raci_headers = ["Project Activity / Task", "Hbeonlabs", "CEL", "Notes & Coordination"]
    raci_data = [
        ["System Requirements Specification (SRS) & Architecture", "A / R", "C", "Joint architectural sign-off"],
        ["RS232 Protocol & SSBPAC Telemetry Parameter Freeze", "C", "A / R", "CEL confirms baud, parity, and CSV schema"],
        ["Hardware Schematic & 4-Layer PCB Layout", "A / R", "I", "Hbeonlabs full engineering ownership"],
        ["ST7920 128×64 SPI Graphic LCD Integration", "A / R", "C", "Front panel UI screen layout validation"],
        ["Quectel L89 GNSS Antenna Integration & Validation", "A / R", "C", "CEL specifies internal vs external rooftop antenna"],
        ["Enclosure 3D CAD Design & Mechanical Fabrication", "A / R", "C", "CEL validates DIN-rail / rack space envelope"],
        ["Embedded Firmware Coding (ATSAMD21 + FreeRTOS/Bare)", "A / R", "I", "C-code implementation of protocol & drivers"],
        ["Windows Desktop Configuration Tool Development", "A / R", "C", "GUI design and parameter layout review"],
        ["Prototype Assembly & Laboratory Bring-Up", "A / R", "I", "Assembly at Hbeonlabs SMT manufacturing facility"],
        ["SSBPAC Hardware-in-the-Loop Integration Testing", "R", "A / C", "Conducted at CEL R&D facility with real SSBPAC"],
        ["Pre-Compliance Environmental & Burn-In Testing", "A / R", "I", "Testing against RDSO/SPN/144 guidelines"],
        ["Supply of Prototype & Pilot Batch Hardware Units", "A / R", "I", "Physical delivery with test certificates"],
        ["Field Trial Demonstration on Railway Track / Coach", "C", "A / R", "CEL coordinates railway division track trials"],
        ["Final Site Acceptance Testing (SAT) Sign-Off", "R", "A", "Formal milestone sign-off and project closure"]
    ]
    create_styled_table(doc, raci_headers, raci_data, [Inches(2.5), Inches(0.9), Inches(0.9), Inches(2.7)])

    # ------------------ 7. ACCEPTANCE CRITERIA & TESTING ------------------
    add_heading_1(doc, "7. Quality Assurance & Acceptance Testing Methodology")
    add_body_p(doc,
        "The project deliverables must satisfy rigorous Factory Acceptance Testing (FAT) at Hbeonlabs premises and Site Acceptance "
        "Testing (SAT) at CEL premises before commercial sign-off."
    )

    add_heading_2(doc, "7.1 Factory Acceptance Testing (FAT) Criteria")
    add_bullet(doc, "Continuous 24-hour reception of simulated SSBPAC serial packets at 1200 baud with 0% dropped bytes or framing sync errors.", bold_prefix="1. Zero Serial Data Loss: ")
    add_bullet(doc, "ST7920 128×64 LCD displays real-time relay status, coach ID, and GPS coordinates with sharp contrast and < 100 ms refresh response over native SPI bus.", bold_prefix="2. Operator Display Functionality: ")
    add_bullet(doc, "Quectel L89 GNSS must achieve 3D location lock within < 45 seconds (Cold Start) and < 2 seconds (Hot Start). Time synchronization pulse (PPS) must discipline the internal RTC within ±1 ms.", bold_prefix="3. GNSS Fix & Time Synchronization: ")
    add_bullet(doc, "Verification of automated GNSS re-sync cycle every 4 to 6 hours and graceful fallback to DS3231 RTC when GPS signal is blocked.", bold_prefix="4. 4–6 Hour Scheduled Re-Sync: ")
    add_bullet(doc, "Successful writing and reading of 100,000 continuous event records on the MicroSD card without file corruption.", bold_prefix="5. MicroSD Card Longevity & Integrity: ")
    add_bullet(doc, "Insertion of a standard FAT32 USB Pen Drive and single-button press must extract 100% of selected daily logs within 30 seconds; verified via MD5/SHA256 checksum comparison.", bold_prefix="6. One-Touch USB Extraction: ")
    add_bullet(doc, "Transmitting normalized telemetry packets over Ethernet to a local TCP socket / MQTT broker with < 100 ms latency.", bold_prefix="7. Ethernet Connectivity: ")
    add_bullet(doc, "Simulated microcontroller code hang must trigger external watchdog reset within 1.6 seconds.", bold_prefix="8. Watchdog Hardware Reset: ")

    add_heading_2(doc, "7.2 Site Acceptance Testing (SAT) Criteria")
    add_bullet(doc, "Seamless connectivity with CEL's operational SSBPAC / SSDPSC Block Instrument over isolated DB9 RS232 without loading signal lines.", bold_prefix="1. In-Situ Non-Intrusive Tap: ")
    add_bullet(doc, "Accurate capture of S, T, and D packets during system reboot and real-time capture of D-packet relay state changes during block section clearance/occupation.", bold_prefix="2. Operational Event Capture: ")
    add_bullet(doc, "Desktop GUI utility successfully connects over serial/Ethernet, configures station metadata, imports encrypted logs, and renders visual audit reports.", bold_prefix="3. Desktop Tool Validation: ")

    # ------------------ 8. CLIENT OBLIGATIONS & DEPENDENCIES ------------------
    add_heading_1(doc, "8. Client Obligations, Dependencies & Assumptions")
    add_body_p(doc, "The timely execution of this SOW depends upon the following inputs and support from Central Electronics Limited (CEL):")
    add_bullet(doc, "Providing access to SSBPAC test units, operational signal simulators, and golden serial log samples at CEL's R&D laboratory.", bold_prefix="1. SSBPAC Hardware & Test Bench: ")
    add_bullet(doc, "Formal confirmation of Section 5 parameters (Section 5 of Technical Proposal): Serial interface parameters, Station/Coach metadata format, CSV column ordering, Ethernet protocol selection, and GNSS antenna mounting preference.", bold_prefix="2. Specification Sign-Off: ")
    add_bullet(doc, "CEL will provide the destination IP address, port number, and API endpoints for the Central Railway Server to facilitate Ethernet telemetry testing.", bold_prefix="3. Server Endpoint Details: ")
    add_bullet(doc, "CEL technical leads will review and provide written feedback or acceptance on milestone submissions within seven (7) working days of receipt.", bold_prefix="4. Timely Milestone Reviews: ")
    add_bullet(doc, "CEL will secure necessary railway permissions, safety clearances, and physical coach access for pilot field trials.", bold_prefix="5. Field Trial Logistics: ")

    # ------------------ 9. CHANGE MANAGEMENT ------------------
    add_heading_1(doc, "9. Change Management Procedure")
    add_body_p(doc,
        "Any modification, addition, or deletion to the scope of work, technical specifications, or milestone deliverables defined in this SOW "
        "must be processed via the formal Change Control Procedure:"
    )
    add_bullet(doc, "Either party submits a written Change Request Form (CRF) detailing the requested modification, technical rationale, and priority.", bold_prefix="1. Change Request Submission: ")
    add_bullet(doc, "Hbeonlabs will perform an engineering impact analysis within five (5) working days, assessing impact on cost, component lead times, and overall project schedule.", bold_prefix="2. Technical & Commercial Evaluation: ")
    add_bullet(doc, "No change will be implemented until a formal Change Order is mutually approved and signed by authorized signatories of both CEL and Hbeonlabs.", bold_prefix="3. Mutual Authorization: ")

    # ------------------ 10. INTELLECTUAL PROPERTY & CONFIDENTIALITY ------------------
    add_heading_1(doc, "10. Intellectual Property Rights & Confidentiality")
    add_heading_2(doc, "10.1 Intellectual Property (IP) Ownership")
    add_bullet(doc, "All custom project-specific deliverables developed exclusively for CEL under this SOW—including customized hardware schematics, PCB layouts, custom application firmware binaries, desktop software source code, and user documentation—shall become the proprietary property of Central Electronics Limited (CEL) upon full commercial settlement.", bold_prefix="Project-Specific Deliverables: ")
    add_bullet(doc, "Hbeonlabs Technologies retains ownership of its pre-existing core IP, proprietary bootloaders, foundational RTOS drivers, and reusable algorithm libraries. Hbeonlabs grants CEL a perpetual, irrevocable, royalty-free, non-exclusive license to use, deploy, and modify such background IP strictly in connection with the supplied Data Logger Units.", bold_prefix="Pre-Existing Background IP: ")

    add_heading_2(doc, "10.2 Non-Disclosure & Confidentiality")
    add_body_p(doc,
        "Both parties agree to treat all technical documentation, circuit schematics, protocol descriptions, pricing structures, and railway operational "
        "data as strictly confidential. Neither party shall disclose confidential information to any third party without prior written consent, "
        "for a period of five (5) years following the termination of this agreement."
    )

    # ------------------ 11. WARRANTY & SLA ------------------
    add_heading_1(doc, "11. Warranty, Support & Maintenance (SLA)")
    add_bullet(doc, "All hardware units supplied under this project are backed by a comprehensive twelve (12) month warranty covering manufacturing defects, component failures under normal operating conditions, and firmware bug fixes.", bold_prefix="1. Standard Warranty: ")
    add_bullet(doc, "Critical defects (causing total device halt, unrecoverable data loss, or safety non-compliance) will be acknowledged within 4 hours, with an engineering patch or replacement unit dispatched within 48 hours.", bold_prefix="2. Service Level Agreement (SLA) for Critical Issues: ")
    add_bullet(doc, "Major/Minor defects (minor GUI anomalies or non-blocking protocol edge cases) will be resolved via updated firmware releases within five (5) business days.", bold_prefix="3. Non-Critical Bug Fixes: ")
    add_bullet(doc, "Following the 12-month warranty period, CEL and Hbeonlabs may enter into an Annual Maintenance Contract (AMC) covering long-term spare parts, software maintenance, and railway field support.", bold_prefix="4. Post-Warranty AMC: ")

    # ------------------ 12. SIGN-OFF BLOCK ------------------
    add_heading_1(doc, "12. Authorization & Execution Sign-Off")
    add_body_p(doc,
        "By signing below, Central Electronics Limited (CEL) and Hbeonlabs Technologies Pvt. Ltd. agree to the complete technical scope, "
        "deliverables, timelines, terms, and conditions outlined in this Statement of Work (SOW)."
    )

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    sig_table = doc.add_table(rows=6, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_widths = [Inches(3.5), Inches(3.5)]

    sig_data = [
        ["For Central Electronics Limited (CEL):", "For Hbeonlabs Technologies Pvt. Ltd.:"],
        ["Authorized Signatory: ________________________", "Authorized Signatory: ________________________"],
        ["Name: ________________________________________", "Name: ________________________________________"],
        ["Designation: _________________________________", "Designation: _________________________________"],
        ["Date: ________________________________________", "Date: ________________________________________"],
        ["Official Seal / Stamp:                        ", "Official Seal / Stamp:                        "]
    ]

    for row_idx, row_items in enumerate(sig_data):
        row = sig_table.rows[row_idx]
        for col_idx, item_text in enumerate(row_items):
            cell = row.cells[col_idx]
            cell.width = sig_widths[col_idx]
            set_cell_background(cell, "FFFFFF" if row_idx > 0 else "F0F4F8")
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(item_text)
            is_hdr = (row_idx == 0)
            format_run(r, font_name="Calibri", size_pt=9.5, bold=is_hdr, color_rgb=(15, 41, 66) if is_hdr else (30, 41, 59))

    out_primary = "Statement_of_Work_SSBPAC_Data_Logger_CEL_Hbeonlabs.docx"
    out_st7920 = "Statement_of_Work_SSBPAC_Data_Logger_CEL_Hbeonlabs_ST7920.docx"
    out_v2 = "Statement_of_Work_SSBPAC_Data_Logger_CEL_Hbeonlabs_v2.docx"
    
    saved_paths = []
    for p in [out_primary, out_st7920]:
        try:
            doc.save(p)
            print(f"SOW saved successfully at: {os.path.abspath(p)}")
            saved_paths.append(p)
        except PermissionError:
            print(f"Note: {p} is currently open in Word.")

    if not saved_paths:
        doc.save(out_v2)
        print(f"Both primary and ST7920 files were locked; saved to: {os.path.abspath(out_v2)}")

if __name__ == "__main__":
    build_sow_doc()
