import React, { useEffect, useState } from 'react';
import api from '../utils/api';

interface AtRiskStudent {
  id: string;
  student_id: string;
  name: string;
  gpa: number;
  risk_level: string;
  risk_factors: string[];
  flagged_date: string;
}

export const AtRiskStudents: React.FC = () => {
  const [students, setStudents] = useState<AtRiskStudent[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState<'high' | 'medium' | 'low'>('high');

  useEffect(() => {
    fetchAtRiskStudents();
  }, [filter]);

  const fetchAtRiskStudents = async () => {
    try {
      const response = await api.get(`/dashboard/at-risk-students?level=${filter}`);
      setStudents(response.data.data);
    } catch (err) {
      setError('Failed to fetch at-risk students');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-8">Loading...</div>;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">At-Risk Students</h1>
      
      {/* Filter Buttons */}
      <div className="flex gap-2">
        {(['high', 'medium', 'low'] as const).map((level) => (
          <button
            key={level}
            onClick={() => setFilter(level)}
            className={`px-4 py-2 rounded-lg font-medium transition ${
              filter === level
                ? 'bg-blue-600 text-white'
                : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
            }`}
          >
            {level.charAt(0).toUpperCase() + level.slice(1)} Risk
          </button>
        ))}
      </div>

      {error && <div className="text-red-500">{error}</div>}

      {/* Students Table */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-100 border-b">
            <tr>
              <th className="px-6 py-3 text-left text-sm font-medium text-gray-700">Student ID</th>
              <th className="px-6 py-3 text-left text-sm font-medium text-gray-700">Name</th>
              <th className="px-6 py-3 text-left text-sm font-medium text-gray-700">GPA</th>
              <th className="px-6 py-3 text-left text-sm font-medium text-gray-700">Risk Level</th>
              <th className="px-6 py-3 text-left text-sm font-medium text-gray-700">Risk Factors</th>
            </tr>
          </thead>
          <tbody className="divide-y">
            {students.map((student) => (
              <tr key={student.id} className="hover:bg-gray-50">
                <td className="px-6 py-3 text-sm">{student.student_id}</td>
                <td className="px-6 py-3 text-sm font-medium">{student.name}</td>
                <td className="px-6 py-3 text-sm">{student.gpa.toFixed(2)}</td>
                <td className="px-6 py-3 text-sm">
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                    student.risk_level === 'high' ? 'bg-red-100 text-red-800' :
                    student.risk_level === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-green-100 text-green-800'
                  }`}>
                    {student.risk_level.toUpperCase()}
                  </span>
                </td>
                <td className="px-6 py-3 text-sm">
                  <div className="flex flex-wrap gap-1">
                    {student.risk_factors.slice(0, 2).map((factor, idx) => (
                      <span key={idx} className="bg-gray-100 px-2 py-1 rounded text-xs">
                        {factor.substring(0, 20)}...
                      </span>
                    ))}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
