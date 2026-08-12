import React, { useEffect, useState } from 'react';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import api from '../utils/api';

interface KPI {
  total_students: number;
  active_students: number;
  at_risk_high: number;
  at_risk_medium: number;
  average_gpa: number;
}

interface PerformanceMetrics {
  total_students: number;
  average_percentage: number;
  average_gpa: number;
  average_final_marks: number;
  average_sessional_marks: number;
  grade_distribution: {
    A: number;
    'B+': number;
    B: number;
    C: number;
    F: number;
  };
}

interface PerformanceDistribution {
  excellent: number;
  good: number;
  average: number;
  poor: number;
  total: number;
}

interface RiskDistribution {
  high: number;
  medium: number;
  low: number;
  none: number;
  total: number;
}

interface MarksBreakdown {
  quiz: { average: number; max: number };
  assignment: { average: number; max: number };
  mid_term: { average: number; max: number };
  final_exam: { average: number; max: number };
}

export const Dashboard: React.FC = () => {
  const [kpis, setKpis] = useState<KPI | null>(null);
  const [performanceMetrics, setPerformanceMetrics] = useState<PerformanceMetrics | null>(null);
  const [performanceDistribution, setPerformanceDistribution] = useState<PerformanceDistribution | null>(null);
  const [riskDistribution, setRiskDistribution] = useState<RiskDistribution | null>(null);
  const [marksBreakdown, setMarksBreakdown] = useState<MarksBreakdown | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    try {
      const [kpiRes, metricsRes, perfDistRes, riskDistRes, marksRes] = await Promise.all([
        api.get('/dashboard/kpis'),
        api.get('/analytics/performance-metrics'),
        api.get('/analytics/performance-distribution'),
        api.get('/analytics/risk-distribution'),
        api.get('/analytics/marks-breakdown')
      ]);
      
      setKpis(kpiRes.data);
      setPerformanceMetrics(metricsRes.data);
      setPerformanceDistribution(perfDistRes.data);
      setRiskDistribution(riskDistRes.data);
      setMarksBreakdown(marksRes.data);
    } catch (err) {
      setError('Failed to fetch dashboard data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-8">Loading dashboard...</div>;
  if (error) return <div className="text-red-500 text-center py-8">{error}</div>;

  const riskData = [
    { name: 'No Risk', value: riskDistribution?.none || 0 },
    { name: 'Low Risk', value: riskDistribution?.low || 0 },
    { name: 'Medium Risk', value: riskDistribution?.medium || 0 },
    { name: 'High Risk', value: riskDistribution?.high || 0 }
  ];

  const performanceData = [
    { name: 'Excellent', value: performanceDistribution?.excellent || 0, color: '#10b981' },
    { name: 'Good', value: performanceDistribution?.good || 0, color: '#3b82f6' },
    { name: 'Average', value: performanceDistribution?.average || 0, color: '#f59e0b' },
    { name: 'Poor', value: performanceDistribution?.poor || 0, color: '#ef4444' }
  ];

  const gradeData = performanceMetrics?.grade_distribution ? [
    { name: 'A', value: performanceMetrics.grade_distribution.A },
    { name: 'B+', value: performanceMetrics.grade_distribution['B+'] },
    { name: 'B', value: performanceMetrics.grade_distribution.B },
    { name: 'C', value: performanceMetrics.grade_distribution.C },
    { name: 'F', value: performanceMetrics.grade_distribution.F }
  ] : [];

  const marksData = marksBreakdown ? [
    { name: 'Quiz (15)', value: marksBreakdown.quiz.average },
    { name: 'Assignment (15)', value: marksBreakdown.assignment.average },
    { name: 'Mid-Term (45)', value: marksBreakdown.mid_term.average },
    { name: 'Final Exam (75)', value: marksBreakdown.final_exam.average }
  ] : [];

  const RISK_COLORS = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444'];
  const PERFORMANCE_COLORS = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444'];

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">📊 Student Analytics Dashboard</h1>
      
      {/* Key KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <div className="bg-white rounded-lg shadow p-6 border-l-4 border-blue-500">
          <h3 className="text-gray-600 text-sm font-medium">Total Students</h3>
          <p className="text-3xl font-bold text-blue-600 mt-2">{kpis?.total_students || 0}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6 border-l-4 border-green-500">
          <h3 className="text-gray-600 text-sm font-medium">Active Students</h3>
          <p className="text-3xl font-bold text-green-600 mt-2">{kpis?.active_students || 0}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6 border-l-4 border-orange-500">
          <h3 className="text-gray-600 text-sm font-medium">Avg Percentage</h3>
          <p className="text-3xl font-bold text-orange-600 mt-2">{performanceMetrics?.average_percentage.toFixed(1)}%</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6 border-l-4 border-purple-500">
          <h3 className="text-gray-600 text-sm font-medium">Avg GPA</h3>
          <p className="text-3xl font-bold text-purple-600 mt-2">{performanceMetrics?.average_gpa.toFixed(2)}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6 border-l-4 border-red-500">
          <h3 className="text-gray-600 text-sm font-medium">High Risk</h3>
          <p className="text-3xl font-bold text-red-600 mt-2">{riskDistribution?.high || 0}</p>
        </div>
      </div>

      {/* Charts Row 1 */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Performance Level Distribution */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Performance Level Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={performanceData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {performanceData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Risk Level Distribution */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Student Risk Levels</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={riskData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {RISK_COLORS.map((color, index) => (
                  <Cell key={`cell-${index}`} fill={color} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Charts Row 2 */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Grade Distribution */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Grade Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={gradeData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="value" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Marks Breakdown by Component */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Average Marks by Component</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={marksData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="value" fill="#10b981" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* At-Risk Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-red-50 border border-red-200 rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-red-900 mb-2">🔴 High Risk</h2>
          <p className="text-4xl font-bold text-red-600">{riskDistribution?.high || 0}</p>
          <p className="text-gray-600 text-sm mt-2">Need immediate intervention</p>
        </div>
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-yellow-900 mb-2">🟡 Medium Risk</h2>
          <p className="text-4xl font-bold text-yellow-600">{riskDistribution?.medium || 0}</p>
          <p className="text-gray-600 text-sm mt-2">Monitor progress closely</p>
        </div>
        <div className="bg-green-50 border border-green-200 rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-green-900 mb-2">🟢 Low/No Risk</h2>
          <p className="text-4xl font-bold text-green-600">{(riskDistribution?.low || 0) + (riskDistribution?.none || 0)}</p>
          <p className="text-gray-600 text-sm mt-2">Performing well</p>
        </div>
      </div>

      {/* Performance Metrics Table */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Overall Performance Metrics</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="p-4 bg-gray-50 rounded">
            <p className="text-gray-600 text-sm">Average Percentage</p>
            <p className="text-2xl font-bold text-blue-600 mt-2">{performanceMetrics?.average_percentage.toFixed(1)}%</p>
          </div>
          <div className="p-4 bg-gray-50 rounded">
            <p className="text-gray-600 text-sm">Average GPA</p>
            <p className="text-2xl font-bold text-blue-600 mt-2">{performanceMetrics?.average_gpa.toFixed(2)}</p>
          </div>
          <div className="p-4 bg-gray-50 rounded">
            <p className="text-gray-600 text-sm">Avg Final Marks</p>
            <p className="text-2xl font-bold text-blue-600 mt-2">{performanceMetrics?.average_final_marks.toFixed(1)}/75</p>
          </div>
          <div className="p-4 bg-gray-50 rounded">
            <p className="text-gray-600 text-sm">Avg Sessional</p>
            <p className="text-2xl font-bold text-blue-600 mt-2">{performanceMetrics?.average_sessional_marks.toFixed(1)}/75</p>
          </div>
        </div>
      </div>
    </div>
  );
};
