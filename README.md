# 📊 Student Performance Analysis: Improving Retention & Early Intervention

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458.svg?logo=pandas)](https://pandas.pydata.org/)
[![React](https://img.shields.io/badge/React-18-20232A.svg?logo=react)](https://react.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12%2B-336791.svg?logo=postgresql)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

### 📋 Project
Objective
The goal of this project was to analyze academic performance data for 450+ students to identify at-risk students, understand attendance and grade patterns, and improve intervention strategies before performance declines.

### 💡 Business Context
The university had a large academic dataset spread across multiple course sections, terms, and student cohorts. The main challenge was to clean the data, detect patterns, and build a clear dashboard to understand which students needed support most urgently. This helps faculty and advisors act earlier instead of reacting too late.

### 🛠️ Tools & Techniques
* Python (Pandas, NumPy): Used for data cleaning, feature engineering, and performance analysis.
* PostgreSQL & SQL: Used to organize student, course, and attendance records for structured analysis.
* Excel / CSV Data Review: Used to validate raw academic data and identify inconsistencies.
* React + Recharts: Used to build an interactive dashboard for KPI tracking and risk visualization.
* Statistical Analysis: Used to evaluate GPA, attendance, assignment completion, and failing-grade patterns.

### 📊 Key Insights & Recommendations
* GPA and attendance are the strongest signals of academic risk, especially when they fall below expected thresholds.
* Students with repeated missing assignments and low recent assessment scores show a clear pattern of decline.
* Risk is concentrated in a subset of course sections and student groups, making early intervention more effective.
* Recommendation: prioritize students with both low attendance and weak recent grades for advisor outreach and academic support.
* Recommendation: focus interventions on the course sections with the highest number of at-risk students rather than treating every student the same.
* Recommendation: use the dashboard to monitor trends weekly so support can be triggered before students fall further behind.

### 📈 Dashboard Highlights
* Total students and active enrollment overview
* Average GPA and attendance tracking
* At-risk student counts by level
* Grade and assignment completion trends
* Student-level performance summaries
* Early-warning indicators for academic intervention

### 🧩 Project Structure
```text
MTSU_Student_analysis/
├── backend/
│   ├── app/
│   ├── requirements.txt
│   ├── run.py
│   ├── seed.py
│   └── setup_db.py
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── tsconfig.json
├── data/
├── docs/
├── .github/
├── README.md
├── DEVELOPMENT.md
├── DEPLOYMENT.md
├── PROJECT_SUMMARY.md
├── FILES_GUIDE.md
├── QUICK_START.md
├── install-dependencies.bat
├── start-backend.bat
├── start-frontend.bat
├── START_DASHBOARD.bat
├── DASHBOARD_CONTROL_PANEL.html
├── examine_data.py
├── examine_sheets.py
├── setup.py
├── LICENSE
└── .gitignore
```

### 🚀 Quick Start
```bash
# Install dependencies
install-dependencies.bat

# Or manual setup
cd backend
python -m pip install -r requirements.txt
python run.py

cd ../frontend
npm install
npm start
```

Open:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

### ✅ Repository Status
This project is structured as a complete academic analytics and dashboard repository, ready for local execution, classroom use, and presentation.

### 📜 License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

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
