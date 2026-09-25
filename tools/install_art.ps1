param([string]$Catalog = "$PSScriptRoot\..\art_refresh\prompts.json")
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$projectRoot = (Resolve-Path "$PSScriptRoot\..").Path
$entries = Get-Content -LiteralPath $Catalog -Raw -Encoding utf8 | ConvertFrom-Json
foreach ($entry in $entries) {
    $masterPath = Join-Path $projectRoot "art_refresh\masters\$($entry.id).png"
    if (-not (Test-Path -LiteralPath $masterPath)) {
        Copy-Item -LiteralPath $entry.source -Destination $masterPath
    }
    foreach ($targetName in $entry.targets) {
        $destination = Join-Path $projectRoot "game\images\$targetName"
        if ([System.IO.Path]::GetExtension($targetName) -eq '.png') {
            Copy-Item -LiteralPath $masterPath -Destination $destination -Force
        } else {
            $bitmap = [System.Drawing.Bitmap]::new($masterPath)
            try {
                $codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
                $parameters = [System.Drawing.Imaging.EncoderParameters]::new(1)
                $parameters.Param[0] = [System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::Quality, [long]95)
                $bitmap.Save($destination, $codec, $parameters)
                $parameters.Dispose()
            } finally { $bitmap.Dispose() }
        }
    }
}
Write-Output "Installed $($entries.Count) generated masters."
