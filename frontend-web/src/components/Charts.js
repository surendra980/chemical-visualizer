import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar, Line, Pie } from 'react-chartjs-2';
import '../styles/Charts.css';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

function Charts({ dataset }) {
  const equipmentDist = dataset.equipment_distribution || {};
  const rawData = dataset.raw_data || [];

  const distributionData = {
    labels: Object.keys(equipmentDist),
    datasets: [
      {
        label: 'Equipment Count',
        data: Object.values(equipmentDist),
        backgroundColor: [
          'rgba(255, 99, 132, 0.7)',
          'rgba(54, 162, 235, 0.7)',
          'rgba(255, 206, 86, 0.7)',
          'rgba(75, 192, 192, 0.7)',
          'rgba(153, 102, 255, 0.7)',
          'rgba(255, 159, 64, 0.7)',
          'rgba(199, 199, 199, 0.7)',
          'rgba(83, 102, 255, 0.7)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 206, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
          'rgba(255, 159, 64, 1)',
          'rgba(199, 199, 199, 1)',
          'rgba(83, 102, 255, 1)',
        ],
        borderWidth: 2,
      },
    ],
  };

  const parametersData = {
    labels: rawData.slice(0, 10).map(item => item['Equipment Name'].substring(0, 15)),
    datasets: [
      {
        label: 'Flowrate',
        data: rawData.slice(0, 10).map(item => item['Flowrate']),
        backgroundColor: 'rgba(54, 162, 235, 0.7)',
        borderColor: 'rgba(54, 162, 235, 1)',
        borderWidth: 2,
      },
      {
        label: 'Pressure',
        data: rawData.slice(0, 10).map(item => item['Pressure']),
        backgroundColor: 'rgba(255, 99, 132, 0.7)',
        borderColor: 'rgba(255, 99, 132, 1)',
        borderWidth: 2,
      },
      {
        label: 'Temperature',
        data: rawData.slice(0, 10).map(item => item['Temperature']),
        backgroundColor: 'rgba(255, 206, 86, 0.7)',
        borderColor: 'rgba(255, 206, 86, 1)',
        borderWidth: 2,
      },
    ],
  };

  const trendData = {
    labels: rawData.map((_, index) => `#${index + 1}`),
    datasets: [
      {
        label: 'Flowrate Trend',
        data: rawData.map(item => item['Flowrate']),
        borderColor: 'rgb(54, 162, 235)',
        backgroundColor: 'rgba(54, 162, 235, 0.2)',
        tension: 0.4,
      },
      {
        label: 'Pressure Trend',
        data: rawData.map(item => item['Pressure']),
        borderColor: 'rgb(255, 99, 132)',
        backgroundColor: 'rgba(255, 99, 132, 0.2)',
        tension: 0.4,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
    },
  };

  return (
    <div className="charts-container">
      <h3>Data Visualization</h3>
      
      <div className="charts-grid">
        <div className="chart-card">
          <h4>Equipment Type Distribution</h4>
          <div className="chart-wrapper">
            <Bar data={distributionData} options={chartOptions} />
          </div>
        </div>

        <div className="chart-card">
          <h4>Equipment Type Breakdown</h4>
          <div className="chart-wrapper">
            <Pie data={distributionData} options={chartOptions} />
          </div>
        </div>

        <div className="chart-card full-width">
          <h4>Parameter Comparison (First 10 Equipment)</h4>
          <div className="chart-wrapper">
            <Bar data={parametersData} options={chartOptions} />
          </div>
        </div>

        <div className="chart-card full-width">
          <h4>Parameter Trends</h4>
          <div className="chart-wrapper">
            <Line data={trendData} options={chartOptions} />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Charts;
