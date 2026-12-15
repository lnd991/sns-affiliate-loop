$ErrorActionPreference = "Continue"
Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
$props = "R:\Temp\opencode\OpenMontage\remotion-composer\public\demo-props\external-ssd-quality-sample.json"
$outDir = "R:\Temp\opencode\OpenMontage\projects\blog-videos\external-ssd-quality-sample\renders"
$result = "R:\Temp\opencode\OpenMontage\projects\blog-videos\external-ssd-quality-sample\gpu-test-result.txt"
"" | Set-Content $result

# --- A: default CPU ---
$sw = [System.Diagnostics.Stopwatch]::StartNew()
& npx.cmd remotion render src/index.tsx Explainer "$outDir\gpu-test-A2.mp4" --props $props --codec h264 --frames=0-599 > "$outDir\gpu-test-A2.log" 2>&1
$sw.Stop()
"A elapsed_sec={0:N1} sizeMB={1}" -f $sw.Elapsed.TotalSeconds, [math]::Round((Get-Item "$outDir\gpu-test-A2.mp4").Length/1MB,2) | Add-Content $result

# --- B: GPU balanced, sampled while running ---
$job = Start-Job -ScriptBlock {
    param($props, $out)
    Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
    & npx.cmd remotion render src/index.tsx Explainer $out --props $props --codec h264 --frames=0-599 --gl=angle --hardware-acceleration=if-possible > "$out.log" 2>&1
} -ArgumentList $props, "$outDir\gpu-test-B2.mp4"
$swB = [System.Diagnostics.Stopwatch]::StartNew()
$samples = 0
while (($job.State -eq "Running") -and ($samples -lt 8)) {
    Start-Sleep -Seconds 10
    $samples++
    if ($job.State -ne "Running") { break }
    $gpu = (& nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader) -join " "
    $ch = Get-Process | Where-Object { $_.ProcessName -eq 'chrome-headless-shell' }
    $cpuSec = if ($ch) { [math]::Round(($ch | Measure-Object CPU -Sum).Sum) } else { 0 }
    ("B sample{0} t={1:N0}s gpu[{2}] chromeProcs={3} chromeCPUsec={4}" -f $samples, $swB.Elapsed.TotalSeconds, $gpu, $ch.Count, $cpuSec) | Add-Content $result
}
Wait-Job $job | Out-Null
$swB.Stop()
"B elapsed_sec={0:N1} sizeMB={1} state={2}" -f $swB.Elapsed.TotalSeconds, [math]::Round((Get-Item "$outDir\gpu-test-B2.mp4").Length/1MB,2), $job.State | Add-Content $result
Get-Content $result
