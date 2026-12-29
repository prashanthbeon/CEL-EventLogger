import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

def create_dairy_diagram():
    os.makedirs("images", exist_ok=True)
    out_path = os.path.join("images", "smart_dairy_amcs_iot_architecture.png")
    
    fig, ax = plt.subplots(figsize=(16.8, 10.6), dpi=300)
    ax.set_xlim(0, 16.8)
    ax.set_ylim(0, 10.6)
    ax.axis('off')
    
    # Background Canvas
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')
    
    # =========================================================================
    # TITLE HEADER BLOCK (LARGE, PROFESSIONAL)
    # =========================================================================
    title_box = patches.FancyBboxPatch((0.5, 9.45), 15.8, 0.95, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#0F2942', edgecolor='#0284C7', linewidth=1.8)
    ax.add_patch(title_box)
    ax.text(8.4, 10.02, "SMART DAIRY IOT MILK COLLECTION SYSTEM (AMCS) - HARDWARE & DATA FLOW ARCHITECTURE", 
            ha='center', va='center', fontsize=13.5, fontweight='bold', color='white', fontfamily='sans-serif')
    ax.text(8.4, 9.65, "Multi-Port Serial (Fat Analyzer + Scale) | ST7920 Native 3-Wire SPI Serial Display | Thermal Printer | 4G LTE & Ethernet | Cloud & Mobile Apps", 
            ha='center', va='center', fontsize=9.6, color='#94A3B8', fontfamily='sans-serif')

    # Color Palette Definitions
    c_input_bg = '#EFF6FF'
    c_input_border = '#2563EB'
    c_ecu_bg = '#F0FDF4'
    c_ecu_border = '#16A34A'
    c_cloud_bg = '#F5F3FF'
    c_cloud_border = '#7C3AED'
    c_disp_bg = '#FFFBEB'
    c_disp_border = '#D97706'

    # =========================================================================
    # COLUMN 1: FIELD SENSORS & INPUT MACHINES (x: 0.6 to 3.8, width 3.2)
    # =========================================================================
    
    # Card 1A: Milk Fat Analyser
    box_fat = patches.FancyBboxPatch((0.6, 4.95), 3.2, 4.25, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor=c_input_bg, edgecolor=c_input_border, linewidth=1.6)
    ax.add_patch(box_fat)
    ax.text(2.2, 8.88, "Milk Fat Analyser", ha='center', va='center', fontsize=12, fontweight='bold', color='#1E40AF')
    ax.text(2.2, 8.56, "(Ultrasonic / Optical Sensor)", ha='center', va='center', fontsize=9.2, color='#64748B')
    fat_items = [
        "- Fat % Range: 3.0% - 12.0% (±0.06%)",
        "- SNF % Range: 8.0% - 10.5% (±0.10%)",
        "- Corrected Lactometer Reading (CLR)",
        "- Added Water % Detection (0 - 40%)",
        "- Milk Temperature & Protein %",
        "- Dedicated RS232 Serial (9600 Baud)",
        "- Continuous / Polled ASCII Protocol",
        "- Auto-Trigger on Sample Draw"
    ]
    for i, item in enumerate(fat_items):
        ax.text(0.8, 8.12 - (i * 0.38), item, ha='left', va='center', fontsize=8.8, color='#1E293B')

    # Card 1B: Electronic Weighing Scale
    box_scale = patches.FancyBboxPatch((0.6, 0.55), 3.2, 4.15, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor=c_input_bg, edgecolor=c_input_border, linewidth=1.6)
    ax.add_patch(box_scale)
    ax.text(2.2, 4.38, "Electronic Weighing Scale", ha='center', va='center', fontsize=12, fontweight='bold', color='#1E40AF')
    ax.text(2.2, 4.06, "(Precision Load Cell Platter)", ha='center', va='center', fontsize=9.2, color='#64748B')
    scale_items = [
        "- Net Milk Weight (0 - 150 kg / Litres)",
        "- High-Precision Strain Gauge Load Cell",
        "- Anti-Spill Stainless Steel Milk Can Platter",
        "- Dedicated RS232 Serial (2400/9600 Baud)",
        "- Anti-Tamper Debounce & Filter Logic",
        "- 'STABLE' Weight Qualifier Verification",
        "- Tare / Zero Key & Overload Stop",
        "- Manual Override with Passcode"
    ]
    for i, item in enumerate(scale_items):
        ax.text(0.8, 3.65 - (i * 0.38), item, ha='left', va='center', fontsize=8.8, color='#1E293B')

    # =========================================================================
    # COLUMN 2: SMART DAIRY IOT ECU GATEWAY (x: 4.8 to 10.4, width 5.6)
    # =========================================================================
    box_ecu = patches.FancyBboxPatch((4.8, 0.55), 5.6, 8.65, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor=c_ecu_bg, edgecolor=c_ecu_border, linewidth=2.2)
    ax.add_patch(box_ecu)
    ax.text(7.6, 8.90, "SMART DAIRY IOT ECU GATEWAY", ha='center', va='center', 
            fontsize=12.5, fontweight='bold', color='#065F46', fontfamily='sans-serif')
    ax.text(7.6, 8.58, "32-Bit ARM Cortex-M0+ Controller @ 48 MHz | Dedicated Hardware SERCOM Engines", ha='center', va='center', 
            fontsize=9.2, color='#047857')

    # 5 ECU Sub-blocks (Vertically stacked, width 5.2, spaced perfectly)
    ecu_subblocks = [
        ("Triple Opto-Isolated Hardware Serial Engine (SERCOM)", 
         "Port 1: RS232 Milk Fat Analyser Ingress (1.5 kV Galvanic Isolation)\n"
         "Port 2: RS232 Electronic Weighing Scale Ingress (1.5 kV Isolation)\n"
         "Port 3: RS232 / USB High-Speed ESC/POS Billing Printer Output", 
         7.00, 1.45),
        
        ("Dual Telemetry Transceivers & Real-Time MQTT Pipeline", 
         "Quectel 4G LTE Cat-1 GSM (2G Fallback) + 10/100M Ethernet RJ45\n"
         "Lightweight MQTT over TLS 1.3 Client with QoS-1 Delivery Guarantee\n"
         "Local 2.4 GHz Wi-Fi SoftAP / BLE for Direct Operator Tablet Pairing", 
         5.40, 1.45),
        
        ("Dynamic Rate Chart & Real-Time Payment Engine", 
         "Instant 2D Matrix Lookup: Fat% × SNF% × Dynamic Base Rate\n"
         "Computes Net Farmer Payable Amount in < 50ms with Zero Drift\n"
         "Automatic Daily Rate Chart Over-the-Air Synchronization & CRC Check", 
         3.80, 1.45),
        
        ("ST7920 Graphic Display GUI Driver (Native SPI Serial)", 
         "Native 3-Wire SPI Serial Master (CS, SID/MOSI, SCLK; PSB = GND)\n"
         "Consumes Only 3-4 MCU Pins (Saves 10 GPIOs vs 14-Pin KS0108 Parallel)\n"
         "Renders Live Farmer ID, Weight, Fat, SNF, Rate/L, Total ₹ & Signal Bars", 
         2.20, 1.45),
        
        ("Offline Store-and-Forward Database & Power UPS Subsystem", 
         "MicroSD / SPI Flash Circular Transaction Ledger (FAT32 / FatFs)\n"
         "Buffers 100,000+ Shift Records During Rural Grid/Telecom Outages\n"
         "Wide 12V/24V SMPS + Battery Charger (Integrated 4 to 6-Hour UPS Backup)", 
         0.68, 1.35)
    ]

    for title, desc, y_pos, height in ecu_subblocks:
        sub_box = patches.FancyBboxPatch((5.0, y_pos), 5.2, height, boxstyle="round,pad=0.06,rounding_size=0.08",
                                         facecolor='white', edgecolor='#86EFAC', linewidth=1.2)
        ax.add_patch(sub_box)
        ax.text(7.6, y_pos + height - 0.28, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#065F46')
        ax.text(7.6, y_pos + (height/2) - 0.16, desc, ha='center', va='center', fontsize=8.2, color='#334155', multialignment='center')

    # =========================================================================
    # COLUMN 3: OUTPUTS & TELEMETRY (x: 11.6 to 16.2, width 4.6)
    # Split cleanly into UPPER LEVEL (Cloud/Apps) and LOWER LEVEL (Station Peripherals)
    # =========================================================================

    # -------------------------------------------------------------------------
    # UPPER LEVEL: CENTRAL CLOUD PLATFORM & MOBILE ECOSYSTEM (y: 4.95 to 9.20)
    # -------------------------------------------------------------------------
    box_upper_zone = patches.FancyBboxPatch((11.6, 4.95), 4.6, 4.25, boxstyle="round,pad=0.1,rounding_size=0.15",
                                           facecolor=c_cloud_bg, edgecolor=c_cloud_border, linewidth=1.8)
    ax.add_patch(box_upper_zone)
    ax.text(13.9, 8.88, "CENTRAL DAIRY CLOUD & MOBILE ECOSYSTEM", ha='center', va='center', 
            fontsize=11.2, fontweight='bold', color='#5B21B6')
    ax.text(13.9, 8.56, "(Dial ERP Enterprise Platform & EMQX MQTT)", ha='center', va='center', 
            fontsize=8.8, color='#6D28D9')

    # Upper Left Card: Dairy Cloud Backend
    box_cloud = patches.FancyBboxPatch((11.75, 5.12), 2.15, 3.25, boxstyle="round,pad=0.06,rounding_size=0.08",
                                       facecolor='white', edgecolor='#C4B5FD', linewidth=1.2)
    ax.add_patch(box_cloud)
    ax.text(12.82, 8.08, "Cloud Backend", ha='center', va='center', fontsize=9.6, fontweight='bold', color='#6D28D9')
    ax.text(12.82, 7.82, "(Dial ERP Engine)", ha='center', va='center', fontsize=7.8, color='#64748B')
    cloud_items = [
        "- MQTT Broker (TLS)",
        "- TimescaleDB Ledger",
        "- Dynamic Rate Push",
        "- Shift Auto-Lock",
        "- Direct Bank (DBT)",
        "- Federation Dashboards",
        "- Fleet Health & FOTA"
    ]
    for i, item in enumerate(cloud_items):
        ax.text(11.90, 7.46 - (i * 0.33), item, ha='left', va='center', fontsize=7.8, color='#1E293B')

    # Upper Right Card: Mobile Apps & Portal
    box_apps = patches.FancyBboxPatch((14.05, 5.12), 2.05, 3.25, boxstyle="round,pad=0.06,rounding_size=0.08",
                                      facecolor='white', edgecolor='#F472B6', linewidth=1.2)
    ax.add_patch(box_apps)
    ax.text(15.07, 8.08, "Apps & Portal", ha='center', va='center', fontsize=9.6, fontweight='bold', color='#BE185D')
    ax.text(15.07, 7.82, "(Farmer & Society)", ha='center', va='center', fontsize=7.8, color='#64748B')
    app_items = [
        "- Farmer Mobile App",
        "- Instant Push & SMS",
        "- Digital Passbook",
        "- Quality (Fat/SNF)",
        "- Shift Reconciliation",
        "- Adulteration Alerts",
        "- Milk Dispatch Track"
    ]
    for i, item in enumerate(app_items):
        ax.text(14.18, 7.46 - (i * 0.33), item, ha='left', va='center', fontsize=7.8, color='#1E293B')

    # -------------------------------------------------------------------------
    # LOWER LEVEL: FRONT PANEL & LOCAL PERIPHERALS (y: 0.55 to 4.70)
    # Vertically stacked: ST7920 Display (Top Card) and Printer/Wi-Fi (Bottom Card)
    # -------------------------------------------------------------------------
    box_lower_zone = patches.FancyBboxPatch((11.6, 0.55), 4.6, 4.15, boxstyle="round,pad=0.1,rounding_size=0.15",
                                           facecolor=c_disp_bg, edgecolor=c_disp_border, linewidth=1.8)
    ax.add_patch(box_lower_zone)
    ax.text(13.9, 4.42, "LOCAL FRONT PANEL & STATION PERIPHERALS", ha='center', va='center', 
            fontsize=11.2, fontweight='bold', color='#92400E')

    # Lower Card 1: ST7920 128x64 Graphic LCD (PROMINENT!)
    box_disp = patches.FancyBboxPatch((11.75, 2.45), 4.3, 1.75, boxstyle="round,pad=0.06,rounding_size=0.08",
                                      facecolor='#FFFDF5', edgecolor='#D97706', linewidth=1.6)
    ax.add_patch(box_disp)
    ax.text(13.9, 3.98, "ST7920 128×64 Graphic LCD Display", 
            ha='center', va='center', fontsize=10.0, fontweight='bold', color='#B45309')
    ax.text(13.9, 3.70, "(Native 3-Wire SPI Serial Mode: PSB = GND)", 
            ha='center', va='center', fontsize=8.0, fontweight='bold', color='#D97706')
    
    disp_left_items = [
        "- Bus: CS, SID, SCLK (3 Pins)",
        "- Saves 10 GPIOs vs parallel",
        "- Member ID & Farmer Name",
        "- Net Weight & Stability Icon"
    ]
    disp_right_items = [
        "- Measured Fat% & SNF% Values",
        "- Rate/Litre & Total Amount (₹)",
        "- 4G Signal Bars & Cloud Sync",
        "- Hindi & English UI Fonts"
    ]
    for i, item in enumerate(disp_left_items):
        ax.text(11.90, 3.38 - (i * 0.28), item, ha='left', va='center', fontsize=8.0, color='#1E293B')
    for i, item in enumerate(disp_right_items):
        ax.text(14.05, 3.38 - (i * 0.28), item, ha='left', va='center', fontsize=8.0, color='#1E293B')

    # Lower Card 2: Billing Printer & Local Wi-Fi
    box_printer = patches.FancyBboxPatch((11.75, 0.72), 4.3, 1.55, boxstyle="round,pad=0.06,rounding_size=0.08",
                                         facecolor='white', edgecolor='#FCD34D', linewidth=1.2)
    ax.add_patch(box_printer)
    ax.text(13.9, 2.05, "ESC/POS Thermal Billing Printer & Wi-Fi SoftAP", 
            ha='center', va='center', fontsize=9.8, fontweight='bold', color='#B45309')
    
    prn_left_items = [
        "- Dedicated RS232 Port 3 / USB",
        "- Instant Farmer Milk Slip",
        "- Printed QR Code for Verification"
    ]
    prn_right_items = [
        "- Local Wi-Fi SoftAP / BLE Pairing",
        "- Direct Operator Tablet Control",
        "- Zero-Cloud Local Offline Mode"
    ]
    for i, item in enumerate(prn_left_items):
        ax.text(11.90, 1.68 - (i * 0.28), item, ha='left', va='center', fontsize=8.0, color='#1E293B')
    for i, item in enumerate(prn_right_items):
        ax.text(14.05, 1.68 - (i * 0.28), item, ha='left', va='center', fontsize=8.0, color='#1E293B')

    # =========================================================================
    # STRAIGHT, NON-CRISS-CROSSING ARROWS (100% CLEAR OPEN WHITESPACE CHANNELS)
    # =========================================================================
    arrow_blue = dict(arrowstyle="->", lw=2.4, color='#0284C7')
    arrow_purple = dict(arrowstyle="->", lw=2.4, color='#7C3AED')
    arrow_spi = dict(arrowstyle="->", lw=2.4, color='#D97706')
    arrow_amber = dict(arrowstyle="->", lw=2.2, color='#D97706')
    arrow_pink = dict(arrowstyle="->", lw=2.0, color='#DB2777')

    # 1. INPUT 1: Fat Analyser -> ECU Port 1 (Channel x: 3.90 to 4.70)
    ax.annotate("", xy=(4.70, 7.72), xytext=(3.90, 7.72), arrowprops=arrow_blue)
    ax.text(4.30, 7.92, "Port 1\nRS232", ha='center', va='bottom', fontsize=8.8, fontweight='bold', color='#0284C7')

    # 2. INPUT 2: Scale -> ECU Port 2 (Channel x: 3.90 to 4.70)
    ax.annotate("", xy=(4.70, 2.62), xytext=(3.90, 2.62), arrowprops=arrow_blue)
    ax.text(4.30, 2.82, "Port 2\nRS232", ha='center', va='bottom', fontsize=8.8, fontweight='bold', color='#0284C7')

    # 3. OUTPUT 1: ECU Telemetry -> Cloud Platform (Channel x: 10.50 to 11.50)
    ax.annotate("", xy=(11.50, 6.12), xytext=(10.50, 6.12), arrowprops=arrow_purple)
    ax.text(11.00, 6.32, "4G LTE / Eth\n(MQTT/TLS)", ha='center', va='bottom', fontsize=8.8, fontweight='bold', color='#7C3AED')

    # 4. CLOUD -> MOBILE APPS: Cloud Platform -> Apps (Channel x: 13.90 to 14.05)
    ax.annotate("", xy=(14.05, 6.75), xytext=(13.90, 6.75), arrowprops=arrow_pink)
    ax.text(13.98, 6.95, "Push/API", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color='#DB2777')

    # 5. OUTPUT 2: ECU GUI Driver -> ST7920 Graphic Display (Channel x: 10.50 to 11.50)
    ax.annotate("", xy=(11.50, 3.32), xytext=(10.50, 3.32), arrowprops=arrow_spi)
    ax.text(11.00, 3.52, "Native SPI\n(3-Wire)", ha='center', va='bottom', fontsize=8.8, fontweight='bold', color='#D97706')

    # 6. OUTPUT 3: ECU Port 3 & Wi-Fi -> Billing Printer & Wi-Fi (Channel x: 10.50 to 11.50)
    ax.annotate("", xy=(11.50, 1.45), xytext=(10.50, 1.45), arrowprops=arrow_amber)
    ax.text(11.00, 1.65, "Port 3 RS232\n& Wi-Fi SoftAP", ha='center', va='bottom', fontsize=8.4, fontweight='bold', color='#D97706')

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Dairy Architecture Diagram generated successfully at: {os.path.abspath(out_path)}")

if __name__ == "__main__":
    create_dairy_diagram()
