# GPU utilization tuning: vary --concurrency (and renderer) on 600 frames.
# Baseline (measured earlier): --gl=angle default concurrency = 30.3s, GPU ~34%.
$ErrorActionPreference = "Continue"
Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
$props = "R:\Temp\opencode\OpenMontage\remotion-composer\public\demo-props\external-ssd-quality-sample.json"
$outDir = "R:\Temp\opencode\OpenMontage\projects\blog-videos\external-ssd-quality-sample\renders"
$result = "R:\Temp\opencode\OpenMontage\projects\blog-videos\external-ssd-quality-sample\gpu-concurrency-result.txt"
"" | Set-Content $result

# NOTE: Remotion validates --concurrency <= available CPU cores (16 here),
# so 24/32 are rejected. Test the maximum (16) and the Vulkan renderer.
$configs = @(
    @{ name = "C16"; args = @("--gl=angle", "--hardware-acceleration=if-possible", "--concurrency=16") },
    @{ name = "V16"; args = @("--gl=vulkan", "--hardware-acceleration=if-possible", "--concurrency=16") }
)

foreach ($cfg in $configs) {
    $label = $cfg.name
    $extra = $cfg.args
    $out = "$outDir\gpu-conc-$label.mp4"
    $job = Start-Job -ScriptBlock {
        param($props, $out, $extraArgs)
        Set-Location "R:\Temp\opencode\OpenMontage\remotion-composer"
        & npx.cmd remotion render src/index.tsx Explainer $out --props $props --codec h264 --frames=0-599 @extraArgs > "$out.log" 2>&1
    } -ArgumentList $props, $out, $extra
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $utils = @()
    $powers = @()
    while ($job.State -eq "Running") {
        Start-Sleep -Seconds 5
        if ($job.State -ne "Running") { break }
        $gpu = (& nvidia-smi --query-gpu=utilization.gpu,power.draw,memory.used --format=csv,noheader,noheader) -split ","
        if ($gpu.Count -ge 3) {
            $utils += [double]($gpu[0] -replace "[^0-9.]", "")
            $powers += [double]($gpu[1] -replace "[^0-9.]", "")
        }
    }
    Wait-Job $job | Out-Null
    $sw.Stop()
    $avgU = if ($utils.Count) { [math]::Round(($utils | Measure-Object -Average).Sum, 1) } else { -1 }
    $maxU = if ($utils.Count) { ($utils | Measure-Object -Maximum).Maximum } else { -1 }
    $avgP = if ($powers.Count) { [math]::Round(($powers | Measure-Object -Average).Sum, 1) } else { -1 }
    $vram = ""
    if (Test-Path $out) { $vram = [math]::Round((Get-Item $out).Length / 1MB, 2) }
    $line = "{0}: elapsed={1:N1}s gpuUtilAvg={2}% gpuUtilMax={3}% powerAvg={4}W sizeMB={5} state={6}" -f $label, $sw.Elapsed.TotalSeconds, $avgU, $maxU, $avgP, $vram, $job.State
    $line | Add-Content $result
    Write-Output $line
    Remove-Job $job -Force -ErrorAction SilentlyContinue
}
Get-Content $result
