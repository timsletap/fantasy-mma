# How to Start the MMA Fantasy Platform

## 🚀 Fastest Way to Get Running

### Windows:
```powershell
.\start.bat
```

### Mac/Linux:
```bash
./start.sh
```

**That's all!** Then visit: http://localhost:8000/docs

---

## What Happens When You Run Start Script?

1. ✅ Activates virtual environment
2. ✅ Sets up SQLite database
3. ✅ (Optional) Scrapes sample data
4. ✅ Starts the API server
5. ✅ Shows you the URLs

---

## Manual Steps (If You Prefer)

### Step 1: Activate Environment
```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### Step 2: Setup Database
```bash
python setup_db.py
```

### Step 3: Start API
```bash
python run.py
```

---

## What You Get

After running, you'll have:

- ✅ **API Server**: http://localhost:8000
- ✅ **Interactive Docs**: http://localhost:8000/docs
- ✅ **Health Check**: http://localhost:8000/health
- ✅ **Database**: `mma_fantasy.db` (SQLite file)

---

## First Time Setup

If this is your first time:

```bash
# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Now run the start script
.\start.bat  # Windows
./start.sh   # Mac/Linux
```

---

## Testing It Works

1. **Check API is running**: 
   Open http://localhost:8000/docs in browser

2. **Try an endpoint**:
   - Click "GET /health"
   - Click "Try it out"
   - Click "Execute"
   - See the response!

3. **Add data** (optional):
   ```bash
   python src/main.py
   ```

---

## Common Questions

**Q: Do I need Docker?**  
A: No! Uses SQLite locally.

**Q: Do I need PostgreSQL?**  
A: No! SQLite is included in Python.

**Q: Do I need Redis?**  
A: No! Caching is optional for local dev.

**Q: What port does it use?**  
A: Port 8000 for the API.

**Q: Can I change the port?**  
A: Yes! Edit `run.py` or use: `uvicorn src.api.main:app --port 8001`

---

## What's Different from Docker Setup?

- ❌ No Docker containers
- ❌ No docker-compose
- ✅ SQLite instead of PostgreSQL (works the same)
- ✅ No Redis (caching optional)
- ✅ One command to start
- ✅ Simpler, faster

---

## Troubleshooting

### "Python not found"
Install Python 3.11+ from python.org

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Port 8000 in use"
```bash
python run.py --port 8001
```

### "Database locked"
Delete `mma_fantasy.db` and run `python setup_db.py` again

---

## Next Steps After Starting

1. ✅ API is running - explore http://localhost:8000/docs
2. ✅ (Optional) Install Node.js for frontend
3. ✅ (Optional) Run frontend: `cd frontend && npm install && npm run dev`
4. ✅ Start developing!

---

## Summary

**To Run**:
```bash
.\start.bat  # Windows
./start.sh   # Mac/Linux
```

**To Access**:
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

**That's it!** 🎉

