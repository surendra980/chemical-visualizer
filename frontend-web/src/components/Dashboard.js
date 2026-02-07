import React, { useState, useEffect } from 'react';
import FileUpload from './FileUpload';
import DataTable from './DataTable';
import Charts from './Charts';
import History from './History';
import { getDatasetHistory } from '../services/api';
import '../styles/Dashboard.css';

function Dashboard({ user, onLogout }) {
  const [currentDataset, setCurrentDataset] = useState(null);
  const [history, setHistory] = useState([]);
  const [activeTab, setActiveTab] = useState('upload');

  useEffect(() => {
    loadHistory();
  }, []);

  const loadHistory = async () => {
    try {
      const data = await getDatasetHistory();
      setHistory(data);
    } catch (error) {
      console.error('Error loading history:', error);
    }
  };

  const handleUploadSuccess = (dataset) => {
    setCurrentDataset(dataset);
    loadHistory();
    setActiveTab('data');
  };

  const handleSelectDataset = (dataset) => {
    setCurrentDataset(dataset);
    setActiveTab('data');
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="header-content">
          <h1>Chemical Equipment Visualizer</h1>
          <div className="user-info">
            <span>Welcome, {user.username}</span>
            <button onClick={onLogout} className="btn-logout">Logout</button>
          </div>
        </div>
      </header>

      <div className="dashboard-content">
        <nav className="dashboard-nav">
          <button
            className={activeTab === 'upload' ? 'active' : ''}
            onClick={() => setActiveTab('upload')}
          >
            📤 Upload
          </button>
          <button
            className={activeTab === 'data' ? 'active' : ''}
            onClick={() => setActiveTab('data')}
            disabled={!currentDataset}
          >
            📊 Data & Charts
          </button>
          <button
            className={activeTab === 'history' ? 'active' : ''}
            onClick={() => setActiveTab('history')}
          >
            📜 History
          </button>
        </nav>

        <main className="dashboard-main">
          {activeTab === 'upload' && (
            <FileUpload onUploadSuccess={handleUploadSuccess} />
          )}

          {activeTab === 'data' && currentDataset && (
            <div className="data-view">
              <div className="dataset-info">
                <h2>{currentDataset.filename}</h2>
                <p>Uploaded: {new Date(currentDataset.uploaded_at).toLocaleString()}</p>
              </div>

              <div className="summary-cards">
                <div className="summary-card">
                  <h3>Total Equipment</h3>
                  <p className="stat-value">{currentDataset.total_count}</p>
                </div>
                <div className="summary-card">
                  <h3>Avg Flowrate</h3>
                  <p className="stat-value">{currentDataset.avg_flowrate.toFixed(2)}</p>
                </div>
                <div className="summary-card">
                  <h3>Avg Pressure</h3>
                  <p className="stat-value">{currentDataset.avg_pressure.toFixed(2)}</p>
                </div>
                <div className="summary-card">
                  <h3>Avg Temperature</h3>
                  <p className="stat-value">{currentDataset.avg_temperature.toFixed(2)}</p>
                </div>
              </div>

              <Charts dataset={currentDataset} />
              <DataTable dataset={currentDataset} />
            </div>
          )}

          {activeTab === 'history' && (
            <History
              history={history}
              onSelectDataset={handleSelectDataset}
              onRefresh={loadHistory}
            />
          )}
        </main>
      </div>
    </div>
  );
}

export default Dashboard;
