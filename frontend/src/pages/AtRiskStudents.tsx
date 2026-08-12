import React, { useEffect, useState } from 'react';
import api from '../utils/api';

interface AtRiskStudent {
  id: string;
  roll_no: string;
  student_id: string;
  name: string;
  percentage: number;
  letter_grade: string;
  gpa: number;
  sessional_total: number;
  final_exam: number;
  quiz_marks: number;
  assignment_marks: number;
  mid_term_marks: number;
  performance_level: string;
  risk_level: string;
  risk_factors: string[];
}

interface PaginatedResponse {
  data: AtRiskStudent[];
  total: number;
  pages: number;
  current_page: number;
}

export const AtRiskStudents: React.FC = () => {
  const [students, setStudents] = useState<AtRiskStudent[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState<'high' | 'medium' | 'low'>('high');
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [total, setTotal] = useState(0);

  useEffect(() => {
    fetchAtRiskStudents();
  }, [filter, page]);

  const fetchAtRiskStudents = async () => {
    try {
      setLoading(true);
      const response = await api.get<PaginatedResponse>(
        `/analytics/at-risk-students-enhanced?level=${filter}&page=${page}&per_page=15`
      );
      setStudents(response.data.data);
      setTotalPages(response.data.pages);
      setTotal(response.data.total);
    } catch (err) {
      setError('Failed to fetch at-risk students');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'high':
        return 'bg-red-100 text-red-800 border-red-300';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800 border-yellow-300';
      case 'low':
        return 'bg-green-100 text-green-800 border-green-300';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getPerformanceColor = (level: string) => {
    switch (level) {
      case 'excellent':
        return 'text-green-600';
      case 'good':
        return 'text-blue-600';
      case 'average':
        return 'text-yellow-600';
      case 'poor':
        return 'text-red-600';
      default:
        return 'text-gray-600';
    }
  };

  if (loading) return <div className="text-center py-8">Loading at-risk students...</div>;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">🚨 At-Risk Students</h1>
        <p className="text-gray-600 mt-1">Total at-risk students: {total}</p>
      </div>
      
      {/* Filter Buttons */}
      <div className="flex gap-2 flex-wrap">
        {(['high', 'medium', 'low'] as const).map((level) => (
          <button
            key={level}
            onClick={() => {
              setFilter(level);
              setPage(1);
            }}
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

      {error && <div className="text-red-500 bg-red-50 p-4 rounded">{error}</div>}

      {/* Students Grid */}
      <div className="space-y-4">
        {students.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-8 text-center">
            <p className="text-gray-600">No students found in this risk category.</p>
          </div>
        ) : (
          students.map((student) => (
            <div key={student.id} className="bg-white rounded-lg shadow p-6 border-l-4 border-red-500">
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-4">
                {/* Student Info */}
                <div>
                  <h3 className="text-lg font-bold text-gray-900">{student.name}</h3>
                  <p className="text-gray-600 text-sm">Roll No: {student.roll_no}</p>
                  <p className="text-gray-600 text-sm">ID: {student.student_id}</p>
                </div>

                {/* Performance Metrics */}
                <div className="space-y-2">
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600 text-sm">Percentage:</span>
                    <span className="font-bold text-lg text-red-600">{student.percentage?.toFixed(1)}%</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600 text-sm">Grade:</span>
                    <span className="font-bold text-lg">{student.letter_grade}</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600 text-sm">GPA:</span>
                    <span className="font-bold text-lg">{student.gpa?.toFixed(2)}</span>
                  </div>
                </div>

                {/* Risk & Performance Level */}
                <div className="space-y-2">
                  <div>
                    <p className="text-gray-600 text-sm mb-1">Risk Level:</p>
                    <span className={`inline-block px-3 py-1 rounded-full text-sm font-medium border ${getRiskColor(student.risk_level)}`}>
                      {student.risk_level.toUpperCase()}
                    </span>
                  </div>
                  <div>
                    <p className="text-gray-600 text-sm mb-1">Performance:</p>
                    <span className={`font-bold ${getPerformanceColor(student.performance_level)}`}>
                      {student.performance_level.charAt(0).toUpperCase() + student.performance_level.slice(1)}
                    </span>
                  </div>
                </div>

                {/* Marks Breakdown */}
                <div className="space-y-1">
                  <p className="text-gray-600 text-sm font-medium">Marks Breakdown:</p>
                  <div className="text-sm space-y-1">
                    <div className="flex justify-between">
                      <span className="text-gray-600">Quiz:</span>
                      <span className="font-semibold">{student.quiz_marks?.toFixed(1)}/15</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Assignment:</span>
                      <span className="font-semibold">{student.assignment_marks?.toFixed(1)}/15</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Mid-Term:</span>
                      <span className="font-semibold">{student.mid_term_marks?.toFixed(1)}/45</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Final Exam:</span>
                      <span className="font-semibold">{student.final_exam?.toFixed(1)}/75</span>
                    </div>
                  </div>
                </div>
              </div>

              {/* Risk Factors */}
              {student.risk_factors && student.risk_factors.length > 0 && (
                <div className="mt-4 pt-4 border-t">
                  <p className="text-gray-700 text-sm font-medium mb-2">⚠️ Risk Factors:</p>
                  <div className="flex flex-wrap gap-2">
                    {student.risk_factors.map((factor, idx) => (
                      <span key={idx} className="bg-red-50 border border-red-200 px-3 py-1 rounded-full text-xs font-medium text-red-700">
                        {factor}
                      </span>
                    ))}
                  </div>
                </div>
              )}

              {/* Recommendations */}
              <div className="mt-4 pt-4 border-t bg-blue-50 p-3 rounded">
                <p className="text-sm text-blue-900">
                  <strong>Recommendation:</strong> This student needs immediate academic intervention. Consider scheduling a meeting to discuss study strategies, tutoring options, or course adjustments.
                </p>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex justify-center gap-2 mt-6">
          <button
            disabled={page === 1}
            onClick={() => setPage(page - 1)}
            className={`px-4 py-2 rounded-lg ${page === 1 ? 'bg-gray-100 text-gray-400 cursor-not-allowed' : 'bg-blue-600 text-white hover:bg-blue-700'}`}
          >
            Previous
          </button>
          <span className="px-4 py-2 text-gray-600">
            Page {page} of {totalPages}
          </span>
          <button
            disabled={page === totalPages}
            onClick={() => setPage(page + 1)}
            className={`px-4 py-2 rounded-lg ${page === totalPages ? 'bg-gray-100 text-gray-400 cursor-not-allowed' : 'bg-blue-600 text-white hover:bg-blue-700'}`}
          >
            Next
          </button>
        </div>
      )}
    </div>
  );
};
