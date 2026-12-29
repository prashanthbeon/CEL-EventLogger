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

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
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
    set_cell_margins(cell, top=120, bottom=120, left=200, right=160)
    
    # Left border only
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

def format_run(run, font_name="Calibri", size_pt=10.5, bold=False, italic=False, color_rgb=(30, 41, 59)):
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
    format_run(r, font_name="Calibri", size_pt=15, bold=True, color_rgb=(15, 41, 66))
    return h

def add_heading_2(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(12)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=12.5, bold=True, color_rgb=(2, 132, 199))
    return h

def add_heading_3(doc, text):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(8)
    h.paragraph_format.space_after = Pt(2)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    format_run(r, font_name="Calibri", size_pt=11, bold=True, color_rgb=(51, 65, 85))
    return h

def add_body_p(doc, text="", space_after=6, bold=False, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if text:
        r = p.add_run(text)
        format_run(r, font_name="Calibri", size_pt=10.5, bold=bold, italic=italic)
    return p

def add_bullet(doc, text, bold_prefix="", space_after=3):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r1 = p.add_run(bold_prefix)
        format_run(r1, font_name="Calibri", size_pt=10.5, bold=True, color_rgb=(15, 41, 66))
    r2 = p.add_run(text)
    format_run(r2, font_name="Calibri", size_pt=10.5, color_rgb=(30, 41, 59))
    return p

def main():
    doc = Document()
    
    # Page setup - 0.9 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    # ------------------ COVER HEADER ------------------
    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(0)
    p_pre.paragraph_format.space_after = Pt(2)
    r_pre = p_pre.add_run("TECHNICAL & PROJECT PROPOSAL")
    format_run(r_pre, font_name="Calibri", size_pt=20, bold=True, color_rgb=(15, 41, 66))

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("Design & Development of Ethernet, Quectel L89 GNSS & SD-Card Enabled Data Logger for SSBPAC Systems")
    format_run(r_sub, font_name="Calibri", size_pt=12.5, bold=True, color_rgb=(2, 132, 199))

    # Meta Table
    meta_tbl = doc.add_table(rows=3, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Prepared For:", "Central Electronics Limited (CEL)"),
        ("Prepared By:", "Hbeonlabs Technologies Pvt. Ltd."),
        ("Date / Revision:", "November 2026 | Revision 2.0 (Quectel L89 GNSS Enhanced)")
    ]
    for row_idx, (k, v) in enumerate(meta_data):
        c0 = meta_tbl.cell(row_idx, 0)
        c1 = meta_tbl.cell(row_idx, 1)
        c0.width = Inches(1.8)
        c1.width = Inches(4.8)
        set_cell_background(c0, "F8FAFC")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k)
        format_run(r0, font_name="Calibri", size_pt=10, bold=True, color_rgb=(51, 65, 85))
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(v)
        format_run(r1, font_name="Calibri", size_pt=10, color_rgb=(15, 23, 42))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # ------------------ 1. EXECUTIVE SUMMARY ------------------
    add_heading_1(doc, "1. Executive Summary")
    add_body_p(doc, 
        "This proposal outlines the technical scope, architectural design, functional specifications, and data "
        "management framework for an industrial-grade Data Logger Unit designed specifically for Solid State Block "
        "Proving by Axle Counter (SSBPAC / SSDPSC) systems used across Indian Railways."
    )
    add_body_p(doc,
        "The proposed Data Logger operates as a reliable, non-intrusive monitoring node that captures critical operational "
        "events (Power-On sequences, Relay state transitions, and diagnostic telemetry), synchronizes real-world time and "
        "geographic coordinates via an integrated high-precision Quectel L89 GNSS positioning engine, records high-density logs "
        "locally on secure encrypted media, syncs real-time telemetry over Ethernet, and allows single-button offline data "
        "extractions to USB Flash Drives."
    )
    add_body_p(doc,
        "In the finalized production hardware architecture, the system incorporates the Quectel L89 multi-constellation GNSS "
        "engine (supporting GPS, NavIC/IRNSS, and GLONASS). The Quectel L89 module performs dual mission-critical roles: (1) capturing "
        "and logging accurate Rail Coach geographic coordinates (Latitude, Longitude, Altitude, Transit Speed), and (2) synchronizing "
        "the onboard DS3231 RTC clock. This synchronization routine executes immediately upon Rail Coach cold/warm power-on, and "
        "automatically repeats at scheduled intervals of every 4 to 6 hours to eliminate any temporal drift and maintain precise "
        "spatial-temporal audit trails across extended journeys."
    )

    # ------------------ 2. SYSTEM ARCHITECTURE ------------------
    add_heading_1(doc, "2. System Architecture & High-Level Specifications")
    add_body_p(doc,
        "The Hbeonlabs Data Logger serves as an autonomous acquisition and edge telemetry gateway. It interfaces seamlessly with "
        "the SSBPAC Block Instrument over isolated RS232 serial channels and digital relay contact monitors, while simultaneously "
        "interfacing with the Quectel L89 GNSS positioning engine, high-capacity MicroSD flash storage, 10/100M Ethernet, and "
        "a front-panel USB Host port."
    )

    add_heading_2(doc, "2.1 System Architecture & Hardware Interconnect Block Diagram")
    
    img_arch = r"images\ssbpac_data_logger_architecture_l89.jpg"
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
        r_cap = p_cap.add_run("Figure 1: SSBPAC & Railway Coach Data Logger - System Architecture & Hardware Interconnect (with Quectel L89 GNSS)")
        format_run(r_cap, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_2(doc, "2.2 Key Technical Parameters & Hardware Subsystems")

    params = [
        ("Operating Input Voltage", "24V DC input (powered by Railway Grade Isolated SMPS with surge, reverse polarity, and brown-out protection)."),
        ("Serial Host Interface", "RS232 via DB9 Female Connector (Default: 1200 Baud, 8 Data Bits, 1 Stop Bit, No Parity) optically isolated to protect against railway traction surges."),
        ("GNSS / GPS Engine", "Quectel L89 High-Performance GNSS Positioning & Timing Module (Dual-band / Multi-constellation supporting GPS, NavIC / IRNSS, GLONASS, Galileo, and BDS). Communicates via dedicated UART interface (NMEA 0183 protocol) + hardware Pulse-Per-Second (PPS) output pin."),
        ("Coach Location & Time Sync Routine", "Initial sync executed instantly upon Rail Coach Power-On (cold/warm satellite fix); recurring automated re-synchronization executed at repeated intervals of every 4 to 6 hours for continuous RTC drift compensation and coach geolocation tagging."),
        ("Local Storage Capacity", "High-retention MicroSD Card slot supporting 16GB / 32GB / 64GB formatted to industrial FAT32/exFAT. Capable of maintaining 100,000+ continuous event records with GPS tags."),
        ("Remote Network Interface", "10/100 Mbps RJ45 Ethernet port supporting TCP Sockets, HTTP POST, or lightweight MQTT for real-time telemetry streaming to the Central Railway Cloud / Divisional Server."),
        ("Hardware Timekeeping", "Dual-tier redundancy: Primary sync via Quectel L89 GNSS PPS; secondary holdover via Maxim DS3231 high-accuracy temperature-compensated RTC with coin-cell battery backup."),
        ("Offline Backup Protocol", "Single-touch front-panel push button triggering automated data extraction from SD card to USB Pen Drive with dual-state dynamic LED telemetry."),
        ("Failsafe Watchdog & Supervision", "Dedicated external hardware Watchdog Timer (WDT) IC strobed continuously by timer interrupt heartbeat; forces immediate automatic reset upon software stall.")
    ]

    for title, desc in params:
        add_bullet(doc, desc, bold_prefix=f"{title}: ")

    add_callout(doc, 
        "The Quectel L89 GNSS module ensures that every event logged from the SSBPAC Block Instrument is tagged with authoritative, "
        "satellite-verified time and exact geographical coordinates (Latitude/Longitude). Even across long-distance railway journeys "
        "where coaches undergo shunting or power cuts, the dual-tier Quectel L89 + DS3231 RTC topology guarantees zero timestamp drift.",
        bold_prefix="Integrated Geolocation & Precision Timing: "
    )

    # ------------------ 3. TELEMETRY PROTOCOL ------------------
    add_heading_1(doc, "3. Telemetry Protocol & Data Packet Specifications")
    add_body_p(doc,
        "The SSBPAC telemetry interface outputs ASCII-encoded telemetry strings over the serial stream during system startup "
        "(Failsafe mode) and standard operational cycles."
    )

    add_heading_2(doc, "3.1 Raw Data Packet Structures")
    add_heading_3(doc, "A. System Initialization & Failsafe Sequence (Power-On / Boot)")
    add_body_p(doc, "When the SSBPAC boots up or operates in Failsafe mode, it emits three sequential packets (S, T, and D packets):")
    add_bullet(doc, "%S24:01:01:00:00:000004000600060007AAAAA$", bold_prefix="S Packet (Status/System Packet): ")
    add_bullet(doc, "%T24:01:01:00:00:00I11D$", bold_prefix="T Packet (Time/Diagnostic Packet): ")
    add_bullet(doc, "%D24:01:01:00:00:000000$", bold_prefix="D Packet (Data/Diagnostic Packet): ")

    add_heading_3(doc, "B. Normal Operation Sequence (Relay State Changes)")
    add_body_p(doc, "During normal system state monitoring, continuous operational telemetry consists of periodic T and D packets:")
    add_bullet(doc, "%T24:01:01:00:00:00I11D$", bold_prefix="T Packet (Diagnostic Heartbeat): ")
    add_bullet(doc, "%D24:01:01:00:00:0099513DCUCD$", bold_prefix="D Packet (Relay State Event): ")

    add_heading_2(doc, "3.2 Quectel L89 GNSS Location & Time Synchronization Protocol")
    add_body_p(doc,
        "The Quectel L89 GNSS module operates over an independent UART channel at 9600 baud, continuously streaming standard NMEA 0183 "
        "sentences ($GNRMC, $GNGGA). The microcontroller parser captures and processes these frames according to the following operational rules:"
    )
    add_bullet(doc, "Immediately upon system boot, the Quectel L89 engine initiates satellite acquisition. Once 3D fix is established, the MCU extracts UTC Date, UTC Time, Latitude, Longitude, Altitude, and Ground Speed. The onboard DS3231 RTC is calibrated to sub-second accuracy, and an initial 'COACH_POWER_ON' geolocation anchor is written to local storage.", bold_prefix="1. Power-On Acquisition & Baseline Geotagging: ")
    add_bullet(doc, "A software timer tracks elapsed running time. Every 4 to 6 hours, the MCU triggers a scheduled GNSS synchronization cycle. It verifies fix quality, acquires updated coach coordinates, and re-synchronizes the DS3231 RTC to compensate for any microsecond oscillator drift.", bold_prefix="2. Recurring 4–6 Hour Synchronization Cycle: ")
    add_bullet(doc, "If the coach enters a tunnel or covered station shed during the scheduled sync window, the system retains the previous valid location and relies on the ultra-precise DS3231 RTC, retrying GNSS lock every 15 minutes until valid ephemeris data is re-acquired.", bold_prefix="3. Signal Holdover & Failsafe Continuity: ")

    add_heading_2(doc, "3.3 Recommendation & Technical Justification: Retaining vs. Removing % and $ Framing")
    add_body_p(doc,
        "A critical architectural requirement is determining whether the serial framing delimiters ('%' as Start-of-Frame and '$' as "
        "End-of-Frame) should be preserved or stripped across the data lifecycle."
    )
    
    add_bullet(doc, "Serial Receiving / Parsing Layer (UART Buffer): KEEP '%' and '$' in memory during serial parsing.", bold_prefix="Recommendation 1: ")
    add_bullet(doc, "SD Card Storage, USB Export & Cloud Telemetry (CSV / JSON / Database): STRIP / REMOVE '%' and '$'.", bold_prefix="Recommendation 2: ")

    img_pipe = r"images\ssbpac_telemetry_pipeline.jpg"
    if os.path.exists(img_pipe):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(6)
        p_img2.paragraph_format.space_after = Pt(4)
        run_img2 = p_img2.add_run()
        run_img2.add_picture(img_pipe, width=Inches(6.4))
        
        p_cap2 = doc.add_paragraph()
        p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap2.paragraph_format.space_after = Pt(10)
        r_cap2 = p_cap2.add_run("Figure 2: SSBPAC Telemetry Processing Pipeline & Data Framing Flow (Retain in Buffer, Strip in Storage)")
        format_run(r_cap2, font_name="Calibri", size_pt=9.5, italic=True, color_rgb=(100, 116, 139))

    add_heading_3(doc, "Detailed Justification:")
    add_bullet(doc, "Stream Synchronization: Serial communication (RS232) is an unclocked, byte-oriented stream. Without explicit Start-of-Frame ('%') and End-of-Frame ('$') markers, noise or partial packet loss would cause the microcontroller buffer to misalign data fields. The '%' character instructs the parser to clear the rx-buffer and begin payload assembly, while '$' signals the end of transmission before validation.", bold_prefix="1. Why keep '%' and '$' during Transmission & Reception? ")
    add_bullet(doc, "Database & CSV Sanitization: Retaining framing symbols inside structured database columns or CSV logs requires additional escaping logic and breaks automated standard analytical scripts (e.g., Python Pandas, Excel, SQL queries). Removing structural symbols also reduces file size overhead over long-term logging (100,000+ records) and presents clean operational records (Timestamp, Latitude, Longitude, Packet Type, Event Data).", bold_prefix="2. Why strip '%' and '$' before writing to SD Card / Cloud? ")

    # ------------------ 4. FUNCTIONAL CAPABILITIES ------------------
    add_heading_1(doc, "4. Functional Capabilities & Requirements")
    
    add_heading_2(doc, "4.1 Event Monitoring & Location Tagging")
    add_body_p(doc, "The system actively tracks and logs three distinct categories of events:")
    add_bullet(doc, "Triggered instantly upon cold/warm boot up of the SSBPAC device; generates a 3-packet initialization handshake payload bound to the initial Quectel L89 GPS coordinate lock.", bold_prefix="1. Power-On Events: ")
    add_bullet(doc, "Real-time logging of Relay ON/OFF transitions monitoring block section availability with sub-second RTC timestamping.", bold_prefix="2. Relay State Transitions: ")
    add_bullet(doc, "Periodic logging of Rail coach geographical coordinates (Latitude, Longitude) and RTC drift verification every 4 to 6 hours.", bold_prefix="3. Periodic GNSS Sync Events: ")

    add_heading_2(doc, "4.2 Data Backup & File System Structure")
    add_bullet(doc, "Formatted in standard industrial FAT32 / exFAT with structured hierarchical file generation.", bold_prefix="Storage Protocol: ")
    add_bullet(doc, "Daily file segmentation using system dates (YYYY-MM-DD.csv) for straightforward archiving.", bold_prefix="File Naming Convention: ")
    add_bullet(doc, "Time-ordered storage where the most recent event appears at the top of the generated CSV/Excel output for immediate diagnostic inspection.", bold_prefix="Record Formatting: ")
    add_bullet(doc, "System supports retention of minimum 100,000 active records with dynamic circular FIFO overwriting when storage thresholds are reached.", bold_prefix="Storage Capacity & Cap: ")
    add_bullet(doc, "To comply with stringent railway safety and data integrity policies, all .csv log files stored on the MicroSD card are automatically password-protected / encrypted (via AES archive containers or firmware security descriptors) to prevent unauthorized tampering if the physical card is removed offline.", bold_prefix="SD Card File Security (Password Protection): ")

    add_heading_2(doc, "4.3 One-Touch USB Data Transfer & Security")
    add_bullet(doc, "Inserting a standard USB flash drive and pressing the dedicated front-panel Data Transfer Button initiates automated high-speed log dumping from the MicroSD card to the USB drive.", bold_prefix="User Operation: ")
    add_bullet(doc, "Blinking LED indicates active data transfer in progress; Solid Green LED confirms transfer successfully completed.", bold_prefix="Visual LED Telemetry: ")
    add_bullet(doc, "Extracted files on the USB flash drive are organized chronologically and include the Coach Number, Panel ID, and GPS coordinates. Direct card deletion via the unit UI is disabled to ensure immutable regulatory safety compliance.", bold_prefix="Data Integrity & Security: ")

    add_heading_2(doc, "4.4 Desktop Configuration Tool")
    add_body_p(doc,
        "A standalone desktop GUI configuration utility will be provided to technician teams for unit initialization. "
        "Configurable parameters include: Station ID, Station Name, Rail Coach Number, Panel ID, Quectel L89 GPS Sync Interval (configurable: 4 to 6 hours), "
        "System Time / Manual RTC Sync, Local Device IP, Destination Server Host IP & Port, and Security Passcodes."
    )

    # ------------------ 5. REQUIREMENTS & CLARIFICATIONS ------------------
    add_heading_1(doc, "5. Requirements & Clarifications Required from CEL")
    add_body_p(doc,
        "To ensure seamlessly integrated firmware, hardware, and railway qualification, Central Electronics Limited (CEL) "
        "is requested to validate and finalize the following technical specifications:"
    )

    req_table = doc.add_table(rows=1, cols=4)
    req_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["#", "Item Parameter", "Details / Hbeonlabs Proposal", "CEL Input / Approval Required"]
    col_widths = [Inches(0.4), Inches(1.8), Inches(2.8), Inches(1.5)]
    
    hdr_cells = req_table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "0F2942")
        set_cell_margins(hdr_cells[i], top=80, bottom=80, left=100, right=100)
        p = hdr_cells[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(title)
        format_run(r, font_name="Calibri", size_pt=9.5, bold=True, color_rgb=(255, 255, 255))

    req_rows = [
        ("1", "Serial Interface Config", "DB9 RS232: 1200 Baud, 8 Data Bits, 1 Stop Bit, Parity: None", "[ ] Confirm / Modify"),
        ("2", "Configuration Parameters", "Station ID, Station Name, Coach Number, Panel ID, Device IP, Server Host/Port, Security Passcode", "[ ] Confirm Parameter List"),
        ("3", "Data Format & Columns", "Normalized CSV structure: Timestamp, Coach_No, Panel_ID, GPS_Latitude, GPS_Longitude, Event_Code, Relay_State, Checksum", "[ ] Provide Preferred Format"),
        ("4", "Transmission Protocol", "Raw TCP Sockets, HTTP POST, or MQTT over 10/100M Ethernet", "[ ] Specify Protocol Preference"),
        ("5", "Data Retention Policy", "Circular auto-overwrite of oldest records vs halt logging with alarm when SD threshold reached", "[ ] Specify Policy Choice"),
        ("6", "Log Delimiter", "Standard Comma (,) or Semicolon (;) for CSV files", "[ ] Confirm Preference"),
        ("7", "Quectel L89 GNSS Antenna", "Integrated internal active patch antenna vs external rooftop SMA/FAKRA active antenna for coach mounting", "[ ] Confirm Antenna Specification"),
        ("8", "GPS Sync Interval Policy", "Cold sync at Power-On + periodic sync at 4-hour or 6-hour interval (configurable in GUI)", "[ ] Confirm Sync Window"),
        ("9", "In-House Developed Tool", "CEL has developed a proprietary tool to extract/decode text logs; alignment required", "[ ] Please Demonstrate / Provide Sample")
    ]

    for row_idx, row_data in enumerate(req_rows):
        row = req_table.add_row()
        bg_col = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(text)
            format_run(r, font_name="Calibri", size_pt=9, bold=(col_idx == 0 or col_idx == 1), color_rgb=(15, 23, 42))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # ------------------ 6. ACTION PLAN & STATUS ------------------
    add_heading_1(doc, "6. Next Steps & Action Plan")
    add_bullet(doc, "Technical alignment on Section 5 parameters and Quectel L89 antenna specifications with the CEL engineering team.", bold_prefix="1. Parameter & Interface Sign-Off: ")
    add_bullet(doc, "Verification of DB9 RS232 optical isolation, 24V SMPS railway transient suppression, and Quectel L89 RF antenna routing.", bold_prefix="2. Hardware Schematic Sign-Off: ")
    add_bullet(doc, "Integration of Quectel L89 UART NMEA parser and PPS interrupt handler into the existing validated firmware base, alongside FAT32 SD logging, Ethernet stack, and Desktop GUI.", bold_prefix="3. Firmware Prototype Release: ")

    add_heading_1(doc, "7. Current Development & Deployment Status")
    add_body_p(doc,
        "Hbeonlabs Technologies has already deployed a fully functional prototype demonstration module at the office of "
        "Central Electronics Limited (CEL). The deployed module successfully logs all operational telemetry events, maintains rolling "
        "FAT32 storage, and allows seamless single-button USB Flash Drive data extraction. CEL engineering teams are currently "
        "utilizing this deployed unit to demonstrate capabilities to Indian Railways authorities."
    )
    add_body_p(doc,
        "The integration of the Quectel L89 GNSS engine directly builds upon this proven, validated firmware foundation, "
        "upgrading the solution to a world-class, location-aware black-box event logging platform."
    )

    out_path = r"Technical_Proposal_SSBPAC_Data_Logger_Quectel_L89.docx"
    doc.save(out_path)
    print(f"Document successfully created at: {os.path.abspath(out_path)}")

if __name__ == "__main__":
    main()

