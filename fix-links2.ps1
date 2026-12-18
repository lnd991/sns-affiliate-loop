cd 'C:\Users\chi\Downloads\loop\docs\_posts'

$nonExistentSlugs = @(
    'iteration-117-home-office-focus',
    'iteration-119-home-office-research',
    'iteration-121-home-office-knowledge',
    'iteration-115-home-office-freelance-business',
    'iteration-101-home-office-plants',
    'iteration-141-home-office-hp',
    'iteration-103-home-office-drawer-organization',
    'iteration-105-home-office-peripherals',
    'iteration-093-home-office-wrist-rest',
    'iteration-106-home-office-posture',
    'iteration-099-home-office-blue-light',
    'iteration-102-home-office-stretch',
    'iteration-100-home-office-pc-maintenance',
    'internet-contract-penalty-checklist'
)

Get-ChildItem '*-sw.md' | ForEach-Object {
    $content = Get-Content $_ -Raw -Encoding UTF8
    foreach ($slug in $nonExistentSlugs) {
        $pattern = "\[([^\]]+)\]\(/sns-affiliate-loop/sw/\d{4}/\d{2}/\d{2}/$slug/\)"
        $content = $content -replace $pattern, '$1'
    }
    Set-Content $_ -Value $content -Encoding UTF8
    Write-Host "Processed: $_"
}