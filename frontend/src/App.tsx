import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Dashboard } from './pages/Dashboard';
import { AtRiskStudents } from './pages/AtRiskStudents';
import Layout from './components/Layout';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="at-risk" element={<AtRiskStudents />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
