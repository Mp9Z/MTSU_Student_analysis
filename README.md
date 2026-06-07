# MTSU Student Analytics & At-Risk Detection Dashboard

A comprehensive data-driven performance tracking system for monitoring 450+ students across multiple course sections with early-warning logic for at-risk student cohorts.

## ⚡ Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+

### Windows Users
1. **Install dependencies**: `install-dependencies.bat`
2. **Create PostgreSQL database**: `createdb mtsu_student_analytics`
3. **In one terminal - Backend**: `start-backend.bat`
4. **In another terminal - Frontend**: `start-frontend.bat`
5. **Open**: http://localhost:3000

### macOS/Linux Users
```bash
# Install dependencies
cd backend && python -m pip install -r requirements.txt && cd ..
cd frontend && npm install && cd ..

# Create database
createdb mtsu_student_analytics

# Terminal 1 - Backend
cd backend && python run.py

# Terminal 2 - Frontend
cd frontend && npm start

# Open browser
open http://localhost:3000
```

**For detailed setup instructions**, see [DEVELOPMENT.md](DEVELOPMENT.md)

---

## Project Overview

This application provides:
- **KPI Framework**: Track assignment completion, grade trends, and attendance patterns
- **Early-Warning System**: Identify at-risk students using ML-like drift detection
- **Automated Dashboards**: Real-time reporting and intervention tracking
- **Data Integrity**: Strict version control and reproducibility standards for academic data

## Tech Stack

### Backend
- Python 3.9+
- Flask REST API
- PostgreSQL
- SQLAlchemy ORM
- Pandas & NumPy for data processing

### Frontend
- React 18 with TypeScript
- Recharts for data visualization
- Tailwind CSS for styling
- Axios for API communication

## Project Structure

```
MTSU_Student_analysis/
├── backend/                 # Flask API
│   ├── app/
│   │   ├── models/         # Database models
│   │   ├── routes/         # API endpoints
│   │   ├── utils/          # Utilities (risk detection, data processing)
│   │   └── __init__.py     # App factory
│   ├── requirements.txt     # Python dependencies
│   └── run.py              # Entry point
├── frontend/               # React app
│   ├── src/
│   │   ├── components/     # Reusable UI components
│   │   ├── pages/          # Page components
│   │   ├── utils/          # Utilities (API calls)
│   │   └── App.tsx         # Main app
│   ├── package.json        # NPM dependencies
│   └── public/             # Static assets
├── data/                   # Sample data and datasets
├── docs/                   # Documentation
└── .github/                # GitHub workflows and configs
```

## Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. Run the development server:
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:5000/api`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env.local
   ```

4. Start the development server:
   ```bash
   npm start
   ```

The dashboard will be available at `http://localhost:3000`

## API Endpoints

### Students
- `GET /api/students` - Get all students
- `GET /api/students/<id>` - Get student details
- `POST /api/students` - Create a new student

### Dashboard
- `GET /api/dashboard/kpis` - Get key performance indicators
- `GET /api/dashboard/at-risk-students` - Get at-risk students
- `GET /api/dashboard/attendance-summary` - Get attendance statistics

### Risk Assessment
- `POST /api/risk-assessment/calculate` - Calculate student risk level

## Key Features

### KPI Tracking
- Total students and active enrollment
- Average GPA monitoring
- At-risk student counts (high/medium/low)
- Attendance rates and trends

### Risk Detection Algorithm
The system flags students as at-risk based on:
1. **GPA Threshold** - Below 2.0
2. **Attendance Rate** - Below 80%
3. **Missing Assignments** - More than 3
4. **Grade Performance** - Recent failing grades (< 60%)

Risk scoring:
- **High Risk** (Score ≥ 5): Immediate intervention needed
- **Medium Risk** (Score ≥ 3): Monitor closely
- **Low Risk** (Score ≥ 1): Watch for changes
- **No Risk** (Score < 1): Performing well

### Dashboard Views
- **Dashboard**: Overview of KPIs and risk distribution
- **At-Risk Students**: Detailed list of flagged students
- **Performance Metrics**: Individual student analytics

## Development

### Code Standards
- **Python**: PEP 8 style guide
- **JavaScript/TypeScript**: ESLint + Prettier
- **Git**: Conventional commits

### Running Tests

Backend:
```bash
cd backend
python -m pytest
```

Frontend:
```bash
cd frontend
npm test
```

### Building for Production

Backend:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Frontend:
```bash
npm run build
```

## Database Schema

### Core Tables
- **students**: Student records and metadata
- **courses**: Course information by section
- **enrollments**: Student-course relationships
- **grades**: Graded assignments and course grades
- **attendance**: Attendance records
- **assignments**: Course assignments and deadlines
- **submissions**: Student assignment submissions
- **risk_assessments**: Risk flags and assessment history

## Data Privacy

All student data is pseudonymized in development. Production should implement:
- FERPA compliance
- Data encryption at rest and in transit
- Access control and audit logging
- Regular data backups

## Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit your changes: `git commit -m "Add feature"`
3. Push to the branch: `git push origin feature/your-feature`
4. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues or questions, please open an issue on GitHub or contact the development team.

## Acknowledgments

Built during the Graduate Teaching Assistant role at Middle Tennessee State University (MTSU) to improve student success outcomes through data-driven early intervention.
