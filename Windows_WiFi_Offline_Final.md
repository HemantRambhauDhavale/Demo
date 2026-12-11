# Windows 10 / 11 — Wi-Fi Missing (Offline)

Windows PowerShell 5.1 | Ethernet visible, Wi-Fi missing even after unplugging Ethernet.

Use diagnostics first. Repair commands are for your own PC or an IT-authorized administrator only. Do not override college/exam restrictions. Open **Windows PowerShell → Run as administrator** for repairs. Copy the entire code block, excluding the backticks, and press Enter. No internet needed to run.

## 0. Diagnose (read-only)

```powershell
Get-NetAdapter -IncludeHidden | Format-Table Name, InterfaceDescription, Status -AutoSize
Get-PnpDevice -Class Net -PresentOnly | Format-Table FriendlyName, Status, Problem -AutoSize
Get-Service WlanSvc | Format-Table Name, Status, StartType -AutoSize
netsh wlan show drivers
netsh wlan show interfaces
```

## 1. Network adapter — enable only disabled Wi-Fi

```powershell
& {
    if (!([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Write-Warning 'Administrator permission required.'; return }
    try {
        $a = @(Get-NetAdapter -Physical -ErrorAction Stop | Where-Object { ($_.InterfaceDescription -match 'Wi[\s-]?Fi|WLAN|Wireless|802\.11' -or [string]$_.NdisPhysicalMedium -match '^(1|9|Wireless\s*LAN|Native\s*802\.11)$') -and $_.InterfaceDescription -notmatch 'Bluetooth|Virtual|Wi[\s-]?Fi Direct|WAN Miniport|Wireless WAN|WWAN|Mobile Broadband' })
        if (!$a.Count) { Write-Warning 'No physical Wi-Fi adapter detected.' }
        foreach ($n in $a) {
            try {
                if ($n.Status -eq 'Disabled') { Enable-NetAdapter -InputObject $n -Confirm:$false -ErrorAction Stop }
                Get-NetAdapter -Name $n.Name -ErrorAction Stop | Format-Table Name, InterfaceDescription, Status -AutoSize
            } catch { Write-Warning $_.Exception.Message }
        }
    } catch { Write-Warning ('Network adapter: ' + $_.Exception.Message) }
}
```

## 2. Device Manager — enable only Wi-Fi problem code 22

```powershell
& {
    if (!([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Write-Warning 'Administrator permission required.'; return }
    try {
        $d = @(Get-PnpDevice -Class Net -PresentOnly -ErrorAction Stop | Where-Object { $_.FriendlyName -match 'Wi[\s-]?Fi|WLAN|Wireless|802\.11' -and $_.FriendlyName -notmatch 'Bluetooth|Virtual|Wi[\s-]?Fi Direct|WAN Miniport|Wireless WAN|WWAN|Mobile Broadband' })
        if (!$d.Count) { Write-Warning 'No matching present Wi-Fi device. Check driver or hardware.' }
        foreach ($p in $d) {
            try {
                if ($p.Problem -eq 22) { Enable-PnpDevice -InstanceId $p.InstanceId -Confirm:$false -ErrorAction Stop }
                Get-PnpDevice -InstanceId $p.InstanceId -ErrorAction Stop | Format-Table FriendlyName, Status, Problem -AutoSize
            } catch { Write-Warning $_.Exception.Message }
        }
    } catch { Write-Warning ('Device Manager: ' + $_.Exception.Message) }
}
```

## 3. All-in-one — Device Manager + network adapter + WLAN service

Use instead of Methods 1 and 2. With IT approval, this starts the WLAN service and changes its startup type to Manual only if disabled. Ethernet is not changed.

```powershell
& {
    if (!([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Write-Warning 'Administrator permission required.'; return }
    try {
        $d = @(Get-PnpDevice -Class Net -PresentOnly -ErrorAction Stop | Where-Object { $_.FriendlyName -match 'Wi[\s-]?Fi|WLAN|Wireless|802\.11' -and $_.FriendlyName -notmatch 'Bluetooth|Virtual|Wi[\s-]?Fi Direct|WAN Miniport|Wireless WAN|WWAN|Mobile Broadband' })
        if (!$d.Count) { Write-Warning 'No matching present Wi-Fi device. Check driver or hardware.' }
        foreach ($p in $d) {
            try {
                if ($p.Problem -eq 22) { Enable-PnpDevice -InstanceId $p.InstanceId -Confirm:$false -ErrorAction Stop }
                Get-PnpDevice -InstanceId $p.InstanceId -ErrorAction Stop | Format-Table FriendlyName, Status, Problem -AutoSize
            } catch { Write-Warning $_.Exception.Message }
        }
    } catch { Write-Warning ('Device Manager: ' + $_.Exception.Message) }
    Start-Sleep -Seconds 2
    try {
        $a = @(Get-NetAdapter -Physical -ErrorAction Stop | Where-Object { ($_.InterfaceDescription -match 'Wi[\s-]?Fi|WLAN|Wireless|802\.11' -or [string]$_.NdisPhysicalMedium -match '^(1|9|Wireless\s*LAN|Native\s*802\.11)$') -and $_.InterfaceDescription -notmatch 'Bluetooth|Virtual|Wi[\s-]?Fi Direct|WAN Miniport|Wireless WAN|WWAN|Mobile Broadband' })
        if (!$a.Count) { Write-Warning 'No physical Wi-Fi adapter detected.' }
        foreach ($n in $a) {
            try {
                if ($n.Status -eq 'Disabled') { Enable-NetAdapter -InputObject $n -Confirm:$false -ErrorAction Stop }
                Get-NetAdapter -Name $n.Name -ErrorAction Stop | Format-Table Name, InterfaceDescription, Status -AutoSize
            } catch { Write-Warning $_.Exception.Message }
        }
    } catch { Write-Warning ('Network adapter: ' + $_.Exception.Message) }
    try {
        $s = Get-Service WlanSvc -ErrorAction Stop
        if ($s.StartType -eq 'Disabled') { Set-Service WlanSvc -StartupType Manual -ErrorAction Stop }
        if ($s.Status -eq 'Stopped') { Start-Service WlanSvc -ErrorAction Stop }
        Get-Service WlanSvc | Format-Table Name, Status, StartType -AutoSize
    } catch { Write-Warning ('WLAN service: ' + $_.Exception.Message) }
    try {
        Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, Status -AutoSize
        netsh wlan show drivers
        netsh wlan show interfaces
    } catch { Write-Warning ('Verification: ' + $_.Exception.Message) }
}
```

## 4. WLAN service only

```powershell
& {
    if (!([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Write-Warning 'Administrator permission required.'; return }
    try {
        $s = Get-Service WlanSvc -ErrorAction Stop
        if ($s.StartType -eq 'Disabled') { Set-Service WlanSvc -StartupType Manual -ErrorAction Stop }
        if ($s.Status -eq 'Stopped') { Start-Service WlanSvc -ErrorAction Stop }
        Get-Service WlanSvc | Format-Table Name, Status, StartType -AutoSize
    } catch { Write-Warning ('WLAN service: ' + $_.Exception.Message) }
}
```

## 5. Wi-Fi still missing — missing driver / hardware check

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer, Model
Get-PnpDevice -PresentOnly | Where-Object { $_.Problem -ne 0 -or $_.FriendlyName -match 'Network Controller|Wi[\s-]?Fi|WLAN|Wireless|802\.11' } | Format-Table Class, FriendlyName, Status, Problem -AutoSize
netsh wlan show drivers
```

## 6. Check Airplane mode / Wi-Fi settings

```powershell
Start-Process 'ms-settings:network-airplanemode'
Start-Process 'ms-settings:network-wifi'
Start-Process 'devmgmt.msc'
```

## Result / error meaning

| Result | Meaning / next step |
|---|---|
| Up / Disconnected | Adapter enabled; Disconnected means not connected. |
| Disabled / code 22 | Disabled adapter/device; authorized repair above. |
| Code 28 | Missing driver; IT must supply the correct offline driver. |
| Code 10 / 43 | Device or driver fault; ask IT. |
| No wireless interface / no adapter | Wi-Fi hardware may be absent, disabled in firmware, or undetected; ask IT. |
| Hardware radio off / software radio off | Check physical switch or Airplane mode, if permitted. |
| Access denied / policy blocked | Stop; contact college IT. |
| Ethernet only | Removing the cable does not create a Wi-Fi adapter. |

No Ethernet disable, network reset, driver removal, registry edits or policy bypass. No automatic connection to a Wi-Fi network. A desktop without Wi-Fi hardware cannot gain Wi-Fi through PowerShell.

Validation: Microsoft command documentation checked; offline structural review only. No live Windows execution available; zero runtime errors cannot be guaranteed. Warnings report failures instead of hiding them.

References (not needed offline): https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows ; https://learn.microsoft.com/en-us/powershell/module/pnpdevice/enable-pnpdevice ; https://learn.microsoft.com/en-us/powershell/module/netadapter/enable-netadapter
