# Opens the live product pages in the default browser so the rendered Superhive
# button state can be inspected manually. No hardcoded browser executable path.
foreach ($p in @('sheetfab', 'splitforge')) {
  $url = 'https://kyliantewarie.github.io/toolform-site/products/' + $p + '.html'
  Write-Output ('Opening ' + $url + ' — check the Superhive button state in the browser.')
  Start-Process $url
}
