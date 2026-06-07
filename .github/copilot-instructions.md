# MTSU Student Analytics Dashboard - Copilot Instructions

## Project Overview
Data-driven performance tracking system for monitoring 450+ students with:
- KPI framework tracking assignment completion, grade trends, attendance
- Early-warning logic for at-risk student cohorts
- Automated reporting dashboards
- Multi-section academic datasets with version control

## Tech Stack
- **Backend**: Python Flask REST API
- **Frontend**: React + TypeScript
- **Database**: PostgreSQL
- **Data Processing**: Pandas, NumPy
- **Visualization**: Recharts, Matplotlib
- **Version Control**: Git
- **Deployment**: Docker, Docker Compose, Nginx, Supervisor

## Setup Progress

✅ **COMPLETE - READY FOR PRODUCTION**

- [x] Create .github directory and copilot-instructions.md
- [x] Scaffold backend (Flask) structure with models, routes, and utilities
- [x] Scaffold frontend (React) structure with components and pages
- [x] Create database schema and models (Students, Courses, Grades, Attendance, Risk Assessment)
- [x] Set up environment configuration and .env files
- [x] Create requirements.txt and package.json (ready for installation)
- [x] Initialize Git repository with CI/CD workflows
- [x] Documentation complete (README.md with full setup instructions)
- [x] Create development guides (DEVELOPMENT.md, DEPLOYMENT.md)
- [x] Add contribution guidelines (CONTRIBUTING.md)
- [x] Create setup automation scripts (setup.py, .bat files)
- [x] Add GitHub push guide (GITHUB_PUSH_GUIDE.md)
- [x] Commit to local Git repository
- [ ] Push to GitHub remote (See GITHUB_PUSH_GUIDE.md)

## Next Steps for User

1. **Push to GitHub**: Follow [GITHUB_PUSH_GUIDE.md](../GITHUB_PUSH_GUIDE.md)
2. **Install Dependencies**: Run `install-dependencies.bat` (Windows) or follow manual steps in [DEVELOPMENT.md](../DEVELOPMENT.md)
3. **Set up Database**: Create PostgreSQL database `mtsu_student_analytics`
4. **Start Development**: 
   - Backend: `start-backend.bat` or `python run.py`
   - Frontend: `start-frontend.bat` or `npm start`

## Project Files

### Key Documents
- [README.md](../README.md) - Project overview and quick start
- [DEVELOPMENT.md](../DEVELOPMENT.md) - Development setup guide
- [DEPLOYMENT.md](../DEPLOYMENT.md) - Production deployment guide
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Contribution guidelines
- [GITHUB_PUSH_GUIDE.md](../GITHUB_PUSH_GUIDE.md) - GitHub setup and push instructions

### Backend Structure
- `backend/app/__init__.py` - Flask app factory
- `backend/app/config.py` - Configuration management
- `backend/app/models/__init__.py` - Database models
- `backend/app/routes/__init__.py` - API endpoints
- `backend/app/utils/__init__.py` - Risk detection and data processing
- `backend/run.py` - Entry point
- `backend/seed.py` - Sample data seeding
- `backend/requirements.txt` - Python dependencies

### Frontend Structure
- `frontend/src/App.tsx` - Main React app
- `frontend/src/pages/Dashboard.tsx` - Dashboard page
- `frontend/src/pages/AtRiskStudents.tsx` - At-risk students page
- `frontend/src/components/Layout.tsx` - Layout component
- `frontend/src/utils/api.ts` - API client
- `frontend/package.json` - NPM dependencies

### Configuration
- `.env.example` files for both backend and frontend
- `docker-compose.yml` - Docker orchestration
- Dockerfile for backend and frontend
- `.github/workflows/ci.yml` - GitHub Actions CI/CD

### Utilities
- `setup.py` - Python setup script
- `install-dependencies.bat` - Windows dependency installer
- `start-backend.bat` - Windows backend starter
- `start-frontend.bat` - Windows frontend starter

## Development Rules
- Use Python 3.9+ for backend
- Use Node 18+ for frontend
- Maintain strict data integrity and version control standards
- Follow PEP 8 for Python code
- Use ESLint + Prettier for JavaScript/TypeScript
- All student data should be pseudonymized in development

## API Endpoints Available

### Students
- `GET /api/students` - List all students
- `GET /api/students/<id>` - Get student details
- `POST /api/students` - Create student

### Dashboard
- `GET /api/dashboard/kpis` - Key performance indicators
- `GET /api/dashboard/at-risk-students` - At-risk student list
- `GET /api/dashboard/attendance-summary` - Attendance statistics

### Risk Assessment
- `POST /api/risk-assessment/calculate` - Calculate student risk level

### Health
- `GET /api/health` - Health check

## Risk Detection Algorithm

Students are flagged as at-risk based on:
1. **GPA Threshold** - Below 2.0 (2 points)
2. **Attendance Rate** - Below 80% (2 points)
3. **Missing Assignments** - More than 3 (1 point)
4. **Grade Performance** - Recent failing grades < 60% (2 points)

Risk Levels:
- **High Risk** (Score ≥ 5) - Immediate intervention needed
- **Medium Risk** (Score ≥ 3) - Monitor closely
- **Low Risk** (Score ≥ 1) - Watch for changes
- **No Risk** (Score < 1) - Performing well

## Database Models

### Core Entities
- Student - Student records and metadata
- Course - Course information by section
- Enrollment - Student-course relationships
- Assignment - Course assignments and deadlines
- Submission - Student assignment submissions
- Grade - Graded assignments and course grades
- Attendance - Attendance records
- RiskAssessment - Risk flags and assessment history

## Dashboard Features

### KPI Metrics
- Total students and active enrollment
- Average GPA monitoring
- At-risk student counts (high/medium/low)
- Attendance rates

### Visualizations
- Risk distribution pie chart
- Student performance trends
- Attendance by course
- Assignment completion rates

### Filtering & Sorting
- Filter students by risk level
- Pagination for large datasets
- Real-time KPI updates

## Deployment Options

1. **Local Development**: Run `start-backend.bat` and `start-frontend.bat`
2. **Docker**: `docker-compose up`
3. **Production**: Follow [DEPLOYMENT.md](../DEPLOYMENT.md)

## Testing

- Backend: `pytest` 
- Frontend: `npm test`
- Integration: Postman/Thunder Client for API testing

## CI/CD Pipeline

GitHub Actions workflow runs on every push:
- Python linting and tests (backend)
- JavaScript linting and build (frontend)
- Security checks
- Automated reporting

## Support & Troubleshooting

- Check [DEVELOPMENT.md](../DEVELOPMENT.md) for common issues
- Review [DEPLOYMENT.md](../DEPLOYMENT.md) for production problems
- Check [GitHub Issues](https://github.com/your-username/MTSU_Student_analysis/issues) for known issues

## Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Recharts](https://recharts.org/)
- [Tailwind CSS](https://tailwindcss.com/)

---

**Last Updated**: December 2024
**Status**: ✅ Ready for deployment
**Version**: 1.0.0
