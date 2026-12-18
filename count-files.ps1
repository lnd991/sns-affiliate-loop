$codes = @("uk","ms","nl","sv","he","cs")
$total = 0
foreach ($code in $codes) {
  $c = (Get-ChildItem docs\_posts -Filter "*-$code.md").Count
  Write-Output ("{0}: {1} files" -f $code, $c)
  $total += $c
}
Write-Output ("TOTAL: {0} files" -f $total)
