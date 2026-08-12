# 📥 Dashboard Files Guide

This document explains the files you can download and use to run the dashboard.

## Files to Download

### 1. **START_DASHBOARD.bat** (Windows Launcher)
**What it does:**
- Automatically checks all prerequisites (Python, Node.js, PostgreSQL)
- Creates Python virtual environment if needed
- Installs all dependencies (backend and frontend)
- Sets up the database automatically
- Starts both backend and frontend servers
- Opens the dashboard in your browser

**How to use:**
1. Download `START_DASHBOARD.bat` from the project root
2. Place it anywhere in your project folder (preferably the root)
3. **Double-click the .bat file**
4. Wait for setup to complete (may take 2-5 minutes first time)
5. Your browser will automatically open the dashboard
6. Two command windows will stay open in the background - leave them running!

**When you're done:**
- Close the command windows to stop the servers
- Or press Ctrl+C in either window to stop that specific server

### 2. **DASHBOARD_CONTROL_PANEL.html** (Control & Info Center)
**What it does:**
- Provides a beautiful control panel interface
- One-click access to the dashboard
- One-click access to the backend API
- Real-time server status monitoring (shows if backend/frontend are running)
- Quick access to documentation
- Troubleshooting guide
- Feature overview

**How to use:**
1. Download `DASHBOARD_CONTROL_PANEL.html` from the project root
2. Double-click the file to open in your browser
3. Click **"🚀 Open Dashboard"** to access your analytics
4. Use it as a central hub for all dashboard features

**Browser Requirements:**
- Works in any modern browser (Chrome, Firefox, Edge, Safari)
- No installation needed
- Completely local (runs in your browser)

## Step-by-Step Setup

### Option A: Automatic Setup (Recommended) ⭐

1. **Download the files:**
   - `START_DASHBOARD.bat` - from project root
   - `DASHBOARD_CONTROL_PANEL.html` - from project root

2. **Run the setup:**
   ```
   Double-click START_DASHBOARD.bat
   ```

3. **Wait for completion:**
   - It will check Python, Node.js, and PostgreSQL
   - Install dependencies automatically
   - Create and seed the database
   - Start both servers

4. **Access the dashboard:**
   - Browser opens automatically to http://localhost:3000
   - Or open `DASHBOARD_CONTROL_PANEL.html` manually
   - Click the blue "🚀 Open Dashboard" button

### Option B: Manual Setup (If needed)

**If START_DASHBOARD.bat doesn't work:**

1. **Setup Backend:**
   ```powershell
   cd backend
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r requirements.txt
   python setup_db.py
   python seed_from_excel.py
   python run.py
   ```

2. **Setup Frontend (in a new terminal):**
   ```powershell
   cd frontend
   npm install
   npm start
   ```

3. **Access:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000/api

## Prerequisites

Before using these files, make sure you have:

- **Python 3.9+** - https://www.python.org/downloads/
- **Node.js 18+** - https://nodejs.org/
- **PostgreSQL 12+** - https://www.postgresql.org/download/windows/

**Check if installed:**
```powershell
python --version
node --version
psql --version
```

## What the Files Do

### START_DASHBOARD.bat

```
┌─────────────────────────────────────────┐
│ START_DASHBOARD.bat                     │
├─────────────────────────────────────────┤
│ ✓ Check Prerequisites                   │
│   └─ Python, Node.js, PostgreSQL        │
│                                         │
│ ✓ Setup Backend                         │
│   └─ Virtual env, dependencies          │
│                                         │
│ ✓ Setup Frontend                        │
│   └─ Install npm packages               │
│                                         │
│ ✓ Setup Database                        │
│   └─ Create tables, seed data           │
│                                         │
│ ✓ Start Servers                         │
│   ├─ Backend on port 5000               │
│   └─ Frontend on port 3000              │
│                                         │
│ ✓ Open Dashboard                        │
│   └─ Browser to http://localhost:3000   │
└─────────────────────────────────────────┘
```

### DASHBOARD_CONTROL_PANEL.html

```
┌────────────────────────────────────────────┐
│ DASHBOARD_CONTROL_PANEL.html               │
├────────────────────────────────────────────┤
│ 📊 Status Information                      │
│   • 235 Students                           │
│   • PostgreSQL Database                    │
│   • Ready to Start Status                  │
│                                            │
│ 🚀 Quick Action Buttons                    │
│   • Open Dashboard                         │
│   • Backend API                            │
│   • Documentation                          │
│                                            │
│ 📡 Server Status Monitoring                │
│   • Frontend Status (Real-time)            │
│   • Backend Status (Real-time)             │
│                                            │
│ 📖 Features & Documentation                │
│   • Quick start guide                      │
│   • API endpoints                          │
│   • Troubleshooting                        │
│   • Project info                           │
└────────────────────────────────────────────┘
```

## Accessing Your Dashboard

### Via Browser Directly
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:5000/api

### Via Control Panel
1. Open `DASHBOARD_CONTROL_PANEL.html`
2. Click **"🚀 Open Dashboard"**
3. Or click **"🔧 Backend API"** for raw data

## Dashboard Features

### Main Dashboard
- 📊 Total students & active count
- 📈 Average percentage & GPA
- 🎓 Performance level distribution
- ⚠️ Risk assessment breakdown
- 📋 Grade distribution
- 📝 Marks breakdown by component
- 🔢 Overall metrics table

### At-Risk Students Page
- Filter by risk level (High, Medium, Low)
- Detailed student information
- Academic metrics visualization
- Risk factors identification
- Intervention recommendations
- Pagination support

## Troubleshooting

### "Command not found" Error
- **Solution:** Python/Node.js not in PATH
- Add them during installation or add manually to System Environment Variables
- Restart command prompt/PowerShell

### "Port already in use"
- **Solution:** Close other applications using ports 3000 or 5000
- Or modify the ports in the code

### Database errors
- **Solution:** Make sure PostgreSQL service is running
- Windows: `Services.msc` → Look for "postgresql"
- Or: `net start postgresql-x64-15`

### Frontend won't load
- Check Backend window for errors
- Look at browser console (F12 → Console)
- Verify API is running: http://localhost:5000/api/health

### Data not showing up
- Check if database was seeded: `Backend window`
- Should see: "✓ Database setup complete"
- If not, run: `python seed_from_excel.py` manually

## File Locations

```
MTSU_Student_analysis/
├── START_DASHBOARD.bat              ← Download & run this
├── DASHBOARD_CONTROL_PANEL.html     ← Download & open this
├── POSTGRESQL_SETUP.md              ← Database setup guide
├── QUICK_START.md                   ← Quick reference
├── README.md                        ← Full documentation
├── DEVELOPMENT.md                   ← Development guide
├── DEPLOYMENT.md                    ← Production deployment
├── backend/
│   ├── run.py
│   ├── setup_db.py
│   ├── seed_from_excel.py
│   ├── requirements.txt
│   └── ...
└── frontend/
    ├── package.json
    ├── src/
    └── ...
```

## Getting Help

### Documentation Files
- **QUICK_START.md** - Fast setup (no detail)
- **POSTGRESQL_SETUP.md** - Database configuration details
- **DEVELOPMENT.md** - Development environment setup
- **DEPLOYMENT.md** - Production deployment
- **README.md** - Complete documentation

### Support
- Check the troubleshooting sections in the documentation
- Review error messages in the command windows
- Check browser console for frontend errors (F12)
- Look at Backend window for API errors

## Next Steps

1. ✅ **Download the files:**
   - `START_DASHBOARD.bat`
   - `DASHBOARD_CONTROL_PANEL.html`

2. ✅ **Run setup:**
   - Double-click `START_DASHBOARD.bat`
   - Wait for completion

3. ✅ **Open dashboard:**
   - Automatically opens in browser
   - Or open `DASHBOARD_CONTROL_PANEL.html`

4. ✅ **Explore your data:**
   - 235 students loaded automatically
   - Visualizations updated in real-time
   - Filter and analyze performance

5. 🚀 **Deploy to production:**
   - See DEPLOYMENT.md for Docker & cloud setup
   - Share with stakeholders
   - Continuous monitoring

## Performance Tips

- **Keep START_DASHBOARD.bat running** while using the dashboard
- Close the windows to stop servers
- First load takes longer (npm/pip packages compiling)
- Reload browser if any issues
- Check "Network" tab in browser DevTools for API calls

## Security Notes

⚠️ **Development Setup:**
- This setup is for local development only
- Not suitable for production without configuration changes
- Passwords and secrets should be in environment variables
- See DEPLOYMENT.md for production-ready setup

## Data Information

- **Source:** `C:\Users\mahen\Downloads\archive\Univeristy_Results.xls`
- **Records:** 235 students
- **Sheets:** Sessional marks, Final exam marks, Grades
- **Automatically loaded** by `seed_from_excel.py`

## Questions?

Refer to the included documentation files or check the GitHub repository:
https://github.com/Mp9Z/MTSU_Student_analysis

---

**Ready to analyze? Download the files and run START_DASHBOARD.bat!** 🚀📊
