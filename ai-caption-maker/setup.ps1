# One-shot setup for Caption Maker (Windows / PowerShell).
# Run from the repo root:  powershell -ExecutionPolicy Bypass -File setup.ps1

Write-Host "==> Caption Maker setup"

$missing = $false
function Check($name, $where) {
    if (Get-Command $name -ErrorAction SilentlyContinue) {
        Write-Host "  [ok] $name"
    } else {
        Write-Host "  [x] $name not found - please install it ($where)"
        $script:missing = $true
    }
}
Check "python" "https://www.python.org/downloads/"
Check "node"   "https://nodejs.org/"
Check "ffmpeg" "https://ffmpeg.org/download.html"
if ($missing) {
    Write-Host "Install the missing tools above, then re-run setup.ps1"
    exit 1
}

Write-Host "==> Installing Python deps (faster-whisper)"
python -m pip install -r requirements.txt

Write-Host "==> Installing Remotion deps (this may take a minute)"
Push-Location remotion
npm install
Pop-Location

Write-Host ""
Write-Host "Done! Try it on the bundled sample:"
Write-Host '  node render.mjs samples/demo.mp4 --transcript samples/demo.json --style karaoke'
