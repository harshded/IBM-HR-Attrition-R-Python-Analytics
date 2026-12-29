Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\10-ibm-hr-attrition-r-and-python\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushNavy  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(29, 78, 216))
$brushTeal  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))
$brushRed   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 38, 38))
$brushAmber = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))
$brushDark  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$brushCard  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))

$penGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$sfCenter = New-Object System.Drawing.StringFormat; $sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight  = New-Object System.Drawing.StringFormat; $sfRight.Alignment  = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: Attrition Split & Below-Median Pay Concentration
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('IBM HR Attrition Overview: 16.12% Overall Rate (N = 1,470)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('One-proportion test vs. 20% benchmark: z = -3.72 (p = 0.0002) | 67.5% of leavers earn below median pay ($4,919)', $fontSubtitle, $brushMuted, 60, 64)

$left = 100; $top = 140; $right = 630; $bottom = 595; $plotH = $bottom - $top
$maxY = 1400.0
for ($v = 0; $v -le 1400; $v += 350) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString($v.ToString("N0"), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)
$h1 = (1233.0 / $maxY) * $plotH; $h2 = (237.0 / $maxY) * $plotH
$g.FillRectangle($brushTeal, [float]185, [float]($bottom - $h1), [float]130, [float]$h1)
$g.FillRectangle($brushRed,  [float]410, [float]($bottom - $h2), [float]130, [float]$h2)
$g.DrawString('1,233 (83.9%)', $fontVal, $brushTeal, 250, [float]($bottom - $h1 - 24), $sfCenter)
$g.DrawString('237 (16.1%)',   $fontVal, $brushRed,  475, [float]($bottom - $h2 - 24), $sfCenter)
$g.DrawString('Retained (No)', $fontAxis, $brushDark, 250, $bottom + 14, $sfCenter)
$g.DrawString('Left (Yes)',    $fontAxis, $brushDark, 475, $bottom + 14, $sfCenter)

# Right panel: Leaver pay breakdown
$g.FillRectangle($brushCard, 690, 140, 520, 455); $g.DrawRectangle($penGrid, 690, 140, 520, 455)
$g.DrawString('Key Compensation & Retention Findings (USD)', $fontAxis, $brushNavy, 715, 165)
$notes = @(
    @('1. Stayer vs. Leaver Income Gap: $2,046 / mo', 'Stayers avg $6,833 vs. Leavers avg $4,787 (Welch t-test p < .001).'),
    @('2. Below-Median Attrition Concentration', '160 of 237 leavers (67.5%) earn below the $4,919 median.'),
    @('3. Right-Skewed Pay Dispersion (CV = 0.724)', 'Mean ($6,503) sits $1,584 above median due to senior tiers.'),
    @('4. Dual-Stack Upgrade (R + Python)', 'Replaced classroom lm() with Logistic Regression & Random Forest.')
)
$ny = 220
foreach ($n in $notes) {
    $g.DrawString($n[0], $fontVal, $brushDark, 715, $ny)
    $g.DrawString($n[1], $fontLabel, $brushMuted, 730, $ny + 24)
    $ny += 86
}
$g.DrawString('Source: IBM HR Attrition Dataset (Kaggle, N = 1,470) | R & Python People Analytics Suite.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "01_attrition_and_pay_concentration.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: Monthly Income Benchmarks (USD)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Monthly Income Comparison: Stayers vs. Leavers (USD)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Currency standardized to USD ($) | 95% CI for Overall Mean: [$6,262, $6,744] (Z-test vs $6,500: p = 0.981)', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 8000.0
for ($v = 0; $v -le 8000; $v += 2000) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString('$' + $v.ToString("N0"), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$bars = @(
    @('Stayers Mean',   6832.74, $brushTeal),
    @('Overall Mean',   6502.93, $brushNavy),
    @('Overall Median', 4919.00, $brushAmber),
    @('Leavers Mean',   4787.09, $brushRed)
)
$slot = $plotW / 4.0
for ($i = 0; $i -lt 4; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ($bars[$i][1] / $maxY) * $plotH
    $g.FillRectangle($bars[$i][2], [float]($cx - 65), [float]($bottom - $bh), [float]130, [float]$bh)
    $g.DrawString('$' + [math]::Round($bars[$i][1]).ToString("N0"), $fontVal, $bars[$i][2], [float]$cx, [float]($bottom - $bh - 24), $sfCenter)
    $g.DrawString($bars[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Source: r_scripts/ibm_hr_attrition_analysis.R & python/ibm_hr_attrition_ml.py (USD).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_income_benchmarks_usd.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: Hypothesis Testing Summary Scorecard
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Inferential Statistics Scorecard (R & Python Verified)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('4 formal statistical tests validating compensation gaps, attrition benchmarks & sampling normality', $fontSubtitle, $brushMuted, 60, 64)

$tests = @(
    @('1. Welch Two-Sample t-test (MonthlyIncome ~ Attrition)', 'H0: Mean income of stayers = leavers  |  Observed gap: $2,046/mo (p < 0.001)', 'Decision: REJECT H0 — Compensation disparity is statistically significant.', $brushRed),
    @('2. One-Proportion Z-Test (Attrition Rate vs. 20% Benchmark)', 'H0: Attrition = 20.0%  |  Observed: 16.12% (237 / 1,470), z = -3.72, p = 0.0002', 'Decision: REJECT H0 — Attrition is significantly below the 20% industry benchmark.', $brushTeal),
    @('3. Mean Income Z-Test & 95% Confidence Interval', 'H0: Population mean = $6,500  |  Sample mean $6,502.93, 95% CI [$6,262, $6,744], p = 0.981', 'Decision: FAIL TO REJECT H0 — Mean is statistically indistinguishable from $6,500.', $brushNavy),
    @('4. Central Limit Theorem Verification (1,000 Resamples)', 'Right-skewed income (CV = 0.724) converges to Normal sampling means from n = 30 to n = 100', 'Decision: VERIFIED — Sampling SD drops by ~1.83x (sqrt(100/30)), validating large-n CIs.', $brushAmber)
)
$cy = 125
foreach ($t in $tests) {
    $g.FillRectangle($brushCard, 60, $cy, 1160, 118)
    $g.FillRectangle($t[3], 60, $cy, 10, 118)
    $g.DrawRectangle($penGrid, 60, $cy, 1160, 118)
    $g.DrawString($t[0], $fontVal, $brushDark, 86, $cy + 14)
    $g.DrawString($t[1], $fontLabel, $brushMuted, 86, $cy + 46)
    $g.DrawString($t[2], $fontVal, $brushNavy, 86, $cy + 76)
    $cy += 136
}
$g.DrawString('Source: src/hr_attrition_engine.py & tests/test_hr_attrition.py.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_hypothesis_testing_scorecard.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: Central Limit Theorem Variance Reduction (SE vs Sample Size n)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Central Limit Theorem: Standard Error Decay Across Sample Sizes', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Theoretical SE = sigma / sqrt(n) for IBM HR Monthly Income (sigma = $4,708) — n = 30 vs. n = 100 cuts SE by 1.83x', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 1600.0
for ($v = 0; $v -le 1600; $v += 400) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString('$' + $v.ToString("N0"), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$ns = @(10, 20, 30, 50, 100, 200)
$slot = $plotW / $ns.Count
for ($i = 0; $i -lt $ns.Count; $i++) {
    $se = 4707.96 / [math]::Sqrt($ns[$i])
    $cx = $left + ($i + 0.5) * $slot
    $bh = ($se / $maxY) * $plotH
    $br = if ($ns[$i] -eq 30 -or $ns[$i] -eq 100) { $brushTeal } else { $brushNavy }
    $g.FillRectangle($br, [float]($cx - 42), [float]($bottom - $bh), [float]84, [float]$bh)
    $g.DrawString('$' + [math]::Round($se).ToString("N0"), $fontVal, $br, [float]$cx, [float]($bottom - $bh - 24), $sfCenter)
    $g.DrawString("n = $($ns[$i])", $fontAxis, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Highlighted teal bars (n = 30 and n = 100) correspond directly to the 1,000-trial CLT simulations in R & Python.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_clt_standard_error_decay.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 HR analytics charts successfully in $outDir"
