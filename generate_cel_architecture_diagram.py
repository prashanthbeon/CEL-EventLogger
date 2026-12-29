import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

def create_cel_architecture_diagram():
    os.makedirs("images", exist_ok=True)
    out_path = os.path.join("images", "ssbpac_data_logger_architecture_st7920.png")
    
    fig, ax = plt.subplots(figsize=(15.5, 9.6), dpi=300)
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 9.6)
    ax.axis('off')
    
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')
    
    # Title Header Block
    title_box = patches.FancyBboxPatch((0.5, 8.6), 14.5, 0.85, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#0F2942', edgecolor='#0284C7', linewidth=1.5)
    ax.add_patch(title_box)
    ax.text(7.75, 9.12, "SSBPAC RAILWAY DATA LOGGER - SYSTEM HARDWARE ARCHITECTURE", 
            ha='center', va='center', fontsize=13, fontweight='bold', color='white', fontfamily='sans-serif')
    ax.text(7.75, 8.78, "Microchip ATSAMD21 MCU | Quectel L89 Multi-Constellation GNSS | ST7920 Native 3-Wire SPI Serial Display | MicroSD | Ethernet", 
            ha='center', va='center', fontsize=9, color='#94A3B8', fontfamily='sans-serif')

    # Palette
    c_rail_bg = '#EFF6FF'
    c_rail_border = '#2563EB'
    c_mcu_bg = '#F0FDF4'
    c_mcu_border = '#16A34A'
    c_disp_bg = '#FFFBEB'
    c_disp_border = '#D97706'
    c_periph_bg = '#F5F3FF'
    c_periph_border = '#7C3AED'
    c_pwr_bg = '#FEF2F2'
    c_pwr_border = '#DC2626'

    # 1. LEFT COLUMN: EXTERNAL RAILWAY & SENSING SUBSYSTEMS
    box_left = patches.FancyBboxPatch((0.5, 0.8), 3.6, 7.5, boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor=c_rail_bg, edgecolor=c_rail_border, linewidth=1.5)
    ax.add_patch(box_left)
    ax.text(2.3, 8.05, "RAILWAY FIELD INPUTS", ha='center', va='center', fontsize=11, fontweight='bold', color='#1E3A8A')

    # SSBPAC Block Instrument Box
    box_ssbpac = patches.FancyBboxPatch((0.7, 5.3), 3.2, 2.5, boxstyle="round,pad=0.08,rounding_size=0.1",
                                        facecolor='white', edgecolor='#60A5FA', linewidth=1.2)
    ax.add_patch(box_ssbpac)
    ax.text(2.3, 7.55, "SSBPAC Block Instrument", ha='center', va='center', fontsize=10, fontweight='bold', color='#1E40AF')
    ax.text(2.3, 7.25, "(Solid State Block Proving Axle Counter)", ha='center', va='center', fontsize=7.5, color='#64748B')
    ssbpac_items = [
        "- Diagnostic RS232 Serial (1200 Baud)",
        "- Packets: %S...$, %T...$, %D...$",
        "- Relay Status & Block Occupation",
        "- 2.5 kV Galvanic Optical Isolation",
        "- TVS Railway Surge Suppression"
    ]
    for i, item in enumerate(ssbpac_items):
        ax.text(0.9, 6.85 - (i * 0.32), item, ha='left', va='center', fontsize=7.8, color='#1E293B')

    # Quectel L89 GNSS Module Box
    box_gnss = patches.FancyBboxPatch((0.7, 2.7), 3.2, 2.4, boxstyle="round,pad=0.08,rounding_size=0.1",
                                      facecolor='white', edgecolor='#60A5FA', linewidth=1.2)
    ax.add_patch(box_gnss)
    ax.text(2.3, 4.85, "Quectel L89 GNSS Engine", ha='center', va='center', fontsize=10, fontweight='bold', color='#1E40AF')
    ax.text(2.3, 4.55, "(Dual-Band Multi-Constellation)", ha='center', va='center', fontsize=7.5, color='#64748B')
    gnss_items = [
        "- GPS L1 + NavIC (IRNSS) L5 + GLONASS",
        "- External Active Rooftop Antenna",
        "- UART NMEA Stream ($GNRMC, $GNGGA)",
        "- Hardware PPS Pin (±20ns UTC Edge)",
        "- Sync at Power-On & Every 4-6 Hours"
    ]
    for i, item in enumerate(gnss_items):
        ax.text(0.9, 4.15 - (i * 0.32), item, ha='left', va='center', fontsize=7.8, color='#1E293B')

    # Power Input Box
    box_pwr = patches.FancyBboxPatch((0.7, 0.95), 3.2, 1.55, boxstyle="round,pad=0.08,rounding_size=0.1",
                                     facecolor=c_pwr_bg, edgecolor=c_pwr_border, linewidth=1.2)
    ax.add_patch(box_pwr)
    ax.text(2.3, 2.25, "Railway 24V DC Power SMPS", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#991B1B')
    pwr_items = [
        "- Wide Range: 9V to 36V DC Input",
        "- Reverse Polarity & 2kV Surge Filter",
        "- Isolated Secondary Rails: 3.3V, 5V"
    ]
    for i, item in enumerate(pwr_items):
        ax.text(0.9, 1.85 - (i * 0.32), item, ha='left', va='center', fontsize=7.8, color='#1E293B')

    # 2. CENTER COLUMN: MICROCHIP ATSAMD21 CORE CONTROLLER
    box_mcu = patches.FancyBboxPatch((4.5, 0.8), 4.7, 7.5, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor=c_mcu_bg, edgecolor=c_mcu_border, linewidth=2.0)
    ax.add_patch(box_mcu)
    ax.text(6.85, 8.05, "CORE CONTROLLER (ECU GATEWAY)", ha='center', va='center', fontsize=11, fontweight='bold', color='#065F46')
    ax.text(6.85, 7.75, "Microchip ATSAMD21G18A (ARM Cortex-M0+ @ 48 MHz)", ha='center', va='center', fontsize=8.5, color='#047857')

    mcu_blocks = [
        ("Isolated RS232 UART Engine (SERCOM3)", "DMA-driven circular buffer\nSynchronizes on '%' SOF & '$' EOF delimiters\nStrips delimiters for clean database storage", 6.5, 1.0),
        ("ST7920 Graphic Display Driver (SPI)", "Native 3-Wire SPI Serial Master (CS, SID, SCLK)\nLow Pin Count (Saves 10 GPIOs vs parallel)\nRenders live relay status, GPS fix & USB export", 5.25, 1.0),
        ("Dual-Tier Timekeeping & Geotag Engine", "Quectel L89 PPS Interrupt (Sub-microsecond)\nDS3231 TCXO RTC Fallback Holdover (±2 ppm)\nAutomatic periodic calibration every 4-6 hours", 4.0, 1.0),
        ("Encrypted File Storage & USB Host (FatFs)", "SDSPI Driver writing daily encrypted CSVs\nUSB Mass Storage Host driver\nOne-Touch automated flash drive extraction", 2.75, 1.0),
        ("Ethernet Telemetry & Hardware Watchdog", "WIZnet W5500 SPI TCP/IP stack (MQTT/HTTP)\nDedicated External Watchdog IC (PB05 strobe)\nNon-volatile parameter Flash emulation", 1.5, 1.0)
    ]

    for title, desc, y_pos, height in mcu_blocks:
        sub_box = patches.FancyBboxPatch((4.7, y_pos), 4.3, height, boxstyle="round,pad=0.06,rounding_size=0.08",
                                         facecolor='white', edgecolor='#86EFAC', linewidth=1.0)
        ax.add_patch(sub_box)
        ax.text(6.85, y_pos + height - 0.22, title, ha='center', va='center', fontsize=8.5, fontweight='bold', color='#065F46')
        ax.text(6.85, y_pos + (height/2) - 0.15, desc, ha='center', va='center', fontsize=7.3, color='#334155', multialignment='center')

    # 3. RIGHT COLUMN: OPERATOR DISPLAY & PERIPHERALS
    box_right = patches.FancyBboxPatch((9.6, 0.8), 5.4, 7.5, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor=c_periph_bg, edgecolor=c_periph_border, linewidth=1.5)
    ax.add_patch(box_right)
    ax.text(12.3, 8.05, "OPERATOR DISPLAY & TELEMETRY OUTPUTS", ha='center', va='center', fontsize=11, fontweight='bold', color='#5B21B6')

    # ST7920 SERIAL DISPLAY BOX (PROMINENT!)
    box_disp = patches.FancyBboxPatch((9.8, 5.3), 5.0, 2.5, boxstyle="round,pad=0.08,rounding_size=0.1",
                                      facecolor=c_disp_bg, edgecolor=c_disp_border, linewidth=1.8)
    ax.add_patch(box_disp)
    ax.text(12.3, 7.55, "ST7920 128×64 Graphic LCD Display", ha='center', va='center', fontsize=10.5, fontweight='bold', color='#B45309')
    ax.text(12.3, 7.25, "(Native 3-Wire SPI Serial Mode: PSB = GND)", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#D97706')
    disp_items = [
        "- Serial Pins: CS (Chip Select), SID (MOSI), SCLK (Clock)",
        "- Uses only 3-4 MCU pins (Saves 10 GPIOs vs 14-pin parallel)",
        "- Live Status: Section Relay State (Clear / Occupied)",
        "- Geolocation Telemetry: Quectel L89 Lat/Long, Alt & 3D Fix",
        "- Timekeeping: Precision RTC Date/Time (HH:MM:SS)",
        "- System Telemetry: SD Card Logging & USB Dump Progress"
    ]
    for i, item in enumerate(disp_items):
        ax.text(10.0, 6.85 - (i * 0.28), item, ha='left', va='center', fontsize=7.5, color='#1E293B')

    # MicroSD & USB Host
    box_sd = patches.FancyBboxPatch((9.8, 3.1), 2.4, 2.0, boxstyle="round,pad=0.06,rounding_size=0.08",
                                    facecolor='white', edgecolor='#C4B5FD', linewidth=1.0)
    ax.add_patch(box_sd)
    ax.text(11.0, 4.85, "Local MicroSD Storage", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#6D28D9')
    sd_items = [
        "- 16GB / 32GB Industrial SD",
        "- FAT32 Daily CSV Logs",
        "- AES / Password Protected",
        "- 100,000+ Rolling Records",
        "- Circular FIFO Overwrite"
    ]
    for i, item in enumerate(sd_items):
        ax.text(10.0, 4.45 - (i * 0.28), item, ha='left', va='center', fontsize=7.2, color='#1E293B')

    box_usb = patches.FancyBboxPatch((12.4, 3.1), 2.4, 2.0, boxstyle="round,pad=0.06,rounding_size=0.08",
                                     facecolor='white', edgecolor='#C4B5FD', linewidth=1.0)
    ax.add_patch(box_usb)
    ax.text(13.6, 4.85, "One-Touch USB Dump", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#6D28D9')
    usb_items = [
        "- Front-Panel USB Type-A",
        "- Single-Button Push Dump",
        "- Dual-State Status LEDs",
        "- Dumps to USB Pen Drive",
        "- Reverse Chronological"
    ]
    for i, item in enumerate(usb_items):
        ax.text(12.6, 4.45 - (i * 0.28), item, ha='left', va='center', fontsize=7.2, color='#1E293B')

    # Ethernet Cloud & Watchdog/RTC
    box_eth = patches.FancyBboxPatch((9.8, 1.0), 2.4, 1.9, boxstyle="round,pad=0.06,rounding_size=0.08",
                                     facecolor='white', edgecolor='#C4B5FD', linewidth=1.0)
    ax.add_patch(box_eth)
    ax.text(11.0, 2.65, "10/100M Ethernet RJ45", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#6D28D9')
    eth_items = [
        "- W5500 Hardwired TCP/IP",
        "- TCP / HTTP POST / MQTT",
        "- Central Railway Cloud",
        "- Divisional Monitoring HQ"
    ]
    for i, item in enumerate(eth_items):
        ax.text(10.0, 2.25 - (i * 0.28), item, ha='left', va='center', fontsize=7.2, color='#1E293B')

    box_wdt = patches.FancyBboxPatch((12.4, 1.0), 2.4, 1.9, boxstyle="round,pad=0.06,rounding_size=0.08",
                                     facecolor='white', edgecolor='#C4B5FD', linewidth=1.0)
    ax.add_patch(box_wdt)
    ax.text(13.6, 2.65, "Timekeeping & Watchdog", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#6D28D9')
    wdt_items = [
        "- DS3231 TCXO RTC (I2C)",
        "- Battery Backup (CR2032)",
        "- Hardware Watchdog IC",
        "- Autonomous Hardware Reset"
    ]
    for i, item in enumerate(wdt_items):
        ax.text(12.6, 2.25 - (i * 0.28), item, ha='left', va='center', fontsize=7.2, color='#1E293B')

    # ARROWS & LABELS
    arrow_props = dict(arrowstyle="->", lw=1.8, color='#0284C7')
    
    # SSBPAC -> MCU
    ax.annotate("", xy=(4.5, 6.5), xytext=(3.9, 6.5), arrowprops=arrow_props)
    ax.text(4.2, 6.65, "RS232 (1200)", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#0284C7')

    # GNSS -> MCU (UART + PPS)
    ax.annotate("", xy=(4.5, 3.9), xytext=(3.9, 3.9), arrowprops=arrow_props)
    ax.text(4.2, 4.05, "UART + PPS", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#0284C7')

    # 24V SMPS -> MCU
    ax.annotate("", xy=(4.5, 1.7), xytext=(3.9, 1.7), arrowprops=dict(arrowstyle="->", lw=1.8, color='#DC2626'))
    ax.text(4.2, 1.85, "3.3V / 5V", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#DC2626')

    # MCU -> ST7920 SERIAL DISPLAY (PROMINENT ARROW!)
    arrow_disp = dict(arrowstyle="->", lw=2.2, color='#D97706')
    ax.annotate("", xy=(9.8, 6.55), xytext=(9.2, 6.55), arrowprops=arrow_disp)
    ax.text(9.5, 6.75, "Native 3-Wire SPI\n(CS, SID, SCLK)", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#D97706')

    # MCU -> SD Card
    ax.annotate("", xy=(9.8, 4.1), xytext=(9.2, 4.1), arrowprops=dict(arrowstyle="<->", lw=1.5, color='#7C3AED'))
    ax.text(9.5, 4.25, "SPI (SD)", ha='center', va='bottom', fontsize=7.2, color='#7C3AED')

    # MCU -> Ethernet
    ax.annotate("", xy=(9.8, 2.0), xytext=(9.2, 2.0), arrowprops=dict(arrowstyle="<->", lw=1.5, color='#7C3AED'))
    ax.text(9.5, 2.15, "SPI (W5500)", ha='center', va='bottom', fontsize=7.2, color='#7C3AED')

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"CEL Architecture Diagram generated at: {os.path.abspath(out_path)}")

if __name__ == "__main__":
    create_cel_architecture_diagram()
