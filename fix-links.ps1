cd 'C:\Users\chi\Downloads\loop\docs\_posts'
Get-ChildItem '*-sw.md' | ForEach-Object {
    $content = Get-Content $_ -Raw -Encoding UTF8
    $content = $content -replace '/sw/', '/sns-affiliate-loop/sw/'
    Set-Content $_ -Value $content -Encoding UTF8
    Write-Host "Fixed: $_"
}