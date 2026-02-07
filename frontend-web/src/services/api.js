import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const getAuthHeaders = () => {
  const credentials = localStorage.getItem('authCredentials');
  if (credentials) {
    return {
      'Authorization': `Basic ${credentials}`
    };
  }
  return {};
};

export const registerUser = async (username, password, email) => {
  const response = await axios.post(`${API_BASE_URL}/auth/register/`, {
    username,
    password,
    email
  });
  return response.data;
};

export const loginUser = async (username, password) => {
  const credentials = btoa(`${username}:${password}`);
  const response = await axios.post(
    `${API_BASE_URL}/auth/login/`,
    { username, password },
    {
      headers: {
        'Authorization': `Basic ${credentials}`
      }
    }
  );
  localStorage.setItem('authCredentials', credentials);
  return response.data;
};

export const getCurrentUser = async () => {
  const response = await axios.get(`${API_BASE_URL}/auth/me/`, {
    headers: getAuthHeaders()
  });
  return response.data;
};

export const uploadDataset = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(
    `${API_BASE_URL}/datasets/upload/`,
    formData,
    {
      headers: {
        ...getAuthHeaders(),
        'Content-Type': 'multipart/form-data'
      }
    }
  );
  return response.data;
};

export const getDatasetHistory = async () => {
  const response = await axios.get(`${API_BASE_URL}/datasets/history/`, {
    headers: getAuthHeaders()
  });
  return response.data;
};

export const getDataset = async (id) => {
  const response = await axios.get(`${API_BASE_URL}/datasets/${id}/`, {
    headers: getAuthHeaders()
  });
  return response.data;
};

export const downloadPDF = async (id) => {
  const response = await axios.get(
    `${API_BASE_URL}/datasets/${id}/download-pdf/`,
    {
      headers: getAuthHeaders(),
      responseType: 'blob'
    }
  );
  return response.data;
};
