# How to Start the Backend Server

## ✅ **CORRECT WAY** (Use this):

```bash
cd backend
python start_server.py
```

This script automatically:
- Sets the correct Python path
- Loads environment variables
- Starts the server on port 8000

## ❌ **WRONG WAY** (Don't use this):

```bash
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

This will fail with "ModuleNotFoundError: No module named 'app'"

## 🔧 **Alternative Method**:

If you prefer using uvicorn directly:

```bash
cd backend
set PYTHONPATH=src
python -m uvicorn app.main:app --reload --port 8000
```

Or on PowerShell:

```powershell
cd backend
$env:PYTHONPATH="src"
python -m uvicorn app.main:app --reload --port 8000
```

## 📝 **Note about OpenAI API Key**:

If you see this error:
```
ERROR: You exceeded your current quota, please check your plan and billing
```

The system will automatically fall back to the enhanced static chatbot, which still provides:
- Natural language understanding
- Task creation, updating, completion
- Conversational responses
- All task management features

To use OpenAI again, update your API key in `backend/.env`:
```
OPENAI_API_KEY=your-new-api-key-here
```