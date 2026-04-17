'use client';

import { useState } from 'react';
import Link from 'next/link';

export default function Home() {
  const [stationId, setStationId] = useState('');

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 dark:from-gray-900 dark:to-gray-800">
      {/* Header */}
      <header className="bg-white dark:bg-gray-800 shadow-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-green-600 dark:text-green-400">
                🌾 KisanMitra
              </h1>
              <span className="ml-2 text-sm text-gray-600 dark:text-gray-300">
                किसान मित्र
              </span>
            </div>
            <nav className="flex space-x-4">
              <Link href="/weather" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Weather
              </Link>
              <Link href="/market" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Market
              </Link>
              <Link href="/news" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                News
              </Link>
            </nav>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Smart Agricultural Advisory System
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-8">
            Real-time weather intelligence, market prices, and government schemes for Indian farmers
          </p>
          
          {/* Quick Weather Search */}
          <div className="max-w-md mx-auto">
            <div className="flex gap-2">
              <input
                type="text"
                placeholder="Enter station ID or location"
                value={stationId}
                onChange={(e) => setStationId(e.target.value)}
                className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent dark:bg-gray-700 dark:border-gray-600 dark:text-white"
              />
              <Link
                href={`/weather?station=${stationId}`}
                className="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
              >
                Search
              </Link>
            </div>
          </div>
        </div>

        {/* Feature Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 hover:shadow-xl transition-shadow">
            <div className="text-4xl mb-4">🌤️</div>
            <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
              Weather Intelligence
            </h3>
            <p className="text-gray-600 dark:text-gray-300 mb-4">
              Real-time weather alerts, 7-day forecasts, and crop-specific advisories
            </p>
            <Link
              href="/weather"
              className="text-green-600 dark:text-green-400 hover:underline"
            >
              View Weather →
            </Link>
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 hover:shadow-xl transition-shadow">
            <div className="text-4xl mb-4">💰</div>
            <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
              Market Prices
            </h3>
            <p className="text-gray-600 dark:text-gray-300 mb-4">
              Live crop prices from 3000+ mandis, price trends, and market comparison
            </p>
            <Link
              href="/market"
              className="text-green-600 dark:text-green-400 hover:underline"
            >
              View Markets →
            </Link>
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 hover:shadow-xl transition-shadow">
            <div className="text-4xl mb-4">📰</div>
            <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
              Government Schemes
            </h3>
            <p className="text-gray-600 dark:text-gray-300 mb-4">
              Latest agriculture news, scheme updates, and application deadlines
            </p>
            <Link
              href="/news"
              className="text-green-600 dark:text-green-400 hover:underline"
            >
              View News →
            </Link>
          </div>
        </div>

        {/* Telegram Bot Section */}
        <div className="bg-gradient-to-r from-blue-500 to-blue-600 rounded-lg shadow-lg p-8 text-white">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <div className="mb-4 md:mb-0">
              <h3 className="text-2xl font-bold mb-2">
                🤖 Try Our Telegram Bot
              </h3>
              <p className="text-blue-100">
                Get weather alerts, market prices, and news directly on Telegram
              </p>
            </div>
            <a
              href="https://t.me/KisanMitraBot"
              target="_blank"
              rel="noopener noreferrer"
              className="px-6 py-3 bg-white text-blue-600 rounded-lg font-semibold hover:bg-blue-50 transition-colors"
            >
              Open Telegram Bot
            </a>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white dark:bg-gray-800 border-t border-gray-200 dark:border-gray-700 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-gray-600 dark:text-gray-300">
            © 2024 KisanMitra. Empowering Indian Farmers with Technology.
          </p>
        </div>
      </footer>
    </div>
  );
}
