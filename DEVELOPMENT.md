# Development Guide

## Local Development Setup

### Prerequisites
- Python 3.9+ ([Download](https://www.python.org/downloads/))
- Node.js 18+ ([Download](https://nodejs.org/))
- PostgreSQL 12+ ([Download](https://www.postgresql.org/download/))

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/MTSU_Student_analysis.git
cd MTSU_Student_analysis
```

### Step 2: Set Up PostgreSQL Database

**Windows:**
1. Install PostgreSQL
2. Open pgAdmin (comes with PostgreSQL)
3. Create a new database named `mtsu_student_analytics`
4. Set password to `postgres` (or update `.env` file accordingly)

**macOS/Linux:**
```bash
createdb mtsu_student_analytics
```

### Step 3: Set Up Backend

**Option A: Automatic Setup (Windows)**
```bash
install-dependencies.bat
```

**Option B: Manual Setup**

1. Navigate to backend:
   ```bash
   cd backend
   ```

2. Copy environment file:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` if needed (update PostgreSQL credentials)

4. Install Python dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

5. Seed sample data:
   ```bash
   python seed.py
   ```

6. Start development server:
   ```bash
   python run.py
   ```
   
   Backend will be available at: `http://localhost:5000`

### Step 4: Set Up Frontend

In a new terminal:

1. Navigate to frontend:
   ```bash
   cd frontend
   ```

2. Copy environment file:
   ```bash
   cp .env.example .env.local
   ```

3. Install Node dependencies:
   ```bash
   npm install
   ```

4. Start development server:
   ```bash
   npm start
   ```
   
   Frontend will automatically open at: `http://localhost:3000`

## Quick Commands

### Backend Commands
```bash
cd backend

# Run development server
python run.py

# Seed database
python seed.py

# Run tests
pytest

# Lint code
pylint app/
```

### Frontend Commands
```bash
cd frontend

# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test

# Lint code
npm run lint

# Format code
npm run format
```

## API Documentation

### Base URL
`http://localhost:5000/api`

### Key Endpoints

#### Students
- `GET /students` - List all students
- `GET /students/<id>` - Get student details
- `POST /students` - Create new student

Example:
```bash
curl -X GET http://localhost:5000/api/students
```

#### Dashboard
- `GET /dashboard/kpis` - Get KPI metrics
- `GET /dashboard/at-risk-students?level=high` - Get at-risk students
- `GET /dashboard/attendance-summary` - Get attendance stats

#### Risk Assessment
- `POST /risk-assessment/calculate` - Calculate student risk

Example:
```bash
curl -X POST http://localhost:5000/api/risk-assessment/calculate \
  -H "Content-Type: application/json" \
  -d '{"student_id": "A1000001", "course_id": "course_id_here"}'
```

## Docker Setup

### Using Docker Compose
```bash
# Build and start all services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Access services
# Frontend: http://localhost:3000
# Backend: http://localhost:5000
# PostgreSQL: localhost:5432
```

## Troubleshooting

### Backend Issues

**"ModuleNotFoundError: No module named 'flask'"**
- Solution: `python -m pip install -r requirements.txt`

**"Connection refused to PostgreSQL"**
- Check PostgreSQL is running
- Verify credentials in `.env` file
- Create database: `createdb mtsu_student_analytics`

**Port 5000 already in use**
- Solution: `python run.py --port=5001`

### Frontend Issues

**"npm: command not found"**
- Install Node.js from https://nodejs.org/

**"Port 3000 already in use"**
- Solution: `PORT=3001 npm start`

### Database Issues

**"FATAL: database 'mtsu_student_analytics' does not exist"**
- Create database: `createdb mtsu_student_analytics`

**"FATAL: role 'postgres' does not exist"**
- Check PostgreSQL user and password in `.env`

## Code Quality

### Python Code Style
```bash
cd backend

# Check style
pylint app/

# Auto-format
pip install black
black app/
```

### JavaScript/TypeScript
```bash
cd frontend

# Lint
npm run lint

# Format
npm run format
```

## Git Workflow

### Feature Development
```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git commit -m "feat: add my feature"

# Push and create PR
git push origin feature/my-feature
```

### Conventional Commits
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `style:` - Code style (no logic change)
- `refactor:` - Code refactoring
- `test:` - Tests
- `chore:` - Build/dependencies

## Testing

### Backend Tests
```bash
cd backend
pip install pytest pytest-cov
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Performance Tips

1. **Frontend**
   - Use React DevTools browser extension
   - Check Network tab in browser DevTools
   - Monitor bundle size: `npm run build`

2. **Backend**
   - Monitor query performance with SQLAlchemy logging
   - Use pagination for large datasets
   - Cache frequently accessed data

## Environment Variables

### Backend (.env)
```
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:password@localhost:5432/mtsu_student_analytics
JWT_SECRET_KEY=your-jwt-secret
```

### Frontend (.env.local)
```
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENV=development
```

## IDE Setup

### VS Code Extensions (Recommended)
- Python
- Pylance
- ES7+ React/Redux/React-Native snippets
- Tailwind CSS IntelliSense
- PostgreSQL
- Thunder Client (API testing)

### PyCharm
- Configure interpreter: Settings → Project → Python Interpreter
- Mark `app/` as Sources Root

## Useful Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Recharts Documentation](https://recharts.org/)
- [Tailwind CSS](https://tailwindcss.com/)

## Support

For issues or questions:
1. Check this guide first
2. Search [GitHub Issues](https://github.com/your-username/MTSU_Student_analysis/issues)
3. Create a new issue with details and steps to reproduce
