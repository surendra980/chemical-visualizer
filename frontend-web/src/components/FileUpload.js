import React, { useState } from 'react';
import { uploadDataset } from '../services/api';
import '../styles/FileUpload.css';

function FileUpload({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState('');
  const [dragActive, setDragActive] = useState(false);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      if (selectedFile.name.endsWith('.csv')) {
        setFile(selectedFile);
        setError('');
      } else {
        setError('Please select a CSV file');
        setFile(null);
      }
    }
  };

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const droppedFile = e.dataTransfer.files[0];
      if (droppedFile.name.endsWith('.csv')) {
        setFile(droppedFile);
        setError('');
      } else {
        setError('Please drop a CSV file');
      }
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file');
      return;
    }

    setUploading(true);
    setError('');

    try {
      const dataset = await uploadDataset(file);
      onUploadSuccess(dataset);
      setFile(null);
    } catch (err) {
      setError(err.response?.data?.error || 'Upload failed');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="upload-container">
      <div className="upload-card">
        <h2>Upload Chemical Equipment Data</h2>
        <p className="upload-description">
          Upload a CSV file containing equipment data with columns: Equipment Name, Type, Flowrate, Pressure, Temperature
        </p>

        <div
          className={`drop-zone ${dragActive ? 'active' : ''}`}
          onDragEnter={handleDrag}
          onDragLeave={handleDrag}
          onDragOver={handleDrag}
          onDrop={handleDrop}
        >
          <div className="drop-zone-content">
            <svg className="upload-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
            </svg>
            <p>Drag and drop your CSV file here</p>
            <p className="or-text">or</p>
            <label className="file-input-label">
              <input
                type="file"
                accept=".csv"
                onChange={handleFileChange}
                className="file-input"
              />
              Browse Files
            </label>
          </div>
        </div>

        {file && (
          <div className="file-selected">
            <span>📄 {file.name}</span>
            <button onClick={() => setFile(null)} className="btn-remove">✕</button>
          </div>
        )}

        {error && <div className="error-message">{error}</div>}

        <button
          onClick={handleUpload}
          disabled={!file || uploading}
          className="btn-upload"
        >
          {uploading ? 'Uploading...' : 'Upload and Analyze'}
        </button>

        <div className="sample-info">
          <p>💡 Use the provided sample_equipment_data.csv for testing</p>
        </div>
      </div>
    </div>
  );
}

export default FileUpload;
