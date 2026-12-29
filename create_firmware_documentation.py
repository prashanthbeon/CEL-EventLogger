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

def set_cell_margins(cell, top=75, bottom=75, left=110, right=110):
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

def format_run(run, font_name="Calibri", size_pt=10, bold=False, italic=False, color_rgb=(30, 41, 59)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    format_run(r, size_pt=14, bold=True, color_rgb=(15, 41, 66))
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    format_run(r, size_pt=11.5, bold=True, color_rgb=(2, 132, 199))
    return p

def add_body_p(doc, text, space_after=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    format_run(r, size_pt=10, color_rgb=(30, 41, 59))
    return p

def add_bullet(doc, text, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        format_run(rb, size_pt=10, bold=True, color_rgb=(15, 41, 66))
    rt = p.add_run(text)
    format_run(rt, size_pt=10, color_rgb=(30, 41, 59))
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
        format_run(rb, size_pt=9.5, bold=True, color_rgb=(15, 41, 66))
    rt = p.add_run(text)
    format_run(rt, size_pt=9.5, color_rgb=(30, 41, 59))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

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
        format_run(r, size_pt=9.5, bold=True, color_rgb=(255, 255, 255))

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
            format_run(r, size_pt=9.2, bold=(j == 0), color_rgb=(15, 41, 66) if j == 0 else (30, 41, 59))
    doc.add_paragraph().paragraph_format.space_after = Pt(3)

def build_firmware_doc():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.65)
        section.bottom_margin = Inches(0.65)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # Banner
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    bcell = banner.cell(0, 0)
    bcell.width = Inches(7.1)
    set_cell_background(bcell, "0F2942")
    set_cell_margins(bcell, top=150, bottom=150, left=180, right=180)
    bp1 = bcell.paragraphs[0]
    bp1.paragraph_format.space_after = Pt(3)
    br1 = bp1.add_run("ATSAMD21 SD / USB DATA LOGGER — FIRMWARE ARCHITECTURE & OPERATION GUIDE")
    format_run(br1, size_pt=16, bold=True, color_rgb=(255, 255, 255))
    bp2 = bcell.add_paragraph()
    bp2.paragraph_format.space_after = Pt(0)
    br2 = bp2.add_run("High-Level Functionality, Sub-Functionalities, Block Diagram, Use Case Diagram & Configuration Guide")
    format_run(br2, size_pt=10.5, italic=True, color_rgb=(186, 230, 253))

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # Metadata Table
    add_styled_table(
        doc,
        ["Parameter", "Specification"],
        [
            ["Target Microcontroller", "Microchip ATSAMD21 (ARM Cortex-M0+ @ 48 MHz)"],
            ["Software Framework", "MPLAB Harmony v3 (Cooperative Polled Architecture)"],
            ["Core Source Files", "firmware/src/main.c, firmware/src/app.c, firmware/src/log.h, tasks.c"],
            ["Storage & Export", "MicroSD Card (/mnt/myDrive2/Dir1/sdlog.csv) + USB Drive (/mnt/myDrive1/usbdata.csv)"],
            ["Serial Interfaces", "SERCOM3 (Data Logging RX/Debug) | SERCOM0 (Config @ 9600 Baud) | SERCOM2 (I2C RTC)"]
        ],
        [Inches(2.1), Inches(5.0)]
    )

    add_callout(
        doc,
        "This document describes the complete firmware operation of the ATSAMD21 Industrial Data Logger, covering "
        "startup initialization, %...$ serial frame capture, DS3231 RTC timestamping, MicroSD CSV storage, hot-plug "
        "USB reverse-order data export, PB09 status LED signaling, and PA04 push-button UART configuration mode.",
        bold_prefix="Document Scope: "
    )

    # 1. High-Level Functionality
    add_heading_1(doc, "1. High-Level System Functionality")
    add_bullet(doc, "Initializes clocks, GPIO, external hardware watchdog (TCC0 -> PB05), I2C DS3231 RTC, and internal Flash IDs (Coach & Panel). Checks PA04 once at boot to select either UART Configuration Mode or Normal Logging Mode.", bold_prefix="1. Boot & Mode Selection: ")
    add_bullet(doc, "Continuously monitors SERCOM3 (512-byte RX ring buffer) for '%' (SOF) and '$' (EOF) delimited ASCII packets (S, T, and D frames), strips delimiters, and flags valid packets for logging.", bold_prefix="2. Real-Time Serial Capture: ")
    add_bullet(doc, "Reads the DS3231 RTC timestamp and rolling serial counter (1 to 10,000), then appends structured CSV records into Dir1/sdlog.csv on the MicroSD card.", bold_prefix="3. Persistent SD Card Storage: ")
    add_bullet(doc, "Automatically detects a USB flash drive (at power-up or hot-plugged later), copies sdlog.csv in reverse chronological order (newest first) into usbdata.csv with Coach/Panel/Download headers, and reports status on LED PB09.", bold_prefix="4. Hot-Plug USB Export & LED Feedback: ")

    # 2. Block Diagram
    doc.add_page_break()
    add_heading_1(doc, "2. Complete Firmware Block Diagram")
    add_body_p(doc, "Figure 1 illustrates the hardware interfaces, cooperative Harmony v3 scheduler (tasks.c), application modules (main.c & app.c), and storage/LED outputs.")
    img_bd = r"images\firmware_complete_block_diagram.png"
    if os.path.exists(img_bd):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(img_bd, width=Inches(6.8))
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rc = pc.add_run("Figure 1: ATSAMD21 Data Logger Firmware — Complete Functional Block Diagram")
        format_run(rc, size_pt=9, italic=True, color_rgb=(100, 116, 139))

    # 3. Use Case Diagram
    add_heading_1(doc, "3. System Use Case Diagram")
    add_body_p(doc, "Figure 2 shows all external actors (Serial Data Source, Maintenance Engineer, Field Operator, External Watchdog/RTC) and their system interactions.")
    img_uc = r"images\firmware_use_case_diagram.png"
    if os.path.exists(img_uc):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(img_uc, width=Inches(6.8))
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rc = pc.add_run("Figure 2: ATSAMD21 SD/USB Data Logger — System Use Case Diagram")
        format_run(rc, size_pt=9, italic=True, color_rgb=(100, 116, 139))

    # 4. Detailed Sub-Functionalities
    doc.add_page_break()
    add_heading_1(doc, "4. Detailed Sub-Functionalities")

    add_heading_2(doc, "4.1 Boot Initialization, Watchdog & Non-Volatile Storage (main.c)")
    add_bullet(doc, "TCC0_Callback_InterruptHandler() pulses PB05 HIGH for 1 µs and clears it periodically to feed the external hardware watchdog timer.", bold_prefix="External Watchdog Supervision: ")
    add_bullet(doc, "SERCOM2 I2C communicates with the DS3231 RTC (0x68) to read BCD time/date (HH:MM:SS DD-MM-20YY).", bold_prefix="RTC Timekeeping: ")
    add_bullet(doc, "Flash_Read10CharString() (0x30D40) and Flash_Read6CharString() (0x31510) load the stored Coach Number and Panel ID at startup.", bold_prefix="Internal Flash Parameters (NVMCTRL): ")

    add_heading_2(doc, "4.2 Cooperative Task Scheduler (SYS_Tasks in tasks.c)")
    add_body_p(doc, "Inside the main while(true) loop, SYS_Tasks() polls five Harmony v3 subsystems sequentially alongside ProcessUSARTbuffer():")
    add_styled_table(
        doc,
        ["Task Function", "Subsystem / Role"],
        [
            ["SYS_FS_Tasks()", "Maintains FAT32 filesystem mounts, directory/file handles, and disk buffers"],
            ["DRV_SDSPI_Tasks()", "Drives low-level SPI communication with the MicroSD card"],
            ["USB_HOST_Tasks()", "Handles USB Mass Storage Device (MSD) enumeration and SCSI commands"],
            ["DRV_USBFSV1_Tasks()", "Manages the ATSAMD21 Full-Speed USB hardware controller"],
            ["APP_Tasks()", "Executes the application state machine (SD logging, USB export, LED control)"]
        ],
        [Inches(2.3), Inches(4.8)]
    )

    add_heading_2(doc, "4.3 Serial Framing & Packet Formats (ProcessUSARTbuffer in main.c)")
    add_body_p(doc, "SERCOM3 receives ASCII packets up to UART_BUFFER_SIZE - 1 (255 bytes). The parser synchronizes on '%' and '$', strips both delimiters, and stores the clean string in uart_log_data_buffer.")
    add_styled_table(
        doc,
        ["Frame Type", "Mode", "Example Raw UART Frame", "Raw / Stripped Size"],
        [
            ["S Packet", "Boot / Failsafe", "%S24:01:01:00:00:000004000600060007AAAAA$", "41 B / 39 B"],
            ["T Packet", "Heartbeat / Diag", "%T24:01:01:00:00:00I11D$", "24 B / 22 B"],
            ["D Packet", "Boot / Failsafe", "%D24:01:01:00:00:000000$", "24 B / 22 B"],
            ["D Packet", "Normal Relay Event", "%D24:01:01:00:00:0099513DCUCD$", "30 B / 28 B"]
        ],
        [Inches(1.0), Inches(1.4), Inches(3.3), Inches(1.4)]
    )

    add_heading_2(doc, "4.4 SD Card Logging & USB Hot-Plug Export (app.c)")
    add_bullet(doc, "Reads Dir1/SERIAL_NUMBER.TXT, increments S.NO (1–10,000 rolling), fetches DS3231 RTC timestamp, and writes 'S.NO,TIMESTAMP,PAYLOAD\\r\\n' into /mnt/myDrive2/Dir1/sdlog.csv (replacing wrapped rows via temp.csv).", bold_prefix="ProcessLogBuffer(): ")
    add_bullet(doc, "APP_SYSFSEventHandler() filters SYS_FS_EVENT_MOUNT and SYS_FS_EVENT_UNMOUNT strictly by USB_MOUNT_NAME (/mnt/myDrive1) so SD card mounts never falsely trigger USB export, and unplugging resets filed_copied = 0.", bold_prefix="Hot-Plug USB Detection: ")
    add_bullet(doc, "Reads sdlog.csv backwards line-by-line, writes COACH NUMBER, PANEL NUMBER, TIME OF DATA DOWNLOAD, and re-numbered rows (1..N, newest first) to /mnt/myDrive1/usbdata.csv, calls SYS_FS_FileSync(), and closes both files.", bold_prefix="COPY_FROM_SD_TO_USB(): ")

    # 5. LED Status
    add_heading_1(doc, "5. Status LED Indicators (PB09 & PB30)")
    add_body_p(doc, "PB09 uses Active-LOW polarity (PORT_PinClear = LED ON, PORT_PinSet = LED OFF) driven non-blockingly via SYS_TIME:")
    add_styled_table(
        doc,
        ["System State", "PB09 Behavior", "Timing / Pin State"],
        [
            ["Idle / USB Unplugged", "LED OFF", "Constant HIGH (PORT_PinSet)"],
            ["USB Inserted & Copy In Progress", "Normal Blink", "Toggles every 250 ms"],
            ["Data Copy Successful", "Glows Continuously ON", "Constant LOW (PORT_PinClear)"],
            ["Data Copy Failed / Error", "Fast Blink", "Toggles every 80 ms"]
        ],
        [Inches(2.4), Inches(2.2), Inches(2.5)]
    )

    # 6. Configuration Guide
    add_heading_1(doc, "6. Field Configuration Mode (PA04 Push Button & SERCOM0)")
    add_body_p(doc, "To configure Coach Number, Panel ID, or RTC Date/Time:")
    add_bullet(doc, "Hold the PA04 push button LOW (pressed to GND) while powering ON or resetting the board. Once 'UART Configuration Mode Started (RTC / COACH / PANEL)' prints on SERCOM0 (9600 baud), you may release the button — the MCU stays in config mode waiting for commands.", bold_prefix="Step 1 — Enter Config Mode: ")
    add_bullet(doc, "Send commands on SERCOM0 @ 9600 baud ending with actual <CR><LF> bytes (0x0D 0x0A / Enter key — do not type '<CR><LF>' as text):", bold_prefix="Step 2 — Send Commands: ")

    add_styled_table(
        doc,
        ["Setting", "Command Format (append 0x0D 0x0A)", "Expected SERCOM0 Reply"],
        [
            ["Coach Number (10 chars)", "#1234567COACH1234567890", "Coach Number updated: 1234567890"],
            ["Panel ID (6 chars)", "#1234567PANEL123456", "Panel ID updated: 123456"],
            ["RTC Date & Time", "#1234567DATE21-12-2026_13:10:00", "RTC updated: 21-12-2026_13:10:00"]
        ],
        [Inches(1.8), Inches(2.7), Inches(2.6)]
    )

    add_bullet(doc, "Ensure the PA04 button is released (HIGH) and power-cycle or reset the board to return to normal data logging mode.", bold_prefix="Step 3 — Exit Config Mode: ")

    out_path = "ATSAMD21_Data_Logger_Firmware_Documentation.docx"
    try:
        doc.save(out_path)
        print(f"Documentation saved: {os.path.abspath(out_path)}")
    except PermissionError:
        alt_path = "ATSAMD21_Data_Logger_Firmware_Documentation_v2.docx"
        doc.save(alt_path)
        print(f"Primary locked; saved: {os.path.abspath(alt_path)}")

if __name__ == "__main__":
    build_firmware_doc()
