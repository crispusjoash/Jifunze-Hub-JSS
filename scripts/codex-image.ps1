param(
  [Parameter(Mandatory)][string]$Prompt,
  [Parameter(Mandatory)][string]$Target,
  [int]$TimeoutSec = 300,
  [switch]$NewChat,
  [string]$RefImage = ''                     # optional reference picture pasted into the chat before the prompt (run with powershell -STA)
)
# Drives the OPEN Codex desktop app (process "ChatGPT"): focus -> (new chat) -> paste -> Enter -> wait for the PNG.
# Coordinates assume a 1600x900 screen with the Codex window maximised (see test_screenshots/cx0.png).
# Takes over keyboard and mouse while it runs; restores the previous clipboard text afterwards.
Add-Type -AssemblyName System.Windows.Forms
Add-Type @'
using System; using System.Runtime.InteropServices;
public class CXI { [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y); [DllImport("user32.dll")] public static extern void mouse_event(uint f,uint dx,uint dy,uint d,UIntPtr e);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int c); [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
 public static void Click(int x,int y){ SetCursorPos(x,y); System.Threading.Thread.Sleep(150); mouse_event(2,0,0,0,UIntPtr.Zero); mouse_event(4,0,0,0,UIntPtr.Zero); } }
'@
$win = Get-Process -Name ChatGPT -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $win) { throw 'Codex (ChatGPT) window not found' }
New-Item -ItemType Directory -Force (Split-Path $Target) | Out-Null; Remove-Item $Target -ErrorAction SilentlyContinue
$full = "Use your built-in image generation tool (do NOT write code, SVG or HTML) to create one image. $Prompt Save the PNG to this exact path (create folders if needed): $Target . Tell me the final file path."
$old = $null; try { $old = Get-Clipboard -Raw } catch {}
try {
  Set-Clipboard -Value $full
  if ([CXI]::IsIconic($win.MainWindowHandle)) { [CXI]::ShowWindow($win.MainWindowHandle, 9) | Out-Null }
  [CXI]::SetForegroundWindow($win.MainWindowHandle) | Out-Null; Start-Sleep 1
  if ($NewChat) { [CXI]::Click(122, 112); Start-Sleep 2; [CXI]::Click(578, 766) } else { [CXI]::Click(800, 766) }
  Start-Sleep 1
  if ($RefImage) {
    Add-Type -AssemblyName System.Drawing
    $img = [System.Drawing.Image]::FromFile($RefImage); [System.Windows.Forms.Clipboard]::SetImage($img); $img.Dispose()
    [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep 3
    Set-Clipboard -Value $full; Start-Sleep 0.5
  }
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep 1; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
} finally { Start-Sleep 1; if ($null -ne $old) { Set-Clipboard -Value $old } }
$t0 = Get-Date
while (((Get-Date) - $t0).TotalSeconds -lt $TimeoutSec) { if (Test-Path $Target) { Start-Sleep 2; "ready: $Target ({0:N0} bytes, {1:N0}s)" -f (Get-Item $Target).Length, ((Get-Date) - $t0).TotalSeconds; exit 0 }; Start-Sleep 3 }
Write-Error "timed out waiting for $Target"; exit 1
