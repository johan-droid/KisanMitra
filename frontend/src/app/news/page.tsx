'use client';

import { useState } from 'react';
import { fetchNews, fetchAgricultureNews, fetchSchemeNews } from '@/lib/api';

export default function NewsPage() {
  const [category, setCategory] = useState('all');
  const [articles, setArticles] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFetch = async (cat: string) => {
    setLoading(true);
    setError('');
    setCategory(cat);
    
    try {
      let data;
      if (cat === 'agriculture') {
        data = await fetchAgricultureNews(20);
      } else if (cat === 'schemes') {
        data = await fetchSchemeNews(20);
      } else {
        data = await fetchNews(undefined, 20);
      }
      
      setArticles(data.articles || []);
    } catch (err) {
      setError('Failed to fetch news');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-yellow-50 to-orange-50 dark:from-gray-900 dark:to-gray-800">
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
              <a href="/weather" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Weather
              </a>
              <a href="/market" className="text-gray-700 dark:text-gray-200 hover:text-green-600 dark:hover:text-green-400">
                Market
              </a>
            </nav>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-6">
          Government News & Schemes
        </h1>

        {/* Category Filter */}
        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 mb-6">
          <div className="flex gap-4">
            <button
              onClick={() => handleFetch('all')}
              disabled={loading}
              className={`px-4 py-2 rounded-lg transition-colors ${
                category === 'all'
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
              }`}
            >
              All News
            </button>
            <button
              onClick={() => handleFetch('agriculture')}
              disabled={loading}
              className={`px-4 py-2 rounded-lg transition-colors ${
                category === 'agriculture'
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
              }`}
            >
              Agriculture
            </button>
            <button
              onClick={() => handleFetch('schemes')}
              disabled={loading}
              className={`px-4 py-2 rounded-lg transition-colors ${
                category === 'schemes'
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
              }`}
            >
              Government Schemes
            </button>
          </div>
          {error && (
            <p className="text-red-600 mt-2">{error}</p>
          )}
        </div>

        {/* News Articles */}
        {articles.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {articles.map((article, index) => (
              <div key={index} className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-6 hover:shadow-xl transition-shadow">
                <div className="mb-4">
                  <span className="inline-block px-2 py-1 text-xs font-semibold bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-200 rounded">
                    {article.category || 'General'}
                  </span>
                </div>
                <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2 line-clamp-2">
                  {article.title}
                </h3>
                {article.description && (
                  <p className="text-gray-600 dark:text-gray-300 mb-4 line-clamp-3">
                    {article.description}
                  </p>
                )}
                <div className="flex items-center justify-between mt-4">
                  <span className="text-xs text-gray-500 dark:text-gray-400">
                    {article.published_date
                      ? new Date(article.published_date).toLocaleDateString()
                      : 'Recent'}
                  </span>
                  <a
                    href={article.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-green-600 dark:text-green-400 hover:underline text-sm"
                  >
                    Read More →
                  </a>
                </div>
              </div>
            ))}
          </div>
        )}

        {articles.length === 0 && !loading && (
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-12 text-center">
            <p className="text-gray-600 dark:text-gray-300">
              Select a category to view news articles
            </p>
          </div>
        )}
      </main>
    </div>
  );
}
