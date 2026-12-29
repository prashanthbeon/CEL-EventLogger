$ErrorActionPreference = "Stop"

function Get-OleColor([int]$r, [int]$g, [int]$b) {
    return ($b * 65536) + ($g * 256) + $r
}

function Add-DiagramBox {
    param(
        $doc, $anchor,
        [double]$left, [double]$top, [double]$width, [double]$height,
        [int[]]$fillRgb, [int[]]$borderRgb, [double]$borderPt = 1.5,
        [string]$title, [int[]]$titleRgb, [double]$titleSize = 9.5,
        [string]$subtitle = "", [int[]]$subRgb = @(71, 85, 105), [double]$subSize = 8.0,
        [string]$body = "", [int[]]$bodyRgb = @(30, 41, 59), [double]$bodySize = 8.2,
        [int]$align = 1, # 1=Left, 2=Center
        [int]$vAnchor = 1 # 1=Top, 3=Middle
    )
    $shp = $doc.Shapes.AddShape(5, $left, $top, $width, $height, $anchor) # 5 = msoShapeRoundedRectangle
    $shp.RelativeHorizontalPosition = 0 # wdRelativeHorizontalPositionMargin
    $shp.RelativeVerticalPosition = 2   # wdRelativeVerticalPositionParagraph
    $shp.WrapFormat.Type = 3            # wdWrapNone
    $shp.Adjustments.Item(1) = 0.06

    $shp.Fill.Visible = -1
    $shp.Fill.ForeColor.RGB = Get-OleColor $fillRgb[0] $fillRgb[1] $fillRgb[2]
    $shp.Line.Visible = -1
    $shp.Line.ForeColor.RGB = Get-OleColor $borderRgb[0] $borderRgb[1] $borderRgb[2]
    $shp.Line.Weight = $borderPt

    $tf = $shp.TextFrame
    $tf.WordWrap = -1
    $tf.MarginLeft = 6
    $tf.MarginRight = 6
    $tf.MarginTop = 5
    $tf.MarginBottom = 4
    $tf.VerticalAnchor = $vAnchor

    $tr = $tf.TextRange
    $fullText = $title
    if ($subtitle -ne "") { $fullText += "`r" + $subtitle }
    if ($body -ne "") { $fullText += "`r" + $body }
    $tr.Text = $fullText
    $tr.Font.Name = "Calibri"

    # Format Title (Paragraph 1)
    $p1 = $tr.Paragraphs(1)
    $p1.Alignment = 2 # Center
    $p1.SpaceAfter = 1
    $p1.Range.Font.Size = $titleSize
    $p1.Range.Font.Bold = -1
    $p1.Range.Font.Color.RGB = Get-OleColor $titleRgb[0] $titleRgb[1] $titleRgb[2]

    $pIdx = 2
    if ($subtitle -ne "") {
        $ps = $tr.Paragraphs($pIdx)
        $ps.Alignment = 2 # Center
        $ps.SpaceAfter = 3
        $ps.Range.Font.Size = $subSize
        $ps.Range.Font.Bold = 0
        $ps.Range.Font.Italic = -1
        $ps.Range.Font.Color.RGB = Get-OleColor $subRgb[0] $subRgb[1] $subRgb[2]
        $pIdx++
    }

    if ($body -ne "") {
        $totalP = $tr.Paragraphs.Count
        for ($i = $pIdx; $i -le $totalP; $i++) {
            $pb = $tr.Paragraphs($i)
            $pb.Alignment = $align
            $pb.SpaceAfter = 1.5
            $pb.Range.Font.Size = $bodySize
            $pb.Range.Font.Bold = 0
            $pb.Range.Font.Italic = 0
            $pb.Range.Font.Color.RGB = Get-OleColor $bodyRgb[0] $bodyRgb[1] $bodyRgb[2]
        }
    }
    return $shp
}

function Add-ArrowLine {
    param(
        $doc, $anchor,
        [double]$x1, [double]$y1, [double]$x2, [double]$y2,
        [int[]]$rgb, [double]$weight = 2.0,
        [string]$label = "", [double]$lblTop = 0, [double]$lblLeft = 0, [double]$lblW = 40
    )
    $line = $doc.Shapes.AddLine($x1, $y1, $x2, $y2, $anchor)
    $line.RelativeHorizontalPosition = 0
    $line.RelativeVerticalPosition = 2
    $line.WrapFormat.Type = 3
    $line.Line.ForeColor.RGB = Get-OleColor $rgb[0] $rgb[1] $rgb[2]
    $line.Line.Weight = $weight
    $line.Line.EndArrowheadStyle = 2 # msoArrowheadTriangle

    if ($label -ne "") {
        $tb = $doc.Shapes.AddTextbox(1, $lblLeft, $lblTop, $lblW, 20, $anchor)
        $tb.RelativeHorizontalPosition = 0
        $tb.RelativeVerticalPosition = 2
        $tb.WrapFormat.Type = 3
        $tb.Fill.Visible = 0
        $tb.Line.Visible = 0
        $tb.TextFrame.MarginLeft = 0
        $tb.TextFrame.MarginRight = 0
        $tb.TextFrame.MarginTop = 0
        $tb.TextFrame.MarginBottom = 0
        $tb.TextFrame.TextRange.Text = $label
        $tb.TextFrame.TextRange.ParagraphFormat.Alignment = 2
        $tb.TextFrame.TextRange.Font.Name = "Calibri"
        $tb.TextFrame.TextRange.Font.Size = 7.2
        $tb.TextFrame.TextRange.Font.Bold = -1
        $tb.TextFrame.TextRange.Font.Color.RGB = Get-OleColor $rgb[0] $rgb[1] $rgb[2]
    }
}

$docPath = "D:\Prashant\CEL CODE\CEL_DATALOGGER_DEMO\V4_25_August_2025_SD_CARD\CODE\Smart_Dairy_IoT_System_Overview_Brief.docx"
$pdfPath = "D:\Prashant\CEL CODE\CEL_DATALOGGER_DEMO\V4_25_August_2025_SD_CARD\CODE\Smart_Dairy_IoT_System_Overview_Brief_preview.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docPath)

    # Find anchor paragraph right before "Figure 2:"
    $anchorRange = $null
    for ($i = 1; $i -le $doc.Paragraphs.Count; $i++) {
        $p = $doc.Paragraphs.Item($i)
        if ($p.Range.Text -match "Figure 2: Editable Block Diagram") {
            $anchorRange = $doc.Paragraphs.Item($i - 1).Range
            break
        }
    }

    if ($null -eq $anchorRange) {
        throw "Could not find anchor paragraph before Figure 2 caption."
    }

    # Clear existing shapes if any
    while ($doc.Shapes.Count -gt 0) {
        $doc.Shapes.Item(1).Delete()
    }

    # 1. Header Banner (Top=0, H=30, W=511)
    Add-DiagramBox $doc $anchorRange 0 0 511 30 @(15, 41, 66) @(2, 132, 199) 1.5 `
        "HOW THE SMART DAIRY IOT SYSTEM WORKS" @(255, 255, 255) 10.5 `
        "Automatic Milk Testing, Weighing, Instant Receipt Printing & Live Mobile App Updates" @(203, 213, 225) 7.8 "" @(255,255,255) 8 2 3

    # 2. Column 1: Milk Fat Analyser (Top=38, H=114, W=132)
    Add-DiagramBox $doc $anchorRange 0 38 132 114 @(239, 246, 255) @(37, 99, 235) 1.5 `
        "1. Milk Fat Analyser" @(30, 58, 138) 9.5 `
        "(Tests Milk Quality)" @(71, 85, 105) 7.8 `
        "• Checks Milk Fat %`r• Checks SNF % & Purity`r• Detects Added Water %`r• Sends data via cable" @(30, 41, 59) 8.2 1 1

    # 3. Column 1: Weighing Scale (Optional) (Top=162, H=114, W=132)
    Add-DiagramBox $doc $anchorRange 0 162 132 114 @(239, 246, 255) @(37, 99, 235) 1.5 `
        "2. Weighing Scale" @(30, 58, 138) 9.5 `
        "(Optional — Auto Weight)" @(2, 132, 199) 7.8 `
        "• Measures Milk Weight (kg)`r• Waits for stable reading`r• Prevents typing errors`r• Works with or without scale" @(30, 41, 59) 8.2 1 1

    # 4. Column 2: Smart IoT Controller Box Container (Left=168, Top=38, W=176, H=238)
    Add-DiagramBox $doc $anchorRange 168 38 176 238 @(240, 253, 244) @(22, 163, 74) 2.0 `
        "3. Smart IoT Controller Box" @(6, 95, 70) 10.0 `
        "(The Brain of Your Dairy Center)" @(4, 120, 87) 7.8 "" @(30,41,59) 8 2 1

    # 4 Inner White Cards inside Smart IoT Box
    Add-DiagramBox $doc $anchorRange 176 74 160 44 @(255, 255, 255) @(134, 239, 172) 1.0 `
        "Reads Both Machines" @(6, 95, 70) 8.5 "" @(0,0,0) 7 `
        "Collects Fat %, SNF % & Weight via cables." @(51, 65, 85) 7.6 2 3

    Add-DiagramBox $doc $anchorRange 176 123 160 44 @(255, 255, 255) @(134, 239, 172) 1.0 `
        "Calculates Payment (₹)" @(6, 95, 70) 8.5 "" @(0,0,0) 7 `
        "Applies Rate Chart for exact Total ₹." @(51, 65, 85) 7.6 2 3

    Add-DiagramBox $doc $anchorRange 176 172 160 44 @(255, 255, 255) @(134, 239, 172) 1.0 `
        "Saves Data Safely Offline" @(6, 95, 70) 8.5 "" @(0,0,0) 7 `
        "Stores records even without Internet." @(51, 65, 85) 7.6 2 3

    Add-DiagramBox $doc $anchorRange 176 221 160 46 @(255, 255, 255) @(134, 239, 172) 1.0 `
        "Internet & Battery Backup" @(6, 95, 70) 8.5 "" @(0,0,0) 7 `
        "4G SIM, Ethernet, Wi-Fi + power backup." @(51, 65, 85) 7.6 2 3

    # 5. Column 3: Outputs (Left=380, W=131)
    Add-DiagramBox $doc $anchorRange 380 38 131 82 @(245, 243, 255) @(124, 58, 237) 1.5 `
        "4. Cloud & Mobile Apps" @(91, 33, 182) 9.0 `
        "(Android & iOS + Web)" @(109, 40, 217) 7.5 `
        "• Instant SMS / App alert`r• Digital Farmer Passbook`r• Live Owner Reports" @(30, 41, 59) 7.8 1 1

    Add-DiagramBox $doc $anchorRange 380 126 131 70 @(255, 251, 235) @(217, 119, 6) 1.5 `
        "5. Front Display Screen" @(180, 83, 9) 9.0 "" @(0,0,0) 7 `
        "• Farmer ID & Weight`r• Fat %, SNF % & Rate`r• Total Amount (₹)" @(30, 41, 59) 7.8 1 1

    Add-DiagramBox $doc $anchorRange 380 202 131 74 @(255, 251, 235) @(217, 119, 6) 1.5 `
        "6. Billing Printer" @(180, 83, 9) 9.0 `
        "(Instant Paper Slip)" @(217, 119, 6) 7.5 `
        "• Prints slip immediately`r• Date, Weight, Fat & ₹" @(30, 41, 59) 7.8 1 1

    # 6. Arrows (Zero Crossings)
    Add-ArrowLine $doc $anchorRange 132 95 168 95 @(37, 99, 235) 2.2 "Data Cable" 76 130 40
    Add-ArrowLine $doc $anchorRange 132 219 168 219 @(37, 99, 235) 2.2 "Data Cable" 200 130 40

    Add-ArrowLine $doc $anchorRange 344 79 380 79 @(124, 58, 237) 2.2 "4G / Wi-Fi" 60 342 40
    Add-ArrowLine $doc $anchorRange 344 161 380 161 @(217, 119, 6) 2.2 "Display" 142 342 40
    Add-ArrowLine $doc $anchorRange 344 239 380 239 @(217, 119, 6) 2.2 "Printer" 220 342 40

    $doc.Repaginate()
    $pages = $doc.ComputeStatistics(2)
    Write-Output "Total Rendered Pages: $pages"

    $doc.Save()
    $doc.ExportAsFixedFormat($pdfPath, 17) # 17 = wdExportFormatPDF
    $doc.Close($false)
} finally {
    $word.Quit()
}
