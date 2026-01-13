param(
    [string]$venvName = ".venv"
)

python -m venv $venvName
if (Test-Path "$venvName\Scripts\Activate.ps1") {
    Write-Host "Activating $venvName and installing requirements..."
    & "$venvName\Scripts\Activate.ps1"
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    Write-Host "Done. Activate with: .\$venvName\Scripts\Activate.ps1"
} else {
    Write-Error "Failed to create virtual environment. Ensure 'python' is on PATH."
}
