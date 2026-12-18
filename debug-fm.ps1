$f = Get-Item "docs\_posts\2026-12-09-iteration-066-used-pc-windows11.md"
$content = Get-Content $f.FullName -Raw
Write-Output "最初の200文字:"
Write-Output ($content.Substring(0, [Math]::Min(200, $content.Length)))
Write-Output "---"
Write-Output ("改行コード CRLF含有: " + ($content -match "`r`n"))
Write-Output ("---で始まる: " + ($content -match "^---"))

# front matter 抽出テスト
if ($content -match '^---\r?\n(.*?)\r?\n---\r?\n(.*)$', 's') {
    Write-Output "front matter マッチ成功"
    Write-Output ("front matter: " + $matches[1].Substring(0, [Math]::Min(200, $matches[1].Length)))
    Write-Output ("本文長: " + $matches[2].Length)
} else {
    Write-Output "front matter マッチ失敗"
    # 改行コードをLFに正規化して再試行
    $contentLf = $content -replace "`r`n", "`n"
    if ($contentLf -match '^---\n(.*?)\n---\n(.*)$', 's') {
        Write-Output "LF正規化後: マッチ成功"
    } else {
        Write-Output "LF正規化後: マッチ失敗"
    }
}
