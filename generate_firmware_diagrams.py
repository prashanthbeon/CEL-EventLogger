import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

def create_firmware_block_diagram():
    os.makedirs("images", exist_ok=True)
    out_path = os.path.join("images", "firmware_complete_block_diagram.png")

    fig, ax = plt.subplots(figsize=(16.5, 10.2), dpi=300)
    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 10.2)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')

    # Header
    hdr = patches.FancyBboxPatch((0.5, 9.1), 15.5, 0.9, boxstyle="round,pad=0.1,rounding_size=0.15",
                                 facecolor='#0F2942', edgecolor='#0284C7', linewidth=1.8)
    ax.add_patch(hdr)
    ax.text(8.25, 9.66, "ATSAMD21 DATA LOGGER FIRMWARE - COMPLETE FUNCTIONAL BLOCK DIAGRAM",
            ha='center', va='center', fontsize=13.5, fontweight='bold', color='white')
    ax.text(8.25, 9.30, "MPLAB Harmony v3 Cooperative Architecture (main.c | tasks.c | app.c | log.h)",
            ha='center', va='center', fontsize=9.5, color='#94A3B8')

    # Column 1: Hardware Inputs & Interfaces (x: 0.5 to 4.1)
    c1_boxes = [
        ("SERCOM3 UART (Data Port)", "1200 / 9600 Baud RX Ring Buffer (512B)\nReceives %S..., %T..., %D...$ Frames\nAlso outputs debug printf() logs", 7.15, 1.65, '#EFF6FF', '#2563EB', '#1E3A8A'),
        ("SERCOM0 UART + PA04 Switch", "Config Mode Trigger: PA04 == 0 at Boot\n9600 Baud Config Commands (#1234567...)\nSets COACH (10B), PANEL (6B), DATE", 5.20, 1.65, '#EFF6FF', '#2563EB', '#1E3A8A'),
        ("SERCOM2 I2C (DS3231 RTC)", "Address 0x68 (SDA=PA08, SCL=PA09)\nReads HH:MM:SS DD-MM-20YY\nSupplies Timestamp for CSV & USB", 3.25, 1.65, '#EFF6FF', '#2563EB', '#1E3A8A'),
        ("NVMCTRL Internal Flash", "Non-Volatile Parameter Storage\n0x30D40: COACH_NUMBER (10 chars)\n0x31510: panel_id (6 chars)", 1.30, 1.65, '#EFF6FF', '#2563EB', '#1E3A8A'),
    ]
    for title, desc, y0, h, bg, brd, tc in c1_boxes:
        b = patches.FancyBboxPatch((0.5, y0), 3.6, h, boxstyle="round,pad=0.08,rounding_size=0.12",
                                   facecolor=bg, edgecolor=brd, linewidth=1.6)
        ax.add_patch(b)
        ax.text(2.3, y0 + h - 0.30, title, ha='center', va='center', fontsize=10.2, fontweight='bold', color=tc)
        ax.text(2.3, y0 + (h / 2) - 0.16, desc, ha='center', va='center', fontsize=8.3, color='#1E293B', multialignment='center')

    # Column 2: Firmware Core (x: 5.0 to 11.3)
    core = patches.FancyBboxPatch((5.0, 0.7), 6.3, 8.15, boxstyle="round,pad=0.1,rounding_size=0.15",
                                  facecolor='#F0FDF4', edgecolor='#16A34A', linewidth=2.2)
    ax.add_patch(core)
    ax.text(8.15, 8.58, "ATSAMD21 FIRMWARE CORE (main.c / tasks.c / app.c)",
            ha='center', va='center', fontsize=11.2, fontweight='bold', color='#065F46')

    core_blocks = [
        ("1. Boot Initialization & Mode Gate (main.c)",
         "SYS_Initialize() -> TCC0 WDT Timer -> I2C RTC -> NVMCTRL Read\nIf SWITCH_AH_PA04 == 0: Enters UART_Config_Ring_Buffer0() (noreturn)\nElse: Enters main while(true) loop calling SYS_Tasks() + ProcessUSARTbuffer()", 7.00, 1.30),
        ("2. UART Framing & Sanitization (ProcessUSARTbuffer)",
         "Reads SERCOM3 RX bytes -> Synchronizes on '%' (SOF) and '$' (EOF)\nStrips '%' and '$' -> Copies payload (max 255B) into uart_log_data_buffer\nSets uart_data_for_logging_available = true -> Calls ProcessLogBuffer()", 5.48, 1.30),
        ("3. SD Card CSV Logger (ProcessLogBuffer in app.c)",
         "Reads/Increments SERIAL_NUMBER.TXT (1 to 10,000 rolling)\nReads DS3231 RTC -> Formats 'S.NO,TIMESTAMP,PAYLOAD\\r\\n'\nAppends to /mnt/myDrive2/Dir1/sdlog.csv (or replaces existing S.NO via temp.csv)", 3.96, 1.30),
        ("4. Harmony Cooperative Scheduler (SYS_Tasks in tasks.c)",
         "Polls: SYS_FS_Tasks | DRV_SDSPI_Tasks | USB_HOST_Tasks | DRV_USBFSV1_Tasks | APP_Tasks\nAPP_SYSFSEventHandler filters USB_MOUNT_NAME (/mnt/myDrive1) for hot-plug\nManages SD Mount -> Write -> USB Mount -> Copy -> Close -> Idle -> Error Recovery", 2.44, 1.30),
        ("5. Reverse-Order USB Export & Supervision (COPY_FROM_SD_TO_USB + TCC0)",
         "Reads sdlog.csv backwards -> Writes Coach/Panel/Download Time + re-numbered rows\nCalls SYS_FS_FileSync() + FileClose() -> Sets filed_copied = 1\nTCC0 ISR strobes PB05 WDT | SYS_TIME drives PB09 LED (250ms / Solid ON / 80ms)", 0.92, 1.30),
    ]
    for title, desc, y0, h in core_blocks:
        sb = patches.FancyBboxPatch((5.2, y0), 5.9, h, boxstyle="round,pad=0.06,rounding_size=0.08",
                                    facecolor='white', edgecolor='#86EFAC', linewidth=1.3)
        ax.add_patch(sb)
        ax.text(8.15, y0 + h - 0.24, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#065F46')
        ax.text(8.15, y0 + (h / 2) - 0.14, desc, ha='center', va='center', fontsize=8.0, color='#334155', multialignment='center')

    # Column 3: Storage & Physical Outputs (x: 12.2 to 16.0)
    c3_boxes = [
        ("MicroSD Card (SDSPI)", "Mount: /mnt/myDrive2\n• Dir1/sdlog.csv (CSV Logs)\n• Dir1/SERIAL_NUMBER.TXT\n• Dir1/temp.csv (Row Replace)", 6.35, 2.20, '#F5F3FF', '#7C3AED', '#5B21B6'),
        ("USB Flash Drive (MSD Host)", "Mount: /mnt/myDrive1\n• usbdata.csv (Newest First)\n• Hot-Plug Auto-Detection\n• Auto-Reset on Unplug", 3.65, 2.20, '#F5F3FF', '#7C3AED', '#5B21B6'),
        ("Status LEDs & Hardware WDT", "• PB09 (Active-LOW Copy LED):\n  250ms Blink=Copying | ON=Success\n  80ms Fast Blink=Copy Failed\n• PB30 (LED1) | PB05 (Ext WDT)", 0.95, 2.20, '#FFFBEB', '#D97706', '#92400E'),
    ]
    for title, desc, y0, h, bg, brd, tc in c3_boxes:
        b = patches.FancyBboxPatch((12.2, y0), 3.8, h, boxstyle="round,pad=0.08,rounding_size=0.12",
                                   facecolor=bg, edgecolor=brd, linewidth=1.6)
        ax.add_patch(b)
        ax.text(14.1, y0 + h - 0.34, title, ha='center', va='center', fontsize=10.5, fontweight='bold', color=tc)
        ax.text(14.1, y0 + (h / 2) - 0.18, desc, ha='center', va='center', fontsize=8.6, color='#1E293B', multialignment='center')

    # Straight Horizontal Arrows (Zero Crossings)
    ar_b = dict(arrowstyle="->", lw=2.2, color='#2563EB')
    ar_p = dict(arrowstyle="->", lw=2.2, color='#7C3AED')
    ar_a = dict(arrowstyle="->", lw=2.2, color='#D97706')

    ax.annotate("", xy=(5.0, 7.95), xytext=(4.1, 7.95), arrowprops=ar_b)
    ax.text(4.55, 8.10, "UART RX", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#1E40AF')

    ax.annotate("", xy=(5.0, 6.00), xytext=(4.1, 6.00), arrowprops=ar_b)
    ax.text(4.55, 6.15, "Config", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#1E40AF')

    ax.annotate("", xy=(5.0, 4.05), xytext=(4.1, 4.05), arrowprops=ar_b)
    ax.text(4.55, 4.20, "I2C RTC", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#1E40AF')

    ax.annotate("", xy=(5.0, 2.10), xytext=(4.1, 2.10), arrowprops=ar_b)
    ax.text(4.55, 2.25, "Flash IDs", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#1E40AF')

    ax.annotate("", xy=(12.2, 7.45), xytext=(11.3, 7.45), arrowprops=ar_p)
    ax.text(11.75, 7.60, "SDSPI", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#6D28D9')

    ax.annotate("", xy=(12.2, 4.75), xytext=(11.3, 4.75), arrowprops=ar_p)
    ax.text(11.75, 4.90, "USB Host", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#6D28D9')

    ax.annotate("", xy=(12.2, 2.05), xytext=(11.3, 2.05), arrowprops=ar_a)
    ax.text(11.75, 2.20, "GPIO", ha='center', va='bottom', fontsize=8.0, fontweight='bold', color='#B45309')

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Block diagram saved: {out_path}")

def draw_actor(ax, cx, cy, label, color='#1E3A8A'):
    # Stick figure
    head = patches.Circle((cx, cy + 0.35), 0.16, facecolor='white', edgecolor=color, linewidth=2.0)
    ax.add_patch(head)
    ax.plot([cx, cx], [cy + 0.19, cy - 0.22], color=color, lw=2.0) # body
    ax.plot([cx - 0.22, cx + 0.22], [cy + 0.06, cy + 0.06], color=color, lw=2.0) # arms
    ax.plot([cx, cx - 0.18], [cy - 0.22, cy - 0.52], color=color, lw=2.0) # left leg
    ax.plot([cx, cx + 0.18], [cy - 0.22, cy - 0.52], color=color, lw=2.0) # right leg
    ax.text(cx, cy - 0.72, label, ha='center', va='top', fontsize=9.2, fontweight='bold', color=color, multialignment='center')

def draw_usecase(ax, cx, cy, w, h, label, bg='#FFFFFF', brd='#0284C7', tc='#0F2942'):
    el = patches.Ellipse((cx, cy), w, h, facecolor=bg, edgecolor=brd, linewidth=1.6)
    ax.add_patch(el)
    ax.text(cx, cy, label, ha='center', va='center', fontsize=8.8, fontweight='bold', color=tc, multialignment='center')

def create_use_case_diagram():
    os.makedirs("images", exist_ok=True)
    out_path = os.path.join("images", "firmware_use_case_diagram.png")

    fig, ax = plt.subplots(figsize=(16.0, 10.0), dpi=300)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 10.0)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')

    # Title Banner
    hdr = patches.FancyBboxPatch((0.5, 8.95), 15.0, 0.85, boxstyle="round,pad=0.1,rounding_size=0.15",
                                 facecolor='#0F2942', edgecolor='#0284C7', linewidth=1.8)
    ax.add_patch(hdr)
    ax.text(8.0, 9.48, "ATSAMD21 SD/USB DATA LOGGER - SYSTEM USE CASE DIAGRAM",
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(8.0, 9.14, "Actors, Operational Workflows, Configuration Mode, USB Data Extraction & Watchdog Supervision",
            ha='center', va='center', fontsize=9.5, color='#94A3B8')

    # System Boundary Box
    sys_box = patches.FancyBboxPatch((3.6, 0.6), 8.8, 8.05, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor='#FFFFFF', edgecolor='#334155', linewidth=2.0)
    ax.add_patch(sys_box)
    ax.text(8.0, 8.38, "SYSTEM BOUNDARY: ATSAMD21 DATA LOGGER FIRMWARE",
            ha='center', va='center', fontsize=11.5, fontweight='bold', color='#0F2942')

    # Left Actors
    draw_actor(ax, 1.5, 7.1, "SSBPAC / Serial\nData Source\n(SERCOM3)", '#1E40AF')
    draw_actor(ax, 1.5, 3.0, "Maintenance\nEngineer\n(PA04 + SERCOM0)", '#065F46')

    # Right Actors
    draw_actor(ax, 14.5, 7.1, "Field Operator\n(USB Pen Drive\n& PB09 LED)", '#5B21B6')
    draw_actor(ax, 14.5, 2.5, "External Hardware\nWatchdog & RTC\n(PB05 / DS3231)", '#92400E')

    # Use Cases - Left / Top (Data Logging)
    draw_usecase(ax, 6.0, 7.55, 3.6, 0.78, "Send %S, %T, %D Frames\nover SERCOM3 UART", '#EFF6FF', '#2563EB', '#1E3A8A')
    draw_usecase(ax, 6.0, 6.55, 3.6, 0.78, "Frame Sync ('%' & '$')\n& Strip Delimiters", '#EFF6FF', '#2563EB', '#1E3A8A')
    draw_usecase(ax, 6.0, 5.55, 3.6, 0.78, "Timestamp & Log CSV Row\nto Dir1/sdlog.csv (Rolling S.NO)", '#EFF6FF', '#2563EB', '#1E3A8A')

    # Use Cases - Left / Bottom (Configuration)
    draw_usecase(ax, 6.0, 4.15, 3.6, 0.78, "Enter Config Mode at Boot\n(Hold PA04 LOW)", '#F0FDF4', '#16A34A', '#065F46')
    draw_usecase(ax, 6.0, 3.15, 3.6, 0.78, "Set Coach (10B) & Panel (6B)\nin NVMCTRL Flash", '#F0FDF4', '#16A34A', '#065F46')
    draw_usecase(ax, 6.0, 2.15, 3.6, 0.78, "Update DS3231 RTC\nDate & Time via I2C", '#F0FDF4', '#16A34A', '#065F46')

    # Use Cases - Right / Top (USB Export)
    draw_usecase(ax, 10.3, 7.55, 3.6, 0.78, "Hot-Plug USB Flash Drive\n(At Boot or Runtime)", '#F5F3FF', '#7C3AED', '#5B21B6')
    draw_usecase(ax, 10.3, 6.45, 3.6, 0.85, "Export sdlog.csv to usbdata.csv\nin Reverse Order + Header", '#F5F3FF', '#7C3AED', '#5B21B6')
    draw_usecase(ax, 10.3, 5.30, 3.6, 0.85, "View PB09 LED Status\n(Blink / Solid ON / Fast Blink)", '#F5F3FF', '#7C3AED', '#5B21B6')
    draw_usecase(ax, 10.3, 4.20, 3.6, 0.75, "Unplug USB Drive\n(Auto-Reset for Next Copy)", '#F5F3FF', '#7C3AED', '#5B21B6')

    # Use Cases - Right / Bottom (System Reliability)
    draw_usecase(ax, 10.3, 2.75, 3.6, 0.78, "Periodic WDT Pulse Strobe\n(TCC0 ISR -> PB05)", '#FFFBEB', '#D97706', '#92400E')
    draw_usecase(ax, 10.3, 1.65, 3.6, 0.78, "Recover from USB Error &\nContinue SD Logging", '#FFFBEB', '#D97706', '#92400E')

    # Association Lines (clean, non-crossing)
    # SSBPAC -> Left Top UCs
    for y in [7.55, 6.55, 5.55]:
        ax.plot([2.0, 4.2], [7.1, y], color='#2563EB', lw=1.6)

    # Engineer -> Left Bottom UCs
    for y in [4.15, 3.15, 2.15]:
        ax.plot([2.0, 4.2], [3.0, y], color='#16A34A', lw=1.6)

    # Operator -> Right Top UCs
    for y in [7.55, 6.45, 5.30, 4.20]:
        ax.plot([14.0, 12.1], [7.1, y], color='#7C3AED', lw=1.6)

    # Watchdog/RTC -> Right Bottom UCs
    for y in [2.75, 1.65]:
        ax.plot([14.0, 12.1], [2.5, y], color='#D97706', lw=1.6)
    ax.plot([14.0, 7.8], [2.15, 2.15], color='#D97706', lw=1.2, ls='--')

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Use case diagram saved: {out_path}")

if __name__ == "__main__":
    create_firmware_block_diagram()
    create_use_case_diagram()
