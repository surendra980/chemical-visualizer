import React from 'react';
import { downloadPDF } from '../services/api';
import '../styles/History.css';

function History({ history, onSelectDataset, onRefresh }) {
  const handleDownloadPDF = async (datasetId, filename) => {
    try {
      const blob = await downloadPDF(datasetId);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `report_${filename.replace('.csv', '')}.pdf`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error) {
      alert('Error downloading PDF: ' + error.message);
    }
  };

  return (
    <div className="history-container">
      <div className="history-header">
        <h2>Upload History (Last 5 Datasets)</h2>
        <button onClick={onRefresh} className="btn-refresh">
          🔄 Refresh
        </button>
      </div>

      {history.length === 0 ? (
        <div className="empty-state">
          <p>No datasets uploaded yet</p>
          <p>Upload your first CSV file to get started!</p>
        </div>
      ) : (
        <div className="history-list">
          {history.map((dataset) => (
            <div key={dataset.id} className="history-card">
              <div className="history-card-header">
                <h3>{dataset.filename}</h3>
                <span className="upload-date">
                  {new Date(dataset.uploaded_at).toLocaleString()}
                </span>
              </div>

              <div className="history-stats">
                <div className="stat">
                  <span className="stat-label">Total Count:</span>
                  <span className="stat-value">{dataset.total_count}</span>
                </div>
                <div className="stat">
                  <span className="stat-label">Avg Flowrate:</span>
                  <span className="stat-value">{dataset.avg_flowrate.toFixed(2)}</span>
                </div>
                <div className="stat">
                  <span className="stat-label">Avg Pressure:</span>
                  <span className="stat-value">{dataset.avg_pressure.toFixed(2)}</span>
                </div>
                <div className="stat">
                  <span className="stat-label">Avg Temperature:</span>
                  <span className="stat-value">{dataset.avg_temperature.toFixed(2)}</span>
                </div>
              </div>

              <div className="equipment-types">
                <strong>Equipment Types:</strong>
                <div className="type-badges">
                  {Object.entries(dataset.equipment_distribution).map(([type, count]) => (
                    <span key={type} className="type-badge">
                      {type}: {count}
                    </span>
                  ))}
                </div>
              </div>

              <div className="history-actions">
                <button
                  onClick={() => onSelectDataset(dataset)}
                  className="btn-view"
                >
                  View Details
                </button>
                <button
                  onClick={() => handleDownloadPDF(dataset.id, dataset.filename)}
                  className="btn-download"
                >
                  📄 Download PDF
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default History;
