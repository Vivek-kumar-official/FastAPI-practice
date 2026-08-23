# FastAPI Starter

Activate the virtual environment (PowerShell):

```powershell
.\env\Scripts\Activate.ps1
```

If you hit execution-policy errors:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\Activate.ps1
```

Install dependencies (already done):

```bash
pip install -r requirements.txt
```

Run the app:

```bash
uvicorn main:app --reload
```

Replace `main:app` with your module and app object if different.