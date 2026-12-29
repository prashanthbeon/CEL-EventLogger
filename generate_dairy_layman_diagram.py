import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

def create_layman_diagram():
    os.makedirs("images", exist_ok=True)
    out_path = os.path.join("images", "smart_dairy_layman_block_diagram.png")
    
    fig, ax = plt.subplots(figsize=(16.0, 9.6), dpi=300)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 9.6)
    ax.axis('off')
    
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')
    
    # Header Banner
    title_box = patches.FancyBboxPatch((0.5, 8.45), 15.0, 0.9, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#0F2942', edgecolor='#0284C7', linewidth=2.0)
    ax.add_patch(title_box)
    ax.text(8.0, 9.02, "HOW THE SMART DAIRY IOT SYSTEM WORKS", 
            ha='center', va='center', fontsize=16, fontweight='bold', color='white', fontfamily='sans-serif')
    ax.text(8.0, 8.65, "Automatic Milk Testing, Weighing, Instant Receipt Printing & Live Mobile App Updates", 
            ha='center', va='center', fontsize=10.5, color='#CBD5E1', fontfamily='sans-serif')

    # =========================================================================
    # COLUMN 1: DAIRY MACHINES (LEFT, x: 0.6 to 4.1)
    # =========================================================================
    # Milk Fat Analyser
    box_fat = patches.FancyBboxPatch((0.6, 4.7), 3.5, 3.4, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=2.0)
    ax.add_patch(box_fat)
    ax.text(2.35, 7.75, "1. Milk Fat Analyser", ha='center', va='center', fontsize=13, fontweight='bold', color='#1E3A8A')
    ax.text(2.35, 7.38, "(Tests Milk Quality)", ha='center', va='center', fontsize=10, color='#475569')
    fat_lines = [
        "• Checks Milk Fat %",
        "• Checks SNF % & Purity",
        "• Detects Added Water %",
        "• Sends readings automatically",
        "  to the Smart Box via cable"
    ]
    for i, line in enumerate(fat_lines):
        ax.text(0.85, 6.80 - (i * 0.44), line, ha='left', va='center', fontsize=10.2, color='#1E293B')

    # Weighing Scale (Optional)
    box_scale = patches.FancyBboxPatch((0.6, 0.7), 3.5, 3.5, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=2.0)
    ax.add_patch(box_scale)
    ax.text(2.35, 3.85, "2. Weighing Scale", ha='center', va='center', fontsize=13, fontweight='bold', color='#1E3A8A')
    ax.text(2.35, 3.48, "(Optional — Auto Weight)", ha='center', va='center', fontsize=10, color='#0284C7', fontweight='bold')
    scale_lines = [
        "• Measures exact Milk Weight",
        "  in kg / Litres automatically",
        "• Waits for weight to stabilize",
        "• Prevents manual typing errors",
        "• Works with or without scale"
    ]
    for i, line in enumerate(scale_lines):
        ax.text(0.85, 2.90 - (i * 0.44), line, ha='left', va='center', fontsize=10.2, color='#1E293B')

    # =========================================================================
    # COLUMN 2: SMART IOT CONTROLLER BOX (CENTER, x: 5.4 to 10.3)
    # =========================================================================
    box_ecu = patches.FancyBboxPatch((5.4, 0.7), 4.9, 7.4, boxstyle="round,pad=0.1,rounding_size=0.15",
                                     facecolor='#F0FDF4', edgecolor='#16A34A', linewidth=2.5)
    ax.add_patch(box_ecu)
    ax.text(7.85, 7.75, "3. Smart IoT Controller Box", ha='center', va='center', fontsize=13.5, fontweight='bold', color='#065F46')
    ax.text(7.85, 7.38, "(The Brain of Your Dairy Center)", ha='center', va='center', fontsize=10.2, color='#047857')

    ecu_cards = [
        ("Reads Both Machines Automatically",
         "Collects Fat %, SNF %, and Weight directly\nfrom the machine cables — no manual typing.", 5.75, 1.30),
        ("Calculates Farmer Payment (₹)",
         "Uses your dairy's latest Rate Chart to calculate\nthe exact Rate/Litre and Total Amount instantly.", 4.15, 1.30),
        ("Saves Data Safely Offline",
         "Stores thousands of records in internal memory.\nNothing is lost even if the Internet goes down!", 2.55, 1.30),
        ("Built-in Internet & Battery Backup",
         "Sends data via 4G SIM (GSM), Internet Cable,\nor Wi-Fi. Runs on battery during power cuts.", 0.95, 1.30)
    ]
    for title, desc, y0, h in ecu_cards:
        cbox = patches.FancyBboxPatch((5.65, y0), 4.4, h, boxstyle="round,pad=0.06,rounding_size=0.1",
                                      facecolor='white', edgecolor='#86EFAC', linewidth=1.4)
        ax.add_patch(cbox)
        ax.text(7.85, y0 + h - 0.30, title, ha='center', va='center', fontsize=10.8, fontweight='bold', color='#065F46')
        ax.text(7.85, y0 + (h / 2) - 0.18, desc, ha='center', va='center', fontsize=9.4, color='#334155', multialignment='center')

    # =========================================================================
    # COLUMN 3: OUTPUTS & RESULTS (RIGHT, x: 11.7 to 15.4)
    # =========================================================================
    # Top: Cloud & Mobile Apps
    box_cloud = patches.FancyBboxPatch((11.7, 5.55), 3.7, 2.55, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#F5F3FF', edgecolor='#7C3AED', linewidth=2.0)
    ax.add_patch(box_cloud)
    ax.text(13.55, 7.75, "4. Cloud & Mobile Apps", ha='center', va='center', fontsize=12.5, fontweight='bold', color='#5B21B6')
    ax.text(13.55, 7.40, "(Android & iOS + Web)", ha='center', va='center', fontsize=9.8, color='#6D28D9')
    cloud_lines = [
        "• Instant SMS / App alert to Farmer",
        "• Digital Passbook & Payment History",
        "• Live Daily Reports for Dairy Owner",
        "• Works via 4G SIM or Ethernet"
    ]
    for i, line in enumerate(cloud_lines):
        ax.text(11.90, 6.90 - (i * 0.35), line, ha='left', va='center', fontsize=9.6, color='#1E293B')

    # Middle: Front Display Screen
    box_disp = patches.FancyBboxPatch((11.7, 3.15), 3.7, 2.15, boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor='#FFFBEB', edgecolor='#D97706', linewidth=2.0)
    ax.add_patch(box_disp)
    ax.text(13.55, 4.98, "5. Front Display Screen", ha='center', va='center', fontsize=12.5, fontweight='bold', color='#B45309')
    ax.text(13.55, 4.65, "(Clear Live Screen on Box)", ha='center', va='center', fontsize=9.6, color='#D97706')
    disp_lines = [
        "• Shows Farmer ID & Weight",
        "• Shows Fat %, SNF % & Rate",
        "• Shows Total Amount (₹) clearly"
    ]
    for i, line in enumerate(disp_lines):
        ax.text(11.90, 4.18 - (i * 0.35), line, ha='left', va='center', fontsize=9.8, color='#1E293B')

    # Bottom: Billing Printer
    box_print = patches.FancyBboxPatch((11.7, 0.7), 3.7, 2.2, boxstyle="round,pad=0.1,rounding_size=0.15",
                                       facecolor='#FFFBEB', edgecolor='#D97706', linewidth=2.0)
    ax.add_patch(box_print)
    ax.text(13.55, 2.58, "6. Billing Receipt Printer", ha='center', va='center', fontsize=12.5, fontweight='bold', color='#B45309')
    ax.text(13.55, 2.25, "(Instant Paper Slip)", ha='center', va='center', fontsize=9.6, color='#D97706')
    print_lines = [
        "• Prints paper receipt immediately",
        "• Includes Farmer Name, Date, Time",
        "• Weight, Fat %, Rate & Total ₹"
    ]
    for i, line in enumerate(print_lines):
        ax.text(11.90, 1.78 - (i * 0.35), line, ha='left', va='center', fontsize=9.8, color='#1E293B')

    # =========================================================================
    # STRAIGHT HORIZONTAL ARROWS (ZERO CROSSINGS)
    # =========================================================================
    ar_blue = dict(arrowstyle="->", lw=2.8, color='#2563EB')
    ar_purple = dict(arrowstyle="->", lw=2.8, color='#7C3AED')
    ar_amber = dict(arrowstyle="->", lw=2.8, color='#D97706')

    # Fat Analyser -> Smart Box
    ax.annotate("", xy=(5.30, 6.40), xytext=(4.20, 6.40), arrowprops=ar_blue)
    ax.text(4.75, 6.62, "Data\nCable", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#1E40AF')

    # Scale -> Smart Box
    ax.annotate("", xy=(5.30, 2.45), xytext=(4.20, 2.45), arrowprops=ar_blue)
    ax.text(4.75, 2.67, "Data\nCable", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#1E40AF')

    # Smart Box -> Cloud & Mobile Apps
    ax.annotate("", xy=(11.60, 6.80), xytext=(10.40, 6.80), arrowprops=ar_purple)
    ax.text(11.00, 7.02, "4G / Wi-Fi /\nInternet", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#6D28D9')

    # Smart Box -> Front Display
    ax.annotate("", xy=(11.60, 4.22), xytext=(10.40, 4.22), arrowprops=ar_amber)
    ax.text(11.00, 4.44, "Display\nWire", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#B45309')

    # Smart Box -> Billing Printer
    ax.annotate("", xy=(11.60, 1.80), xytext=(10.40, 1.80), arrowprops=ar_amber)
    ax.text(11.00, 2.02, "Printer\nCable", ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#B45309')

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Layman Diagram generated at: {os.path.abspath(out_path)}")

if __name__ == "__main__":
    create_layman_diagram()
