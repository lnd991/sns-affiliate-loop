# Timed comparison: default (CPU) vs GPU-balanced (--gl=angle + NVENC)
# Renders frames 0-599 (20s) of the quality sample with identical props.
$ErrorActionPreference = "Continue"
Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
$props = "R:\Temp\opencode\OpenMontage\remotion-composer\public\demo-props\external-ssd-quality-sample.json"
$outDir = "R:\Temp\opencode\OpenMontage\projects\blog-videos\external-ssd-quality-sample\renders"

function Run-Timed($name, $out, $extraArgs) {
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $lines = & npx.cmd remotion render src/index.tsx Explainer $out --props $props --codec h264 --frames=0-599 @extraArgs 2>&1
    $sw.Stop()
    $errLines = $lines | Select-String -Pattern "Error|Failed|error" | Select-Object -First 5 | ForEach-Object { $_.Line }
    $nvenc = $lines | Select-String -Pattern "nvenc|hardware" | Select-Object -First 3 | ForEach-Object { $_.Line }
    $size = if (Test-Path $out) { [math]::Round((Get-Item $out).Length / 1MB, 2) } else { -1 }
    Write-Output ("RESULT {0}: elapsed={1:N1}s sizeMB={2} errors={3} hwlog={4}" -f $name, $sw.Elapsed.TotalSeconds, $size, ($errLines -join " | "), ($nvenc -join " | "))
    return $sw.Elapsed.TotalSeconds
}

Write-Output "=== A: default (CPU software GL + libx264) ==="
$tA = Run-Timed "A-cpu" "$outDir\gpu-test-A.mp4" @()

Write-Output "=== B: GPU balanced (--gl=angle + NVENC if-possible) ==="
$job = Start-Job -ScriptBlock {
    param($props, $out)
    Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
    & npx.cmd remotion render src/index.tsx Explainer $out --props $props --codec h264 --frames=0-599 --gl=angle --hardware-acceleration=if-possible 2>&1
} -ArgumentList $props, "$outDir\gpu-test-B.mp4"
$swB = [System.Diagnostics.Stopwatch]::StartNew()
Start-Sleep -Seconds 45
Write-Output "--- GPU sample during B (mid-render) ---"
& nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader
$ch = Get-Process | Where-Object { $_.ProcessName -eq 'chrome-headless-shell' }
Write-Output ("chrome-headless-shell procs={0} totalCPUsec={1}" -f $ch.Count, [math]::Round(($ch | Measure-Object CPU -Sum).Sum))
Wait-Job $job | Out-Null
$swB.Stop()
$outB = Receive-Job $job
$errB = $outB | Select-String -Pattern "Error|Failed|error" | Select-Object -First 5 | ForEach-Object { $_.Line }
$sizeB = if (Test-Path "$outDir\gpu-test-B.mp4") { [math]::Round((Get-Item "$outDir\gpu-test-B.mp4").Length / 1MB, 2) } else { -1 }
Write-Output ("RESULT B-gpu: elapsed={0:N1}s sizeMB={1} errors={2}" -f $swB.Elapsed.TotalSeconds, $sizeB, ($errB -join " | "))
Write-Output ("SUMMARY A={0:N1}s B={1:N1}s" -f $tA, $swB.Elapsed.TotalSeconds)
