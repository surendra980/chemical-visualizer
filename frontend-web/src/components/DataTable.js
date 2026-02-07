import React, { useState } from 'react';
import '../styles/DataTable.css';

function DataTable({ dataset }) {
  const [currentPage, setCurrentPage] = useState(1);
  const itemsPerPage = 10;

  const rawData = dataset.raw_data || [];
  const totalPages = Math.ceil(rawData.length / itemsPerPage);
  const startIndex = (currentPage - 1) * itemsPerPage;
  const endIndex = startIndex + itemsPerPage;
  const currentData = rawData.slice(startIndex, endIndex);

  return (
    <div className="data-table-container">
      <h3>Equipment Data</h3>
      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Equipment Name</th>
              <th>Type</th>
              <th>Flowrate</th>
              <th>Pressure</th>
              <th>Temperature</th>
            </tr>
          </thead>
          <tbody>
            {currentData.map((item, index) => (
              <tr key={index}>
                <td>{item['Equipment Name']}</td>
                <td>{item['Type']}</td>
                <td>{item['Flowrate'].toFixed(2)}</td>
                <td>{item['Pressure'].toFixed(2)}</td>
                <td>{item['Temperature'].toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {totalPages > 1 && (
        <div className="pagination">
          <button
            onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
            disabled={currentPage === 1}
          >
            Previous
          </button>
          <span>Page {currentPage} of {totalPages}</span>
          <button
            onClick={() => setCurrentPage(prev => Math.min(totalPages, prev + 1))}
            disabled={currentPage === totalPages}
          >
            Next
          </button>
        </div>
      )}
    </div>
  );
}

export default DataTable;
