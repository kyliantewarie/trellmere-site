$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
foreach ($p in @('sheetfab', 'splitforge')) {
  $out = Join-Path $env:TEMP ($p + '_dom.html')
  & $edge --headless --disable-gpu --no-sandbox --virtual-time-budget=7000 --dump-dom ("https://kyliantewarie.github.io/toolform-site/products/" + $p + ".html") 2>$null | Out-File -FilePath $out -Encoding utf8
  $d = Get-Content $out -Raw -Encoding UTF8
  Write-Output ($p + ': pending=' + $d.Contains('Superhive — pending approval') + ' live=' + $d.Contains('Get it on Superhive'))
  $m = [regex]::Match($d, '<span class="btn btn-ghost btn-block is-disabled"[^>]*>[^<]*</span>')
  Write-Output ('  ' + $m.Value)
}
