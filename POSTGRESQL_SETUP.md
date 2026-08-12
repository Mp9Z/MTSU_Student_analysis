# PostgreSQL Setup Guide

This guide helps you set up PostgreSQL for the MTSU Student Analytics Dashboard.

## Prerequisites

Ensure you have the following installed:
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+ (follow the installation steps below if not installed)

## Step 1: Install PostgreSQL (Windows)

### Option A: Using Chocolatey (Recommended)
```powershell
# Run PowerShell as Administrator
choco install postgresql
```

### Option B: Manual Installation
1. Download PostgreSQL from https://www.postgresql.org/download/windows/
2. Run the installer (.exe file)
3. Follow the installation wizard:
   - Accept default installation path
   - Set password for 'postgres' user (remember this!)
   - Accept default port 5432
   - Select English locale

### Option C: Using Windows Subsystem for Linux (WSL)
```bash
# In WSL terminal
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo service postgresql start
```

## Step 2: Verify PostgreSQL Installation

```powershell
# Test PostgreSQL connection
psql -U postgres -c "SELECT version();"
```

If you get an error, make sure PostgreSQL is running or add it to your PATH.

## Step 3: Create Database and User

```powershell
# Connect to PostgreSQL
psql -U postgres

# In PostgreSQL prompt, run:
CREATE DATABASE mtsu_student_analytics;
CREATE USER mtsu_user WITH PASSWORD 'mtsu_password';
ALTER ROLE mtsu_user SET client_encoding TO 'utf8';
ALTER ROLE mtsu_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE mtsu_user SET default_transaction_deferrable TO on;
ALTER ROLE mtsu_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE mtsu_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE mtsu_student_analytics TO mtsu_user;
\q
```

Or run this command directly (no password prompt needed):

```powershell
psql -U postgres -c "CREATE DATABASE mtsu_student_analytics; CREATE USER mtsu_user WITH PASSWORD 'mtsu_password'; ALTER ROLE mtsu_user SET client_encoding TO 'utf8'; GRANT ALL PRIVILEGES ON DATABASE mtsu_student_analytics TO mtsu_user;"
```

## Step 4: Update Environment Variables

Create/Update `.env` file in the `backend` folder:

```env
# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/mtsu_student_analytics

# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
```

### For Custom Database Connection

If you created different credentials above, update the DATABASE_URL:

```env
DATABASE_URL=postgresql://mtsu_user:mtsu_password@localhost:5432/mtsu_student_analytics
```

## Step 5: Set Up Database Tables and Seed Data

### From the backend directory:

```powershell
cd backend

# Create virtual environment (if not already created)
python -m venv .venv
.\.venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Create database tables
python setup_db.py

# Seed data from Excel
python seed_from_excel.py
```

You should see output like:

```
Starting database seeding...
================================================================================
Reading Sessional data...
Reading Final data...
Processing Sessional sheet...
Loaded [X] students from Sessional sheet

Processing Final sheet...

================================================================================
DATABASE SEEDING COMPLETE!
================================================================================
Students Created: [X]
Students Updated: 0
Students Failed: [Y]
Total Students in Database: [X]

================================================================================
PERFORMANCE STATISTICS
================================================================================

Risk Levels:
  High Risk (needs immediate intervention): [X]
  Medium Risk (monitor closely): [X]
  Low Risk (watch for changes): [X]

Performance Levels:
  Excellent (80%+): [X]
  Good (70-79%): [X]
  Average (50-69%): [X]
  Poor (<50%): [X]

Overall Metrics:
  Average Percentage: XX.XX%
  Average GPA: X.XX
```

## Step 6: Verify Database Setup

Connect to your database to verify tables were created:

```powershell
psql -U postgres -d mtsu_student_analytics -c "\dt"
```

You should see tables like:
- students
- courses
- enrollments
- grades
- attendance
- etc.

## Troubleshooting

### "psql command not found"
- PostgreSQL may not be in your PATH
- Add it manually: `C:\Program Files\PostgreSQL\[version]\bin` to System Environment Variables
- Restart PowerShell/Command Prompt

### Connection refused on port 5432
- PostgreSQL service may not be running
- Windows: Start the PostgreSQL service from Services or `pg_ctl start -D "C:\Program Files\PostgreSQL\[version]\data"`
- WSL: `sudo service postgresql start`

### "database does not exist"
- Run the database creation script again
- Make sure you executed all the SQL commands in Step 3

### "permission denied for schema public"
- Run: `GRANT ALL ON SCHEMA public TO mtsu_user;`

### "FATAL: Ident authentication failed"
- Edit `pg_hba.conf` (usually in PostgreSQL data folder)
- Change `ident` to `md5` for local connections
- Restart PostgreSQL service

## Next Steps

After successful setup:

```powershell
# Terminal 1: Start Backend
cd backend
.\.venv\Scripts\Activate
python run.py

# Terminal 2: Start Frontend
cd frontend
npm start
```

Visit: http://localhost:3000

---

For more help, see [DEVELOPMENT.md](DEVELOPMENT.md) or [README.md](README.md)
