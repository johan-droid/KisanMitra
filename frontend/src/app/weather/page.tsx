'use client';

import { useState, useEffect } from 'react';
import { useSearchParams } from 'next/navigation';
import { fetchWeather, fetchForecast } from '@/lib/api';

export default function WeatherPage() {
  const searchParams = useSearchParams();
  const [stationId, setStationId] = useState(searchParams.get('station') || '');
  const [weatherData, setWeatherData] = useState<any>(null);
  const [forecast, setForecast] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSearch = async () => {
    if (!stationId) return;
    
    setLoading(true);
    setError('');
    
    try {
      const [weather, forecastData] = await Promise.all([
        fetchWeather(stationId),
        fetchForecast(stationId, 7)
      ]);
      
      setWeatherData(weather);
      setForecast(forecastData);
    } catch (err) {
      setError('Failed to fetch weather data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-green-50 dark:from-gray-900 dark:to-gray-800">
      {/* Header */}
      <header className="bg-white dark:bg-gray-800 shadow-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <a href="/" className="text-2xl font-bold text-green-600 dark:text-green-400">
              🌾 KisanMitra
            </a>
            <nav className="flex space-x-4">
              <a href="/" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Home
              </a>
              <a href="/market" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Market
              </a>
              <a href="/news" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                News
              </a>
            </nav>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-6">
          Weather Intelligence
        </h1>

        {/* Search Box */}
        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 mb-6">
          <div className="flex gap-2">
            <input
              type="text"
              placeholder="Enter station ID or location (e.g., Pune, Mumbai)"
              value={stationId}
              onChange={(e) => setStationId(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent dark:bg-gray-700 dark:border-gray-600 dark:text-white"
            />
            <button
              onClick={handleSearch}
              disabled={loading}
              className="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors disabled:bg-gray-400"
            >
              {loading ? 'Loading...' : 'Search'}
            </button>
          </div>
          {error && (
            <p className="text-red-600 mt-2">{error}</p>
          )}
        </div>

        {/* Current Weather */}
        {weatherData && (
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 mb-6">
            <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
              Current Weather - {weatherData.station_name || stationId}
            </h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="bg-blue-50 dark:bg-gray-700 rounded-lg p-4">
                <p className="text-sm text-gray-600 dark:text-gray-300">Temperature</p>
                <p className="text-2xl font-bold text-gray-900 dark:text-white">
                  {weatherData.temperature}°C
                </p>
              </div>
              <div className="bg-blue-50 dark:bg-gray-700 rounded-lg p-4">
                <p className="text-sm text-gray-600 dark:text-gray-300">Humidity</p>
                <p className="text-2xl font-bold text-gray-900 dark:text-white">
                  {weatherData.humidity}%
                </p>
              </div>
              <div className="bg-blue-50 dark:bg-gray-700 rounded-lg p-4">
                <p className="text-sm text-gray-600 dark:text-gray-300">Wind Speed</p>
                <p className="text-2xl font-bold text-gray-900 dark:text-white">
                  {weatherData.wind_speed} km/h
                </p>
              </div>
              <div className="bg-blue-50 dark:bg-gray-700 rounded-lg p-4">
                <p className="text-sm text-gray-600 dark:text-gray-300">Rainfall</p>
                <p className="text-2xl font-bold text-gray-900 dark:text-white">
                  {weatherData.rainfall} mm
                </p>
              </div>
            </div>
            <div className="mt-4 p-4 bg-green-50 dark:bg-gray-700 rounded-lg">
              <p className="text-sm text-gray-600 dark:text-gray-300">Weather</p>
              <p className="text-lg font-semibold text-gray-900 dark:text-white">
                {weatherData.weather_description}
              </p>
            </div>
          </div>
        )}

        {/* Forecast */}
        {forecast && forecast.forecast && (
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6">
            <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
              7-Day Forecast
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-7 gap-4">
              {forecast.forecast.map((day: any, index: number) => (
                <div key={index} className="bg-blue-50 dark:bg-gray-700 rounded-lg p-4 text-center">
                  <p className="text-sm text-gray-600 dark:text-gray-300">
                    {new Date(day.date).toLocaleDateString('en-US', { weekday: 'short' })}
                  </p>
                  <p className="text-xs text-gray-500 dark:text-gray-400 mb-2">
                    {day.date}
                  </p>
                  <p className="text-lg font-bold text-gray-900 dark:text-white mb-1">
                    {day.max_temp}° / {day.min_temp}°
                  </p>
                  <p className="text-xs text-gray-600 dark:text-gray-300">
                    {day.weather_description}
                  </p>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
