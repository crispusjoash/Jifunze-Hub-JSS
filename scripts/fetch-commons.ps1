param([Parameter(Mandatory)][string[]]$Names, [string]$OutDir = 'art\sourced', [string]$Log = 'art\licence-log.json')
# Downloads approved Wikimedia Commons files politely (pause between files, retry on 429), verifies each against the SHA-1 Commons
# reports, and records source page, author and licence in the licence log. Only files named in -Names are fetched.
$ua = 'ICTLearning-licence-check/0.1 (private educational project; contact crispusjoash@gmail.com)'
New-Item -ItemType Directory -Force $OutDir | Out-Null
$titles = ($Names | ForEach-Object { 'File:' + $_ }) -join '|'
$api = 'https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|size|sha1|extmetadata&iiextmetadatafilter=LicenseShortName|LicenseUrl|Artist&titles=' + [uri]::EscapeDataString($titles)
$r = Invoke-RestMethod -Uri $api -UserAgent $ua
$existing = @(); if (Test-Path $Log) { $existing = ConvertFrom-Json -InputObject (Get-Content $Log -Raw) }  # keep earlier entries (InputObject keeps the JSON array intact)
$entries = New-Object System.Collections.ArrayList; foreach ($e in $existing) { [void]$entries.Add($e) }
$failed = @()
foreach ($p in $r.query.pages.PSObject.Properties.Value) {
  $ii = $p.imageinfo[0]; $fn = $p.title.Substring(5) -replace ' ', '_'; $dest = Join-Path $OutDir $fn; $m = $ii.extmetadata
  $good = { (Test-Path $dest) -and ((Get-FileHash $dest -Algorithm SHA1).Hash.ToLower() -eq $ii.sha1) }
  $url = ($ii.url -split '\?')[0]
  for ($try = 1; $try -le 5 -and -not (& $good); $try++) {
    try { Invoke-WebRequest -Uri $url -UserAgent $ua -OutFile $dest -UseBasicParsing -ErrorAction Stop } catch { Start-Sleep (10 * $try) }
    Start-Sleep 4
  }
  if (& $good) {
    $author = (($m.Artist.value -replace '<[^>]+>', '') -replace '\s+', ' ').Trim(); $author = [regex]::Replace($author, '^(.+?)\1$', '$1')  # Commons repeats some author strings
    $entry = [pscustomobject]@{ file = ($dest -replace '\\', '/'); title = $p.title; source_page = 'https://commons.wikimedia.org/wiki/' + ($p.title -replace ' ', '_'); original_url = $url; author = $author; license = $m.LicenseShortName.value; license_url = $m.LicenseUrl.value; retrieved = (Get-Date -Format 'yyyy-MM-dd'); sha1_verified = $true; credit_required = ($m.LicenseShortName.value -notmatch 'CC0|Public domain') }
    $dup = $entries | Where-Object { $_.file -eq $entry.file }; if ($dup) { [void]$entries.Remove($dup) }; [void]$entries.Add($entry)
  } else { $failed += $fn; if (Test-Path $dest) { [System.IO.File]::Delete((Resolve-Path $dest).Path) } }
}
$entries | ConvertTo-Json -Depth 4 | Set-Content $Log -Encoding utf8
"verified and logged: $(@($entries).Count); failed: $($failed -join ', ')"
