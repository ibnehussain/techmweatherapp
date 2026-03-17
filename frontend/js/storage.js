const FAVORITES_KEY = 'weather_favorites';
const UNIT_KEY = 'weather_unit';

function getFavorites() {
  try {
    return JSON.parse(localStorage.getItem(FAVORITES_KEY)) || [];
  } catch {
    return [];
  }
}

function addFavorite(city) {
  const favs = getFavorites();
  const normalized = city.trim();
  if (!favs.includes(normalized)) {
    favs.push(normalized);
    localStorage.setItem(FAVORITES_KEY, JSON.stringify(favs));
  }
  return favs;
}

function removeFavorite(city) {
  const favs = getFavorites().filter(f => f !== city);
  localStorage.setItem(FAVORITES_KEY, JSON.stringify(favs));
  return favs;
}

function getUnit() {
  return localStorage.getItem(UNIT_KEY) || 'metric';
}

function setUnit(unit) {
  localStorage.setItem(UNIT_KEY, unit);
}
