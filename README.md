# chartbook

Instructions to create a reproducible Python virtual environment for this project.

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Quick automated setup (Windows PowerShell): run `create_venv.ps1` in this folder.

After activating, open VS Code, select the `.venv` interpreter from the status bar, then use the Interactive Window (Jupyter) to run `#%%` cells.
