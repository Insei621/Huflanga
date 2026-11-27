# Suivi de la génération de nuit : journal, avancement, modèle, mémoire. Se met à jour toutes les 30 s.
param([switch]$UneFois)
$racine = Split-Path -Parent $PSScriptRoot
$journal = Join-Path $racine 'langue\data\nuit.log'
$csv = Join-Path $racine 'langue\data\propositions.csv'
do {
    Clear-Host
    Write-Host "Suivi de la génération de nuit — $(Get-Date -Format 'HH:mm:ss')" -ForegroundColor Cyan
    Write-Host ''
    if (Test-Path $csv) {
        $lignes = Import-Csv $csv -Encoding UTF8 | Where-Object { $_.source -in @('composition proposée', 'à composer') }
        $faits = @($lignes | Where-Object { $_.ia -and $_.ia -ne '?' }).Count
        $echecs = @($lignes | Where-Object { $_.ia -eq '?' }).Count
        $total = @($lignes).Count
        $reste = $total - $faits - $echecs
        Write-Host ("Mots composés : {0} / {1}   (refusés : {2}, restants : {3})" -f $faits, $total, $echecs, $reste)
    }
    Write-Host ''
    Write-Host 'Journal :' -ForegroundColor Yellow
    if (Test-Path $journal) { Get-Content $journal -Tail 6 -Encoding UTF8 | ForEach-Object { "  $_" } } else { '  (pas encore de journal)' }
    Write-Host ''
    Write-Host 'Modèle :' -ForegroundColor Yellow
    try {
        $ps = Invoke-RestMethod 'http://localhost:11434/api/ps' -TimeoutSec 3
        if ($ps.models) { $ps.models | ForEach-Object { "  {0} chargé ({1:N1} Go, dont {2:N1} Go sur la puce graphique)" -f $_.name, ($_.size/1GB), ($_.size_vram/1GB) } }
        else { '  Ollama tourne, aucun modèle chargé pour l''instant' }
    } catch { '  Ollama ne répond pas' }
    $proc = Get-Process llama-server -ErrorAction SilentlyContinue
    if ($proc) { "  calcul en cours (llama-server, {0:N1} Go)" -f (($proc | Measure-Object WorkingSet64 -Sum).Sum/1GB) }
    Write-Host ''
    $os = Get-CimInstance Win32_OperatingSystem
    Write-Host ("Mémoire libre : {0:N1} Go sur {1:N1} Go" -f ($os.FreePhysicalMemory/1MB), ($os.TotalVisibleMemorySize/1MB))
    if (-not $UneFois) { Write-Host ''; Write-Host 'Mise à jour dans 30 s — Ctrl+C pour quitter' -ForegroundColor DarkGray; Start-Sleep -Seconds 30 }
} while (-not $UneFois)
