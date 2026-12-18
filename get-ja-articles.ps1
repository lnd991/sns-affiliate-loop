$all = Get-ChildItem docs\_posts -Filter '*.md' | Where-Object { $_.BaseName -match '^\d{4}-\d{2}-\d{2}-' }
$ja = @()
foreach ($f in $all) {
  $base = $f.BaseName -replace '^\d{4}-\d{2}-\d{2}-',''
  if ($base -notmatch '-[a-z]{2}(-[a-z]{2})?$') {
    $ja += $f.BaseName
  }
}
Write-Output "日本語記事総数: $($ja.Count)"
$ja | Sort-Object | Select-Object -First 100 | ForEach-Object { Write-Output $_ }
