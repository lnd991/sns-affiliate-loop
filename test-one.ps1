$jaFile = Get-Item "docs\_posts\2026-12-09-iteration-066-used-pc-windows11.md"
$code = "uk"
$lines = Get-Content $jaFile.FullName

$fmStart = -1
$fmEnd = -1
for ($i = 0; $i -lt $lines.Count; $i++) {
    if ($lines[$i].Trim() -eq '---') {
        if ($fmStart -eq -1) {
            $fmStart = $i
        } else {
            $fmEnd = $i
            break
        }
    }
}
Write-Output "fmStart=$fmStart fmEnd=$fmEnd"

$fmLines = $lines[($fmStart+1)..($fmEnd-1)]
$bodyLines = $lines[($fmEnd+1)..$lines.Count]

$tk = ""
$dt = ""
foreach ($line in $fmLines) {
    if ($line -match '^translation_key:\s*(.+)$') { $tk = $matches[1].Trim() }
    if ($line -match '^date:\s*(.+)$') { $dt = $matches[1].Trim() }
}
Write-Output "tk=$tk dt=$dt"

$datePath = ""
if ($dt -match '(\d{4})[/-](\d{2})[/-](\d{2})') {
    $datePath = "/$($matches[1])/$($matches[2])/$($matches[3])/"
}
Write-Output "datePath=$datePath"

$newFM = @()
$newFM += "---"
foreach ($line in $fmLines) {
    $newFM += $line
}
$newFM += "lang: $code"
$newFM += "permalink: /$code$datePath$tk/"
$newFM += "---"

$newBase = $jaFile.BaseName + "-$code"
$newPath = Join-Path $jaFile.DirectoryName "$newBase.md"
Write-Output "newPath=$newPath"

$allLines = @()
$allLines += $newFM
$allLines += ""
$allLines += "[translation pending: $code]"
$allLines += ""
foreach ($line in $bodyLines) {
    $allLines += $line
}
Write-Output "allLines count=$($allLines.Count)"

$enc = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllLines($newPath, $allLines, $enc)
Write-Output "write done"
