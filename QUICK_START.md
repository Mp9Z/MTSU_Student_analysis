# Quick Start Guide

Get the MTSU Student Analytics Dashboard running in minutes!

## Prerequisites

- Windows 10/11 or Linux/Mac
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+

## Installation (Windows)

### Step 1: One-Time Database Setup

```powershell
# Create PostgreSQL database
psql -U postgres -c "CREATE DATABASE mtsu_student_analytics;"

# Or follow detailed guide: See POSTGRESQL_SETUP.md
```

### Step 2: Backend Setup

```powershell
cd backend

# Create virtual environment
python -m venv .venv

# Activate environment
.\.venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Setup database and load data
python setup_db.py
python seed_from_excel.py
```

Expected output:
```
✓ Database tables created successfully
✓ 235 students loaded from Excel
✓ Performance statistics calculated
```

### Step 3: Frontend Setup

```powershell
cd ../frontend

# Install Node dependencies
npm install

# Build Tailwind CSS
npm run build:css
```

### Step 4: Start the Application

#### Terminal 1 - Backend:
```powershell
cd backend
.\.venv\Scripts\Activate
python run.py
```

Expected output:
```
 * Running on http://0.0.0.0:5000
 * WARNING in app.run_simple(): This is a development server...
```

#### Terminal 2 - Frontend:
```powershell
cd frontend
npm start
```

Expected output:
```
webpack compiled with warnings
> 95% done
Local:   http://localhost:3000
```

### Step 5: Access Dashboard

Open your browser and navigate to: **http://localhost:3000**

## What You'll See

### Dashboard Tab
- **📊 Key Metrics**: Total students, active students, average percentage, average GPA, high-risk count
- **Performance Distribution**: Pie chart showing Excellent/Good/Average/Poor students
- **Risk Levels**: Distribution of students by risk level
- **Grade Distribution**: Bar chart of grades (A, B+, B, C, F)
- **Marks Breakdown**: Average marks by component (Quiz, Assignment, Mid-Term, Final)

### At-Risk Students Tab
- Filter students by risk level: High, Medium, Low
- View detailed metrics for each student:
  - Percentage and GPA
  - Sessional marks breakdown (Quiz, Assignment, Mid-Term)
  - Final exam marks
  - Performance level
  - Risk factors identified
  - Recommendations for intervention

## API Endpoints

Backend runs on: `http://localhost:5000/api`

### Key Endpoints

**Dashboard & KPIs:**
- `GET /api/dashboard/kpis` - Overall KPIs
- `GET /api/analytics/performance-metrics` - Performance statistics
- `GET /api/analytics/performance-distribution` - Distribution by level
- `GET /api/analytics/risk-distribution` - Distribution by risk

**Students:**
- `GET /api/students` - List all students
- `GET /api/students/<id>` - Get student details
- `GET /api/analytics/students-by-performance?level=excellent` - Filter by performance
- `GET /api/analytics/at-risk-students-enhanced?level=high` - Filter by risk

**Analytics:**
- `GET /api/analytics/top-performers?limit=10` - Top 10 students
- `GET /api/analytics/marks-breakdown` - Average marks by component

## Project Structure

```
MTSU_Student_analysis/
├── backend/
│   ├── app/
│   │   ├── __init__.py         # Flask app factory
│   │   ├── config.py           # Configuration
│   │   ├── models/             # Database models
│   │   ├── routes/             # API endpoints
│   │   └── utils/              # Utilities
│   ├── run.py                  # Start backend
│   ├── setup_db.py             # Create database
│   ├── seed_from_excel.py      # Load data from Excel
│   └── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx   # Main dashboard
│   │   │   └── AtRiskStudents.tsx  # At-risk list
│   │   ├── components/         # React components
│   │   ├── utils/              # Utilities (API client)
│   │   └── App.tsx             # Main React app
│   ├── package.json            # Node dependencies
│   └── public/                 # Static files
│
├── data/                       # Data folder
├── docs/                       # Documentation
├── POSTGRESQL_SETUP.md         # Database setup guide
└── README.md                   # Full documentation
```

## Troubleshooting

### Backend won't start

```
ConnectionRefusedError: [Errno 10061] No connection could be made
```

**Solution**: PostgreSQL not running
```powershell
# Windows: Start PostgreSQL service
net start postgresql-x64-15

# WSL: Start PostgreSQL service
sudo service postgresql start
```

### Database doesn't exist

```
FATAL: database "mtsu_student_analytics" does not exist
```

**Solution**: Create database
```powershell
psql -U postgres -c "CREATE DATABASE mtsu_student_analytics;"
```

### Port 3000 already in use

```powershell
# Find process on port 3000
netstat -ano | findstr :3000

# Kill the process
taskkill /PID <PID> /F

# Or use different port
PORT=3001 npm start
```

### Module not found errors

```powershell
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
npm run build:css
```

## Data

- **Source**: `C:\Users\mahen\Downloads\archive\Univeristy_Results.xls`
- **Students**: 235 total
- **Sheets**: 
  - Sessional: Quiz, Assignments, Mid-Term marks
  - Final: Final exam marks, grades, GPA

### KPI Calculation

Students are flagged as "at-risk" based on:
1. **Percentage < 50%**: High risk
2. **Percentage 50-60%**: Medium risk
3. **GPA < 2.0**: High risk
4. **Final exam marks < 30**: High risk
5. **Low sessional marks**: Medium risk

## Development

### Backend Development
- Language: Python 3.9+
- Framework: Flask
- Database: PostgreSQL
- ORM: SQLAlchemy

### Frontend Development
- Language: TypeScript
- Framework: React
- Styling: Tailwind CSS
- Charts: Recharts

### Adding New Features

1. Backend:
   - Add API endpoint in `backend/app/routes/__init__.py`
   - Update models in `backend/app/models/__init__.py` if needed

2. Frontend:
   - Create component in `frontend/src/components/`
   - Add page in `frontend/src/pages/`
   - Call API using `api.ts` utility

## Testing

```powershell
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for Docker and production setup instructions.

## Support

- Full documentation: [README.md](README.md)
- Database setup: [POSTGRESQL_SETUP.md](POSTGRESQL_SETUP.md)
- Development guide: [DEVELOPMENT.md](DEVELOPMENT.md)
- Deployment guide: [DEPLOYMENT.md](DEPLOYMENT.md)

## Next Steps

1. ✅ Install and run the application
2. 📊 Explore the dashboard with your data
3. 🎓 Customize KPI thresholds if needed
4. 🚀 Deploy to production (see DEPLOYMENT.md)
5. 📈 Add more students or data as needed

---

**Happy analyzing! 📚📊**
