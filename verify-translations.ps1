$codes = @("uk","ms","nl","sv","he","cs")
$total = 0
foreach ($code in $codes) {
  $c = (Get-ChildItem docs\_posts -Filter "*-$code.md").Count
  Write-Output ("{0}: {1} files" -f $code, $c)
  $total += $c
}
Write-Output ("TOTAL: {0} files" -f $total)
Write-Output ""
Write-Output "Articles 1-3 per language:"
foreach ($code in $codes) {
  $c1 = (Test-Path "docs\_posts\2026-12-09-iteration-066-used-pc-windows11-$code.md")
  $c2 = (Test-Path "docs\_posts\2026-12-09-iteration-067-home-desk-checklist-$code.md")
  $c3 = (Test-Path "docs\_posts\2026-12-09-iteration-068-home-internet-line-$code.md")
  Write-Output ("{0}: art1={1} art2={2} art3={3}" -f $code, $c1, $c2, $c3)
}
