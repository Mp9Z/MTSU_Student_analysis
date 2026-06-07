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

export const Dashboard: React.FC = () => {
  const [kpis, setKpis] = useState<KPI | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchKPIs();
  }, []);

  const fetchKPIs = async () => {
    try {
      const response = await api.get('/dashboard/kpis');
      setKpis(response.data);
    } catch (err) {
      setError('Failed to fetch KPIs');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-8">Loading...</div>;
  if (error) return <div className="text-red-500 text-center py-8">{error}</div>;

  const riskData = [
    { name: 'No Risk', value: kpis!.total_students - kpis!.at_risk_high - kpis!.at_risk_medium },
    { name: 'Medium Risk', value: kpis!.at_risk_medium },
    { name: 'High Risk', value: kpis!.at_risk_high }
  ];

  const COLORS = ['#10b981', '#f59e0b', '#ef4444'];

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Student Analytics Dashboard</h1>
      
      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-gray-600 text-sm font-medium">Total Students</h3>
          <p className="text-3xl font-bold text-blue-600 mt-2">{kpis!.total_students}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-gray-600 text-sm font-medium">Active Students</h3>
          <p className="text-3xl font-bold text-green-600 mt-2">{kpis!.active_students}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-gray-600 text-sm font-medium">High Risk</h3>
          <p className="text-3xl font-bold text-red-600 mt-2">{kpis!.at_risk_high}</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-gray-600 text-sm font-medium">Avg GPA</h3>
          <p className="text-3xl font-bold text-purple-600 mt-2">{kpis!.average_gpa.toFixed(2)}</p>
        </div>
      </div>

      {/* Risk Distribution Chart */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Risk Distribution</h2>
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
              {COLORS.map((color, index) => (
                <Cell key={`cell-${index}`} fill={color} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>

      {/* At-Risk Summary */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">High Risk Students</h2>
          <p className="text-4xl font-bold text-red-600">{kpis!.at_risk_high}</p>
          <p className="text-gray-600 text-sm mt-2">Require immediate intervention</p>
        </div>
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Medium Risk Students</h2>
          <p className="text-4xl font-bold text-yellow-600">{kpis!.at_risk_medium}</p>
          <p className="text-gray-600 text-sm mt-2">Monitor progress closely</p>
        </div>
      </div>
    </div>
  );
};
