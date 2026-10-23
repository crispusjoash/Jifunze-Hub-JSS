param(
  [Parameter(Mandatory)][string]$Prompt,     # what to draw (style guide text is prepended by the caller)
  [Parameter(Mandatory)][string]$Target,     # absolute .png path Antigravity must save to
  [int]$TimeoutSec = 180,
  [switch]$NewChat                           # open a fresh agent chat first (recommended for the first image of a batch)
)
# Drives the OPEN Antigravity IDE window: focus -> (new chat) -> paste prompt -> Enter -> wait for the PNG.
# Takes over keyboard/mouse for the duration. Coordinates are for a 1600x900 screen with the agent panel docked right;
# check test_screenshots/ag0.png if the layout differs. Restores the previous clipboard text.
Add-Type -AssemblyName System.Windows.Forms
Add-Type @'
using System; using System.Runtime.InteropServices;
public class AGI { [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y); [DllImport("user32.dll")] public static extern void mouse_event(uint f,uint dx,uint dy,uint d,UIntPtr e);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int c); [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
 public static void Click(int x,int y){ SetCursorPos(x,y); System.Threading.Thread.Sleep(150); mouse_event(2,0,0,0,UIntPtr.Zero); mouse_event(4,0,0,0,UIntPtr.Zero); } }
'@
$win = Get-Process | Where-Object { $_.ProcessName -eq 'Antigravity IDE' -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $win) { throw 'Antigravity IDE is not running' }
New-Item -ItemType Directory -Force (Split-Path $Target) | Out-Null; Remove-Item $Target -ErrorAction SilentlyContinue
$full = "Use your generate_image tool (do NOT write code, SVG or HTML) to create one image: $Prompt Save the resulting PNG to this exact path (create folders if needed): $Target"
$old = $null; try { $old = Get-Clipboard -Raw } catch {}
try {
  Set-Clipboard -Value $full
  if ([AGI]::IsIconic($win.MainWindowHandle)) { [AGI]::ShowWindow($win.MainWindowHandle, 9) | Out-Null }
  [AGI]::SetForegroundWindow($win.MainWindowHandle) | Out-Null; Start-Sleep 1
  if ($NewChat) { [AGI]::Click(1482, 53); Start-Sleep 1.5 }
  [AGI]::Click(1440, 773); Start-Sleep 0.8
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep 1
  [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
} finally { Start-Sleep 1; if ($null -ne $old) { Set-Clipboard -Value $old } }
$t0 = Get-Date
while (((Get-Date) - $t0).TotalSeconds -lt $TimeoutSec) { if (Test-Path $Target) { Start-Sleep 2; "ready: $Target ({0:N0} bytes)" -f (Get-Item $Target).Length; exit 0 }; Start-Sleep 3 }
Write-Error "timed out waiting for $Target (check the Antigravity window; the image may be in ~\.gemini\antigravity\brain)"; exit 1
