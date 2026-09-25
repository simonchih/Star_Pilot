param([string]$Source = "$PSScriptRoot\..\art_refresh\masters\app-icon.png")
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = (Resolve-Path "$PSScriptRoot\..").Path
$original = [System.Drawing.Image]::FromFile($Source)
$frames = @{}
try {
    foreach ($size in @(16, 24, 32, 48, 64, 128, 256, 512, 1024)) {
        $bitmap = [System.Drawing.Bitmap]::new($size, $size)
        $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
        $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $graphics.DrawImage($original, 0, 0, $size, $size)
        $stream = [System.IO.MemoryStream]::new()
        $bitmap.Save($stream, [System.Drawing.Imaging.ImageFormat]::Png)
        $frames[$size] = $stream.ToArray()
        $stream.Dispose(); $graphics.Dispose(); $bitmap.Dispose()
    }
} finally { $original.Dispose() }
New-Item -ItemType Directory -Force (Join-Path $root 'game\gui') | Out-Null
[System.IO.File]::WriteAllBytes((Join-Path $root 'game\gui\window_icon.png'), $frames[256])
# Windows ICO: PNG payloads at seven resolutions, as supported by modern Windows.
$sizes = @(16, 24, 32, 48, 64, 128, 256)
$stream = [System.IO.File]::Create((Join-Path $root 'icon.ico'))
$writer = [System.IO.BinaryWriter]::new($stream)
try {
    $writer.Write([uint16]0); $writer.Write([uint16]1); $writer.Write([uint16]$sizes.Count)
    $offset = 6 + 16 * $sizes.Count
    foreach ($size in $sizes) {
        $dimension = if ($size -eq 256) { 0 } else { $size }
        $writer.Write([byte]$dimension); $writer.Write([byte]$dimension)
        $writer.Write([byte]0); $writer.Write([byte]0)
        $writer.Write([uint16]1); $writer.Write([uint16]32)
        $writer.Write([uint32]$frames[$size].Length); $writer.Write([uint32]$offset)
        $offset += $frames[$size].Length
    }
    foreach ($size in $sizes) { $writer.Write([byte[]]$frames[$size]) }
} finally { $writer.Dispose() }
# macOS ICNS: big-endian container with PNG image elements.
function Write-BigEndian([System.IO.BinaryWriter]$Writer, [int]$Value) {
    $bytes = [System.BitConverter]::GetBytes($Value)
    [Array]::Reverse($bytes)
    $Writer.Write($bytes)
}
$macSizes = @(128, 256, 512, 1024)
$types = @('ic07', 'ic08', 'ic09', 'ic10')
$total = 8
foreach ($size in $macSizes) { $total += 8 + $frames[$size].Length }
$writer = [System.IO.BinaryWriter]::new([System.IO.File]::Create((Join-Path $root 'icon.icns')))
try {
    $writer.Write([System.Text.Encoding]::ASCII.GetBytes('icns'))
    Write-BigEndian $writer $total
    for ($i = 0; $i -lt $macSizes.Count; $i++) {
        $data = $frames[$macSizes[$i]]
        $writer.Write([System.Text.Encoding]::ASCII.GetBytes($types[$i]))
        Write-BigEndian $writer (8 + $data.Length)
        $writer.Write([byte[]]$data)
    }
} finally { $writer.Dispose() }
Write-Output 'Created window PNG, multi-resolution Windows ICO and macOS ICNS.'
