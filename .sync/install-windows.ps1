# Registers sync.ps1 in Task Scheduler: runs at logon and every 15 minutes.
# Remove with: Unregister-ScheduledTask -TaskName 'JaysonKhan sync' -Confirm:$false
$script = Join-Path $PSScriptRoot 'sync.ps1'
$action = New-ScheduledTaskAction -Execute 'powershell.exe' `
    -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$script`""
$every15 = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 15)
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopIfGoingOnBatteries -AllowStartIfOnBatteries
Register-ScheduledTask -TaskName 'JaysonKhan sync' -Action $action -Trigger $every15, $atLogon `
    -Settings $settings -Description 'Two-way git sync for JaysonKhan repo' -Force | Out-Null
Write-Host "O'rnatildi: har 15 daqiqada sinxron. Log: $env:LOCALAPPDATA\jaysonkhan-sync.log"
