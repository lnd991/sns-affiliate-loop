cd 'C:\Users\chi\Downloads\loop\docs\_posts'

Get-ChildItem '*-sw.md' | ForEach-Object {
    $content = Get-Content $_ -Raw -Encoding UTF8
    # Fix permalink in front matter: change /sns-affiliate-loop/sw/ back to /sw/
    $content = $content -replace 'permalink: /sns-affiliate-loop/sw/', 'permalink: /sw/'
    # Also fix any other front matter fields that might have been changed
    Set-Content $_ -Value $content -Encoding UTF8
    Write-Host "Fixed permalink: $_"
}