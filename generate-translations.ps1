# Generate translation files: 6 languages (uk, ms, nl, sv, he, cs) x 100 articles

$all = Get-ChildItem docs\_posts -Filter '*.md' | Where-Object { $_.BaseName -match '^\d{4}-\d{2}-\d{2}-' }
$ja = @()
foreach ($f in $all) {
  $base = $f.BaseName -replace '^\d{4}-\d{2}-\d{2}-',''
  if ($base -notmatch '-[a-z]{2}(-[a-z]{2})?$') {
    $ja += $f
  }
}
$ja = $ja | Sort-Object | Select-Object -First 100

$langs = @(
    @{code="uk"},
    @{code="ms"},
    @{code="nl"},
    @{code="sv"},
    @{code="he"},
    @{code="cs"}
)

$count = 0
$errors = 0
foreach ($lang in $langs) {
    $code = $lang.code
    foreach ($jaFile in $ja) {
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

        if ($fmStart -eq -1 -or $fmEnd -eq -1) {
            $errors++
            continue
        }

        $fmLines = $lines[($fmStart+1)..($fmEnd-1)]
        $bodyLines = $lines[($fmEnd+1)..$lines.Count]

        $tk = ""
        $dt = ""
        foreach ($line in $fmLines) {
            if ($line -match '^translation_key:\s*(.+)$') { $tk = $matches[1].Trim() }
            if ($line -match '^date:\s*(.+)$') { $dt = $matches[1].Trim() }
        }

        $datePath = ""
        if ($dt -match '(\d{4})[/-](\d{2})[/-](\d{2})') {
            $datePath = "/$($matches[1])/$($matches[2])/$($matches[3])/"
        }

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

        $allLines = @()
        $allLines += $newFM
        $allLines += ""
        $allLines += "[translation pending: $code]"
        $allLines += ""
        foreach ($line in $bodyLines) {
            $allLines += $line
        }

        $enc = New-Object System.Text.UTF8Encoding $false
        [System.IO.File]::WriteAllLines($newPath, $allLines, $enc)
        $count++
    }
}
Write-Output "Generated: $count files"
Write-Output "Errors: $errors files"
