const BASE_URL = 'http://localhost:5000/api';

/**
 * Fetch current weather for a city.
 * @param {string} city
 * @param {'metric'|'imperial'} units
 * @returns {Promise<object>}
 */
async function fetchCurrentWeather(city, units = 'metric') {
  const params = new URLSearchParams({ city, units });
  const res = await fetch(`${BASE_URL}/weather?${params}`);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || 'Failed to fetch weather');
  return data;
}

/**
 * Fetch 5-day forecast for a city.
 * @param {string} city
 * @param {'metric'|'imperial'} units
 * @returns {Promise<object>}
 */
async function fetchForecast(city, units = 'metric') {
  const params = new URLSearchParams({ city, units });
  const res = await fetch(`${BASE_URL}/forecast?${params}`);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || 'Failed to fetch forecast');
  return data;
}
