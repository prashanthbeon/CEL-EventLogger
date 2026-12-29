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
    """Adds an executive callout box with a colored left border and soft background."""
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

def create_styled_table(doc, headers, data, col_widths):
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

def setup_header_footer(section, doc_title="Statement of Work (SOW) — Smart Dairy & Dial ERP Milk IoT"):
    header = section.header
    p_head = header.paragraphs[0]
    p_head.text = ""
    p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_head = p_head.add_run(f"Dial ERP / Smart Dairy Solutions  |  {doc_title}")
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

def build_dairy_sow_doc():
    doc = Document()
    
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        setup_header_footer(s)
        
    # ------------------ FIRST PAGE: COVER & METADATA ------------------
    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(0)
    p_pre.paragraph_format.space_after = Pt(2)
    r_pre = p_pre.add_run("STATEMENT OF WORK (SOW)")
    format_run(r_pre, font_name="Calibri", size_pt=20, bold=True, color_rgb=(15, 41, 66))

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(8)
    r_sub = p_sub.add_run("Design, Development & Deployment of Smart IoT Milk Collection System (AMCS) Gateway, ST7920 128×64 SPI Graphic Display, Multi-Channel Serial Acquisition, Billing Printer Integration, Cloud Telemetry & Mobile Applications (Android & iOS)")
    format_run(r_sub, font_name="Calibri", size_pt=11, bold=True, color_rgb=(2, 132, 199))

    # Document Control Metadata Table
    meta_headers = ["Field", "Project Metadata Specification"]
    meta_data = [
        ["Project Title", "Smart Dairy & Dial ERP IoT Milk Collection Terminal & Cloud Ecosystem (AMCS)"],
        ["SOW Reference ID", "HBE-DIAL-ERP-SOW-2026-V1.2"],
        ["Effective Date", "November 30, 2026"],
        ["Target Domain", "Dairy Industry / Village Cooperative Milk Collection Centers (VDCS / BMC)"],
        ["Hardware Foundation", "Industrial 32-bit ARM Cortex ECU Controller Board"],
        ["Front Panel Display", "ST7920 128×64 Graphic LCD (Native 3-Wire SPI Serial Mode: CS, SID, SCLK; PSB=GND)"],
        ["Contractor / Developer", "Hbeonlabs Technologies Pvt. Ltd., Noida / Greater Noida (U.P.)"],
        ["Client / Stakeholder", "Dial ERP / Dairy Automation & Cooperative Technology Partner"],
        ["Project Duration", "16 Weeks from Contract Signing / Official Purchase Order"],
        ["Classification", "Commercial-in-Confidence / Engineering Statement of Work"]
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
        r_cap_mb = p_cap_mb.add_run("Figure 1: Industrial IoT Main Controller Board (Core Hardware Engine for Smart Dairy & Dial ERP AMCS Terminal)")
        format_run(r_cap_mb, font_name="Calibri", size_pt=9, italic=True, color_rgb=(100, 116, 139))

    add_callout(doc,
        "This Statement of Work (SOW) defines the end-to-end technical scope, hardware adaptation, multi-serial protocol "
        "drivers, ST7920 128×64 SPI Graphic Display integration, billing printer integration, GSM (4G)/Ethernet/Wi-Fi telemetry, "
        "cloud backend architecture, and Android/iOS mobile applications for an automated IoT Milk Collection System. The platform "
        "digitizes milk procurement at rural collection centers by capturing Milk Fat/SNF and Weight automatically, displaying live "
        "measurements on the front-panel ST7920 display, printing instant receipts, and streaming synchronized records to Dial ERP Cloud.",
        bold_prefix="Executive Summary & Project Scope: "
    )

    # PAGE BREAK TO START SECTION 1 CLEANLY ON NEXT PAGE
    doc.add_page_break()

    # ------------------ 1. PROJECT OBJECTIVES & BACKGROUND ------------------
    add_heading_1(doc, "1. Project Background & Business Objectives")
    add_body_p(doc,
        "In traditional dairy procurement operations across Village Dairy Cooperative Societies (VDCS) and Bulk Milk Coolers (BMC), "
        "milk intake processes are plagued by manual data entry errors, manipulation of milk fat/SNF readings, disputed weights, "
        "delayed farmer payments, and lack of real-time visibility for dairy federations. While ultrasonic Milk Fat Analyzers and "
        "electronic Weighing Scales are commonly deployed, they operate as disjointed, standalone instruments."
    )
    add_body_p(doc,
        "To eliminate human error, guarantee transparency, and accelerate procurement cycles, Dial ERP requires an integrated "
        "Smart Dairy IoT Gateway Terminal. Leveraging the proven industrial 32-bit ARM Cortex ECU architecture (previously validated in "
        "mission-critical industrial and railway data logging), this gateway will simultaneously interface with a Milk Fat Analyzer, an optional "
        "electronic Weighing Scale, a front-panel ST7920 128×64 Graphic Display (operating in native 3-wire SPI serial mode), and a high-speed "
        "thermal Billing Printer."
    )
    add_body_p(doc,
        "The system will compute milk payment values dynamically based on configured Fat/SNF rate charts, render real-time results on the "
        "ST7920 display, print an immediate receipt for the pouring farmer, and transmit all transaction telemetry to the Dial ERP cloud server "
        "via 4G GSM or local Ethernet/Wi-Fi. A cross-platform mobile app (Android & iOS) will deliver real-time pouring notifications and digital "
        "passbook access to farmers while providing society operators with shift-management tools."
    )

    # ------------------ 2. DETAILED SCOPE OF WORK ------------------
    add_heading_1(doc, "2. Detailed Scope of Work (Work Breakdown Structure)")
    add_body_p(doc, "The project scope is structured into six comprehensive engineering work packages:")

    add_heading_2(doc, "2.1 Work Package 1 (WP-1): ECU Hardware Adaptation & Peripheral Interfaces")
    add_bullet(doc, "Utilizing the proven 32-bit ARM Cortex-M0+ ECU controller (Microchip ATSAMD21 / equivalent) running at 48 MHz with 256 KB Flash and 32 KB SRAM.", bold_prefix="Core Processing Engine: ")
    add_bullet(doc, "Port 1: Isolated RS232 / TTL interface dedicated to the Milk Fat Analyser (supporting Ekomilk, Lactoscan, Master, Milkotester, CEL). Port 2: Isolated RS232 / TTL interface dedicated to the electronic Weighing Scale (Avery, Essae, Phoenix, Contech). Port 3: Dedicated serial / TTL port or USB Host for the ESC/POS Billing Receipt Printer.", bold_prefix="Triple Serial Subsystem: ")
    add_bullet(doc, "Integration of ST7920 128×64 Monochrome Graphic LCD operating in Native 3-Wire SPI Serial mode (CS, SID/MOSI, SCLK, and /RST with PSB strapped to GND). Utilizing native serial mode frees up valuable GPIOs on the ARM Cortex ECU controller, enabling dedicated hardware UARTs for the Milk Fat Analyser, Weighing Scale, and Billing Printer while rendering crisp graphical text, milk parameters, and farmer transaction summaries.", bold_prefix="Front-Panel Operator Display (ST7920 Native SPI): ")
    add_bullet(doc, "Quectel 4G LTE Cat-1 cellular modem (EC200U / EG915) with automatic 2G fallback, push-push Nano-SIM socket, and high-gain external SMA rod antenna.", bold_prefix="Cellular 4G GSM Subsystem: ")
    add_bullet(doc, "Hardwired 10/100 Mbps RJ45 Ethernet controller (W5500) with integrated magnetics for reliable wired broadband at society offices.", bold_prefix="Ethernet Connectivity: ")
    add_bullet(doc, "Integrated 2.4 GHz 802.11 b/g/n Wi-Fi co-processor (ESP32/ESP8266 or SoC interface) supporting both SoftAP mode (direct smartphone connection) and Station mode (local Wi-Fi router).", bold_prefix="Local Wi-Fi Subsystem: ")
    add_bullet(doc, "Wide-range DC-DC power converter (9V to 36V DC input, nominal 12V/24V) with integrated battery charging circuitry supporting an external 12V Li-ion / Lead-Acid battery for 4–6 hours of uninterrupted operation during rural power cuts.", bold_prefix="Power Conditioning & Battery Backup: ")
    add_bullet(doc, "Push-push MicroSD card slot and onboard SPI Flash for secure local transactional logging; Maxim DS3231SN TCXO RTC with coin-cell backup for authoritative offline timestamping.", bold_prefix="Storage & Real-Time Clock: ")

    add_heading_2(doc, "2.2 Work Package 2 (WP-2): Embedded Firmware & Multi-Protocol Parser")
    add_bullet(doc, "Non-blocking circular DMA/UART ring buffer continuously monitoring incoming frames from the analyzer. Firmware parses Fat%, SNF%, Added Water%, CLR/Density, Protein%, and Milk Temperature.", bold_prefix="Milk Analyzer Protocol Parser: ")
    add_bullet(doc, "Continuous stream or poll-response parser capturing gross/tare/net weight. Includes anti-tamper debounce logic to ensure weight is captured only once the scale reports a 'STABLE' weight indicator.", bold_prefix="Weighing Scale Parser & Debounce: ")
    add_bullet(doc, "High-performance SPI display driver driving the ST7920 128×64 LCD. Displays live pouring data (Farmer ID, Milk Type, Weight, Fat, SNF, Rate/L, Total ₹), scale stability icon, GSM signal strength bars, Wi-Fi status, and error alerts with multi-lingual font support (English & Hindi).", bold_prefix="ST7920 Graphic Display GUI Engine: ")
    add_bullet(doc, "Dynamic ESC/POS command generator supporting 2-inch (58mm) and 3-inch (80mm) thermal printers. Generates multi-lingual receipts with barcode / QR code containing Member ID, Milk Type, Weight, Fat, SNF, Rate/Liter, and Total Amount.", bold_prefix="Thermal Billing Receipt Engine: ")
    add_bullet(doc, "Store-and-Forward transactional database engine. When cellular or Ethernet connectivity is lost, transactions are written to local MicroSD / Flash with a 'PENDING_SYNC' status. Once network is re-established, the gateway automatically flushes records to the cloud without dropping a single record.", bold_prefix="Offline Store-and-Forward Engine: ")
    add_bullet(doc, "MQTT / HTTPS client streaming JSON payloads over 4G GSM, with automatic failover to Ethernet or Wi-Fi. Incorporates local Wi-Fi / BLE sockets allowing the mobile app to configure society parameters or read shift summaries locally.", bold_prefix="Cloud Telemetry & Local Sockets: ")

    add_heading_2(doc, "2.3 Work Package 3 (WP-3): Cloud Backend, Database & Web Admin Portal")
    add_bullet(doc, "Microservices-based cloud platform hosted on AWS / DigitalOcean, leveraging high-throughput MQTT broker (EMQX / Mosquitto), PostgreSQL / TimescaleDB for time-series transactions, and Redis cache.", bold_prefix="Cloud Infrastructure: ")
    add_bullet(doc, "Multi-tier rate chart configuration supporting 2D matrix (Fat vs SNF grid), formula-based calculation (Rate = Fat*A + SNF*B), and separate Cow / Buffalo pricing tables. Automatically pushes updated rate charts down to gateways.", bold_prefix="Dynamic Rate Chart Engine: ")
    add_bullet(doc, "Shift tracking (Morning and Evening shifts), shift auto-locking, shift summary aggregation, and direct payment advice generation for direct bank transfer (DBT / NEFT / UPI CSV export).", bold_prefix="Society Shift & Ledger Management: ")
    add_bullet(doc, "Role-based dashboards for Dairy Federation Executives, BMC Managers, Society Operators, and Field Technicians, displaying live procurement liters, average quality metrics, and water adulteration alerts.", bold_prefix="Web Management Portal: ")
    add_bullet(doc, "Device heartbeat monitoring, remote telemetry health, cellular signal RSSI tracking, and Over-the-Air (OTA) firmware upgrade management.", bold_prefix="IoT Device Fleet Management: ")

    add_heading_2(doc, "2.4 Work Package 4 (WP-4): Mobile Applications (Android & iOS)")
    add_bullet(doc, "Cross-platform mobile application developed using Flutter / React Native, deployed on Google Play Store and Apple App Store.", bold_prefix="Architecture & Technology: ")
    add_bullet(doc, "Real-time push notification upon milk pouring with complete transaction slip details (Weight, Fat%, SNF%, Amount); digital passbook showing daily pourings, credit adjustments, bonuses, and historical quality graphs.", bold_prefix="Farmer Mobile App Module: ")
    add_bullet(doc, "Direct Wi-Fi / Bluetooth pairing with the ECU gateway for field commissioning; manual weight/fat entry fallback mode (with supervisor passcode); shift closing summary; printer re-trigger; offline sync.", bold_prefix="Society Operator Module: ")
    add_bullet(doc, "Multi-lingual user interface supporting English, Hindi, and prominent regional dairy languages (Gujarati, Marathi, Punjabi, Kannada, Telugu).", bold_prefix="Localization: ")

    add_heading_2(doc, "2.5 Work Package 5 (WP-5): Billing Printer Integration & Receipt Customization")
    add_bullet(doc, "Direct serial RS232 / USB Host ESC/POS command protocol driving standard 2-inch (58 mm) and 3-inch (80 mm) thermal printers.", bold_prefix="Hardware Interface: ")
    add_bullet(doc, "Customizable ticket layout including Society Name, Center ID, Shift (Morning/Evening), Date/Time, Member ID, Farmer Name, Milk Type (Cow/Buffalo), Weight (kg/L), Fat%, SNF%, Rate per Liter, Total Amount, and QR code for digital slip verification.", bold_prefix="Receipt Formats: ")
    add_bullet(doc, "Dual-receipt printing capability (Farmer Copy and Society Copy) with configurable reprint lockouts to prevent fraud.", bold_prefix="Audit Compliance: ")

    add_heading_2(doc, "2.6 Work Package 6 (WP-6): Enclosure, Cable Harness & Field Validation")
    add_bullet(doc, "Rugged IP54 splash-resistant, milk-corrosion-resistant powder-coated sheet metal or industrial ABS enclosure with front display window for ST7920 LCD, designed for table-top or wall mounting in village collection sheds.", bold_prefix="Enclosure Design: ")
    add_bullet(doc, "Pre-fabricated industrial DB9 / circular connectors for Milk Analyzer, Weighing Scale, Printer, 24V power input, and external GSM/Wi-Fi antennas.", bold_prefix="Interconnect Harness: ")
    add_bullet(doc, "Comprehensive 14-day field pilot trial at an active village milk collection center validating continuous morning/evening shift collections under live field conditions.", bold_prefix="Pilot Deployment: ")

    # ------------------ 3. ARCHITECTURE & BLOCK DIAGRAMS ------------------
    add_heading_1(doc, "3. System Architecture & End-to-End Data Flow")
    add_body_p(doc,
        "Figure 2 illustrates the complete system architecture, showing data ingress from the Milk Fat Analyser and Weighing Scale "
        "into the ECU gateway, local generation of billing receipts via the thermal printer, local visual display on the ST7920 LCD, "
        "offline storage, and dual-channel telemetry (4G GSM / Ethernet) feeding the Dial ERP cloud backend and mobile applications."
    )

    img_dairy = r"images\smart_dairy_amcs_iot_architecture.png"
    if os.path.exists(img_dairy):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_dairy, width=Inches(6.4))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        r_cap = p_cap.add_run("Figure 2: Smart Dairy IoT Milk Collection System (AMCS) - Complete Architecture & Telemetry Data Flow")
        format_run(r_cap, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "3.1 Transactional Sequence & Protocol Flow")
    flow_table_headers = ["Step #", "Subsystem / Stage", "Operational Action & Data Content", "Protocol / Interface"]
    flow_table_data = [
        ["1", "Milk Pouring & Weighing", "Farmer pours milk into can on Weighing Scale; stable weight is captured automatically.", "RS232 (Port 2) @ 9600 Baud"],
        ["2", "Milk Sample Analysis", "Sample drawn into Milk Fat Analyser; measures Fat%, SNF%, CLR, Added Water%.", "RS232 (Port 1) @ 9600 Baud"],
        ["3", "ECU Gateway Processing", "Gateway associates Member ID, fetches Rate Chart, computes Total Payable = Weight * Rate.", "Internal 32-bit MCU Core"],
        ["4", "Local ST7920 Display", "Renders Member ID, Weight, Fat, SNF, Rate/L, and Total Amount on front LCD.", "3-Wire SPI Serial (CS, SID, SCLK)"],
        ["5", "Instant Receipt Printing", "Gateway sends ESC/POS print stream; thermal printer prints detailed milk slip.", "RS232 / USB (Port 3) @ 9600/115200"],
        ["6", "Local Storage & Store/Forward", "Transaction record written to FAT32 MicroSD card; marked 'PENDING_SYNC'.", "SPI Bus / FatFs File System"],
        ["7", "Cloud Telemetry Streaming", "Payload transmitted to Cloud MQTT broker; marked 'SYNCED' upon ACK receipt.", "4G LTE GSM / Ethernet (MQTT/JSON)"],
        ["8", "Farmer Mobile Notification", "Dial ERP Cloud pushes instant pouring notification & digital passbook update.", "Push Notification / REST API"]
    ]
    create_styled_table(doc, flow_table_headers, flow_table_data, [Inches(0.6), Inches(1.8), Inches(3.2), Inches(1.4)])

    add_callout(doc,
        "Zero-Loss Guarantee: In rural dairy collection societies where cellular connectivity is intermittent, the ECU gateway's "
        "Store-and-Forward engine guarantees 100% data retention. Farmers receive their printed receipts and visual display feedback "
        "immediately, and all records are safely queued in local encrypted flash until 4G GSM, Wi-Fi, or Ethernet connectivity is restored.",
        bold_prefix="Failsafe Rural Operation: "
    )

    # ------------------ 4. TECHNICAL SPECIFICATIONS ------------------
    add_heading_1(doc, "4. Technical Specifications Summary")
    
    spec_headers = ["Subsystem / Parameter", "Engineering Specification", "Standard / Remarks"]
    spec_data = [
        ["Core Processing Unit", "Microchip ATSAMD21 32-bit ARM Cortex-M0+ @ 48 MHz (256KB Flash, 32KB SRAM)", "Industrial Grade (-40°C to +85°C)"],
        ["Front Panel Display", "ST7920 128×64 Monochrome Graphic LCD (Native 3-Wire SPI Serial: CS, SID, SCLK; PSB=GND)", "High-Contrast Local Telemetry (3 Pins)"],
        ["Operating Voltage", "12V / 24V DC input (range: 9V to 36V DC) via isolated SMPS with surge protection", "Rural Grid Transient Protected"],
        ["Battery Backup", "Integrated 12V Li-ion / Lead-Acid battery charger supporting 4–6h operational UPS", "Uninterrupted Power for Village Sheds"],
        ["Analyzer Serial Port", "RS232 / TTL via DB9 / Phoenix connector; 1200–19200 Baud; 2.5 kV Galvanic Isolation", "Ekomilk, Lactoscan, Master, CEL"],
        ["Weighing Scale Port", "RS232 / TTL via DB9 / Phoenix connector; 2400–9600 Baud with stable weight debounce", "Avery, Essae, Phoenix, Contech"],
        ["Billing Printer Port", "RS232 / TTL / USB Host supporting ESC/POS standard thermal printers (58mm / 80mm)", "High-Speed Receipt Printing"],
        ["Cellular Connectivity", "Quectel 4G LTE Cat-1 (EC200U / EG915) with 2G fallback; Nano-SIM; SMA Antenna", "Bands: B1/B3/B5/B8/B34/B38/B39/B40/B41"],
        ["Ethernet Interface", "10/100 Mbps RJ45 with integrated magnetics; TCP/IP, MQTT, HTTP POST client", "IEEE 802.3 Compliant"],
        ["Local Wi-Fi Interface", "2.4 GHz 802.11 b/g/n; SoftAP mode & Station mode; WPA2-PSK security", "Local App Pairing & Offline Access"],
        ["Local Transaction Storage", "Industrial MicroSD Card (16GB/32GB) + Onboard SPI Flash; Store-and-Forward", "500,000+ Offline Records"],
        ["Hardware Timekeeping", "Maxim DS3231SN high-precision TCXO Real-Time Clock with CR2032 coin battery", "Sub-Second Accurate Timestamps"],
        ["Enclosure & Ingress", "Powder-coated sheet metal / industrial ABS housing; IP54 dust and splash resistant", "Milk & Chemical Vapor Resistant"],
        ["Operating Temperature", "-10°C to +65°C operating; 95% RH non-condensing", "Industrial Rural Environment Class"]
    ]
    create_styled_table(doc, spec_headers, spec_data, [Inches(1.8), Inches(3.4), Inches(1.8)])

    # ------------------ 5. DELIVERABLES MATRIX ------------------
    add_heading_1(doc, "5. Deliverables & Work Products")
    add_body_p(doc, "Hbeonlabs Technologies will supply the following deliverables categorized across Hardware, Firmware, Cloud, Mobile, and Documentation:")

    deliv_headers = ["ID", "Category", "Deliverable Item Description", "Quantity / Format"]
    deliv_data = [
        ["D-01", "Hardware", "Fully assembled Smart Dairy IoT ECU Gateway Units with ST7920 SPI Display (Prototype Batch)", "2 Units"],
        ["D-02", "Hardware", "Production-grade Pilot Batch IoT Gateway Units in rugged IP54 enclosures with display window", "5 Units (or per PO)"],
        ["D-03", "Hardware", "High-gain 4G LTE SMA rod antenna & 2.4 GHz Wi-Fi antenna", "1 set per Unit"],
        ["D-04", "Hardware", "Interconnect cable harness set (DB9 to Analyzer, Scale, and Printer cables)", "1 set per Unit"],
        ["D-05", "Hardware", "12V/2A Industrial Power Adapter with Indian 3-pin plug and surge protection", "1 per Unit"],
        ["D-06", "Firmware", "Production Firmware Binaries (.HEX / .ELF) for ARM Cortex ECU", "Electronic (Git Repo)"],
        ["D-07", "Firmware", "Documented C/C++ source code, ST7920 SPI display drivers, protocol parsers, and build scripts", "Electronic (Git Repo)"],
        ["D-08", "Cloud", "Deployed Cloud Backend (MQTT broker, Time-series DB, REST APIs, Rate Engine)", "Cloud Hosted + Docker"],
        ["D-09", "Cloud", "Web Admin Dashboard portal for Federation, BMC, and Society Operators", "Web Application URL + Source"],
        ["D-10", "Mobile", "Android Mobile Application (.APK and Google Play Store build)", "Play Store + Source"],
        ["D-11", "Mobile", "iOS Mobile Application (TestFlight and Apple App Store build)", "App Store + Source"],
        ["D-12", "Design Files", "Hardware Schematics (PDF & Altium native files), 4-Layer PCB Gerbers, and BOM", "Electronic (CAD / Gerbers)"],
        ["D-13", "Design Files", "3D CAD STEP / DXF mechanical drawings for enclosure and mounting brackets", "STEP / 3D CAD"],
        ["D-14", "Reports", "Factory Acceptance Test (FAT) Procedure & In-Lab Validation Test Reports", "Signed PDF Document"],
        ["D-15", "Reports", "14-Day Village Milk Collection Center Field Pilot Trial Report", "Signed PDF Document"],
        ["D-16", "Manuals", "User Manual, Operator Quick Start Guide, and API Integration Documentation", "Word (.docx) & PDF"]
    ]
    create_styled_table(doc, deliv_headers, deliv_data, [Inches(0.5), Inches(1.0), Inches(4.1), Inches(1.4)])

    # ------------------ 6. WORK BREAKDOWN & TIMELINE ------------------
    add_heading_1(doc, "6. Project Schedule, Milestones & Work Breakdown Structure (WBS)")
    add_body_p(doc,
        "The project will be executed over a 16-week period from contract execution / PO issuance, divided into seven sequential milestones:"
    )

    ms_headers = ["Milestone", "Phase Description", "Timeline", "Key Output / Sign-Off Deliverable"]
    ms_data = [
        ["MS-1", "Requirements Freeze & System Architecture", "Weeks 1–2", "SRS document, serial protocol specs for Analyzer/Scale/Printer, ST7920 display spec"],
        ["MS-2", "ECU Hardware Adaptation & PCB Design", "Weeks 3–5", "Schematics freeze, 4-layer PCB Gerbers, BOM with MPNs, 3D enclosure CAD"],
        ["MS-3", "Prototype Bring-Up & Multi-Serial Drivers", "Weeks 6–8", "2 assembled prototypes, validated RS232 drivers, ST7920 SPI display bring-up"],
        ["MS-4", "Cloud Backend & Dynamic Rate Chart Engine", "Weeks 8–10", "Deployed cloud backend, MQTT pipeline, REST APIs, Web Portal v1.0"],
        ["MS-5", "Mobile Apps Development (Android & iOS)", "Weeks 10–12", "Farmer app & Operator app beta builds (Android/iOS), BLE/Wi-Fi pairing"],
        ["MS-6", "System Integration & In-Lab Validation", "Weeks 12–14", "End-to-end integration (Scale->Analyzer->Display->Printer->Cloud->App), FAT testing"],
        ["MS-7", "Pilot Field Trial & Commercial Rollout", "Weeks 15–16", "14-day village field trial, SAT sign-off, pilot batch delivery, app store publish"]
    ]
    create_styled_table(doc, ms_headers, ms_data, [Inches(0.8), Inches(2.5), Inches(1.1), Inches(2.6)])

    # ------------------ 7. ROLES & RESPONSIBILITIES (RACI) ------------------
    add_heading_1(doc, "7. Roles & Responsibilities (RACI Matrix)")
    add_body_p(doc,
        "Accountability matrix mapping project activities between the Client and Hbeonlabs Technologies Pvt. Ltd. "
        "[R = Responsible, A = Accountable, C = Consulted, I = Informed]:"
    )

    raci_headers = ["Project Activity / Task", "Hbeonlabs", "Client", "Coordination Notes"]
    raci_data = [
        ["System Requirements & Architecture Sign-Off", "A / R", "C", "Joint architectural alignment"],
        ["Analyzer, Scale & Printer Protocol Specifications", "C", "A / R", "Client provides protocol frames & sample machines"],
        ["ECU Hardware Circuit Design & 4-Layer PCB Layout", "A / R", "I", "Hbeonlabs engineering ownership"],
        ["ST7920 128×64 SPI Graphic LCD Integration", "A / R", "C", "Front panel UI screen layout validation"],
        ["4G GSM, Wi-Fi & Ethernet Telemetry Stack", "A / R", "I", "Firmware implementation of MQTT/HTTPS"],
        ["ESC/POS Thermal Receipt Layout & Formatting", "R", "A / C", "Client approves receipt structure and language fonts"],
        ["Cloud Backend, Database & Web Admin Portal", "A / R", "C", "Cloud deployment and database architecture"],
        ["Mobile Applications Development (Android & iOS)", "A / R", "C", "UI/UX approval and store distribution"],
        ["Enclosure Fabrication & Interconnect Harness", "A / R", "C", "Mechanical design and IP54 testing"],
        ["In-Lab End-to-End System Integration Testing", "A / R", "C", "Factory Acceptance Testing (FAT)"],
        ["Village Milk Collection Center Field Pilot Trials", "R", "A / C", "Client coordinates village society site access"],
        ["Final Site Acceptance Testing (SAT) Sign-Off", "R", "A", "Formal project sign-off and milestone closure"]
    ]
    create_styled_table(doc, raci_headers, raci_data, [Inches(2.5), Inches(0.9), Inches(0.9), Inches(2.7)])

    # ------------------ 8. QUALITY ASSURANCE & ACCEPTANCE TESTING ------------------
    add_heading_1(doc, "8. Quality Assurance & Acceptance Testing Methodology")
    add_body_p(doc, "The Smart Dairy IoT solution will be subject to rigorous multi-tier testing before final commercial sign-off:")

    add_heading_2(doc, "8.1 Factory Acceptance Testing (FAT) Criteria")
    add_bullet(doc, "Continuous 48-hour testing ingesting 5,000 simulated milk collection cycles across all three serial ports simultaneously with 0% dropped bytes or packet framing corruptions.", bold_prefix="1. Multi-Port Serial Stability: ")
    add_bullet(doc, "Weighing scale anti-tamper logic must reject unstable readings; milk analyzer parser must correctly decode Fat%, SNF%, Added Water%, and CLR across 100% of test frames.", bold_prefix="2. Data Acquisition Accuracy: ")
    add_bullet(doc, "ST7920 128×64 LCD displays real-time farmer ID, weight, fat%, SNF%, and total amount with sharp contrast and < 100 ms refresh response over native SPI bus.", bold_prefix="3. Front-Panel Display Response: ")
    add_bullet(doc, "Dynamic rate chart computation must calculate Total Amount matching manual mathematical verification to 2 decimal places.", bold_prefix="4. Rate Calculation Precision: ")
    add_bullet(doc, "Thermal receipt must print in < 2 seconds following analysis completion, rendering clear text, numbers, and scannable QR code.", bold_prefix="5. Billing Receipt Speed & Quality: ")
    add_bullet(doc, "Simulating cellular and Ethernet disconnection during active pouring: gateway must record 1,000 transactions to local MicroSD card without error and sync 100% of records to cloud within 60 seconds of network restoration.", bold_prefix="6. Store-and-Forward Recovery: ")
    add_bullet(doc, "Simulated mains AC power disconnection: internal battery management must maintain uninterrupted operation for minimum 4 hours.", bold_prefix="7. Power Failover & UPS Duration: ")

    add_heading_2(doc, "8.2 Site Acceptance Testing (SAT) & Field Trial Criteria")
    add_bullet(doc, "Seamless deployment at a live Village Dairy Cooperative Society (VDCS) running live morning and evening collection shifts.", bold_prefix="1. In-Situ Society Deployment: ")
    add_bullet(doc, "Farmers receive printed receipts instantly upon pouring; farmer mobile app receives push notification within < 5 seconds of transaction completion.", bold_prefix="2. Real-Time Telemetry & App Sync: ")
    add_bullet(doc, "Shift summary generated at shift close matches physical milk can volume and average fat/SNF samples verified by chilling center lab.", bold_prefix="3. Reconciliation Accuracy: ")

    # ------------------ 9. CLIENT OBLIGATIONS & DEPENDENCIES ------------------
    add_heading_1(doc, "9. Client Obligations, Dependencies & Assumptions")
    add_bullet(doc, "Client will supply sample units of the target Milk Fat Analyzer, Weighing Scale, and Thermal Billing Printer to Hbeonlabs laboratory within 10 days of project kickoff for protocol parsing and driver development.", bold_prefix="1. Hardware Samples & Protocol Documentation: ")
    add_bullet(doc, "Client will provide active 4G SIM cards (Airtel / Jio / Vi) with active data plans for lab testing and field pilots.", bold_prefix="2. Cellular Connectivity & SIM Cards: ")
    add_bullet(doc, "Client will provide sample rate charts (Fat vs SNF matrices, formula definitions, cow vs buffalo pricing) and receipt ticket branding/formatting requirements.", bold_prefix="3. Rate Chart & Receipt Specifications: ")
    add_bullet(doc, "Client will coordinate access to a designated Village Milk Collection Center (VDCS) for conducting the 14-day field pilot trial.", bold_prefix="4. Field Trial Site Coordination: ")
    add_bullet(doc, "Client will maintain Apple Developer Program and Google Play Developer accounts for publishing the mobile applications.", bold_prefix="5. App Store Developer Accounts: ")

    # ------------------ 10. CHANGE MANAGEMENT ------------------
    add_heading_1(doc, "10. Change Management Procedure")
    add_body_p(doc,
        "Any change to project scope, hardware interfaces, printer formats, cloud features, or timelines will follow the standard Change Control Procedure:"
    )
    add_bullet(doc, "Written submission of Change Request Form (CRF) detailing proposed modifications.", bold_prefix="1. Change Request Submission: ")
    add_bullet(doc, "Hbeonlabs assesses engineering impact on cost, component lead times, and project delivery schedule within 5 business days.", bold_prefix="2. Impact Evaluation: ")
    add_bullet(doc, "Formal execution of a signed Change Order prior to incorporating changes into the development branch.", bold_prefix="3. Mutual Authorization: ")

    # ------------------ 11. INTELLECTUAL PROPERTY & CONFIDENTIALITY ------------------
    add_heading_1(doc, "11. Intellectual Property Rights & Confidentiality")
    add_heading_2(doc, "11.1 Intellectual Property (IP) Ownership")
    add_bullet(doc, "All project-specific deliverables developed exclusively for the Client under this SOW—including customized application firmware, cloud portal source code, mobile app source code, custom hardware PCB designs, and user documentation—shall become the Client's exclusive property upon full financial settlement.", bold_prefix="Custom Deliverables: ")
    add_bullet(doc, "Hbeonlabs retains ownership of its foundational background IP, core RTOS drivers, bootloaders, and reusable hardware building blocks. Hbeonlabs grants the Client a perpetual, royalty-free, non-exclusive license to use, deploy, and modify such background IP in connection with the supplied IoT Gateways.", bold_prefix="Background IP: ")

    add_heading_2(doc, "11.2 Confidentiality & Non-Disclosure")
    add_body_p(doc,
        "Both parties agree to treat all hardware designs, firmware source code, rate chart algorithms, commercial terms, and farmer database records "
        "as strictly confidential, maintaining non-disclosure obligations for five (5) years following agreement execution."
    )

    # ------------------ 12. WARRANTY & SLA ------------------
    add_heading_1(doc, "12. Warranty, Technical Support & Maintenance (SLA)")
    add_bullet(doc, "All hardware gateway units supplied under this contract include a comprehensive twelve (12) month warranty covering manufacturing defects, electronic component failures, and firmware bug fixes.", bold_prefix="1. Standard Hardware Warranty: ")
    add_bullet(doc, "Critical software/firmware defects causing total system halt, data corruption, or rate calculation errors will be acknowledged within 4 hours, with engineering hotfixes deployed within 24 to 48 hours.", bold_prefix="2. Critical SLA Response: ")
    add_bullet(doc, "Non-critical bug fixes and minor UI enhancements will be delivered in scheduled monthly updates.", bold_prefix="3. Non-Critical Maintenance: ")
    add_bullet(doc, "Following warranty expiration, the Client may opt for an Annual Maintenance Contract (AMC) covering cloud server maintenance, OTA firmware updates, mobile app OS compatibility updates, and field hardware repairs.", bold_prefix="4. Post-Warranty AMC: ")

    # ------------------ 13. SIGN-OFF BLOCK ------------------
    add_heading_1(doc, "13. Authorization & Execution Sign-Off")
    add_body_p(doc,
        "By signing below, the authorized representatives of the Client and Hbeonlabs Technologies Pvt. Ltd. agree to the complete scope of work, "
        "technical specifications, deliverables, milestone schedules, and contractual terms set forth in this Statement of Work (SOW)."
    )

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    sig_table = doc.add_table(rows=6, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_widths = [Inches(3.5), Inches(3.5)]

    sig_data = [
        ["For Dial ERP / Technology Partner:", "For Hbeonlabs Technologies Pvt. Ltd.:"],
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

    out_primary = "Statement_of_Work_Smart_Dairy_Milk_Collection_IoT_System.docx"
    out_st7920 = "Statement_of_Work_Smart_Dairy_Milk_Collection_IoT_System_ST7920.docx"
    out_v2 = "Statement_of_Work_Smart_Dairy_Milk_Collection_IoT_System_v2.docx"
    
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
    build_dairy_sow_doc()
