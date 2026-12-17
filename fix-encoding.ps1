Get-ChildItem 'C:\Users\chi\Downloads\loop\docs\_posts\*-tr.md' | ForEach-Object {
    $content = Get-Content $_.FullName -Raw
    Set-Content -Path $_.FullName -Value $content
    Write-Host "Fixed: $($_.Name)"
}
