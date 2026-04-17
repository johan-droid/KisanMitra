import { API_BASE_URL } from '@/app/api/env';

export async function fetchWeather(stationId: string) {
  const response = await fetch(`${API_BASE_URL}/api/weather/current/${stationId}`);
  if (!response.ok) throw new Error('Failed to fetch weather data');
  return response.json();
}

export async function fetchForecast(stationId: string, days: number = 7) {
  const response = await fetch(`${API_BASE_URL}/api/weather/forecast/${stationId}?days=${days}`);
  if (!response.ok) throw new Error('Failed to fetch forecast');
  return response.json();
}

export async function fetchMarketPrices(params: {
  state?: string;
  district?: string;
  commodity?: string;
  limit?: number;
}) {
  const queryParams = new URLSearchParams();
  if (params.state) queryParams.append('state', params.state);
  if (params.district) queryParams.append('district', params.district);
  if (params.commodity) queryParams.append('commodity', params.commodity);
  queryParams.append('limit', (params.limit || 50).toString());

  const response = await fetch(`${API_BASE_URL}/api/market/prices?${queryParams}`);
  if (!response.ok) throw new Error('Failed to fetch market prices');
  return response.json();
}

export async function fetchPriceTrends(commodity: string, state?: string, days: number = 30) {
  const queryParams = new URLSearchParams();
  queryParams.append('days', days.toString());
  if (state) queryParams.append('state', state);

  const response = await fetch(`${API_BASE_URL}/api/market/trends/${commodity}?${queryParams}`);
  if (!response.ok) throw new Error('Failed to fetch price trends');
  return response.json();
}

export async function fetchNews(category?: string, limit: number = 20) {
  const queryParams = new URLSearchParams();
  queryParams.append('limit', limit.toString());
  if (category) queryParams.append('category', category);

  const response = await fetch(`${API_BASE_URL}/api/news/?${queryParams}`);
  if (!response.ok) throw new Error('Failed to fetch news');
  return response.json();
}

export async function fetchAgricultureNews(limit: number = 20) {
  const response = await fetch(`${API_BASE_URL}/api/news/agriculture?limit=${limit}`);
  if (!response.ok) throw new Error('Failed to fetch agriculture news');
  return response.json();
}

export async function fetchSchemeNews(limit: number = 20) {
  const response = await fetch(`${API_BASE_URL}/api/news/schemes?limit=${limit}`);
  if (!response.ok) throw new Error('Failed to fetch scheme news');
  return response.json();
}
