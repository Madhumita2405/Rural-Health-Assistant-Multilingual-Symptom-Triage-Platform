import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_BASE_URL,
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const checkHealth = async () => {
  try {
    const res = await client.get('/api/health');
    return res.data;
  } catch (error) {
    console.warn("Backend /api/health unavailable:", error.message);
    return { status: "offline", database_mode: "Local Demo Mode" };
  }
};

export const sendChatMessage = async (message, language = 'en') => {
  const res = await client.post('/api/chat', { message, language });
  return res.data;
};
export const getSymptomGuidance = async ({ symptoms, duration, severity, age, language = 'en' }) => {
  const res = await client.post('/api/triage', {
    symptoms,
    duration: duration || null,
    severity: severity || null,
    age: age || null,
    language
  });
  return res.data;
};

export const getHealthTopics = async (category = '', query = '') => {
  const params = {};
  if (category) params.category = category;
  if (query) params.q = query;
  const res = await client.get('/api/topics', { params });
  return res.data;
};

export const getTopicDetail = async (topicId) => {
  const res = await client.get(`/api/topics/${topicId}`);
  return res.data;
};

export const getStats = async () => {
  try {
    const res = await client.get('/api/stats');
    return res.data;
  } catch (error) {
    console.warn("Backend /api/stats unavailable:", error.message);
    return null;
  }
};

export default client;
