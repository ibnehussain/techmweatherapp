// ── State ────────────────────────────────────────────────────────────────────
let currentCity = '';
let currentUnit = getUnit();   // from storage.js

// ── DOM refs ─────────────────────────────────────────────────────────────────
const cityInput    = document.getElementById('city-input');
const searchBtn    = document.getElementById('search-btn');
const geoBtn       = document.getElementById('geo-btn');
const btnCelsius   = document.getElementById('btn-celsius');
const btnFahrenheit = document.getElementById('btn-fahrenheit');

// ── Initialise ────────────────────────────────────────────────────────────────
(function init() {
  applyUnitUI(currentUnit);
  refreshFavoritesUI();
})();

// ── Event listeners ───────────────────────────────────────────────────────────
searchBtn.addEventListener('click', () => {
  const city = cityInput.value.trim();
  if (city) loadWeather(city);
});

cityInput.addEventListener('keydown', e => {
  if (e.key === 'Enter') {
    const city = cityInput.value.trim();
    if (city) loadWeather(city);
  }
});

geoBtn.addEventListener('click', () => {
  if (!navigator.geolocation) {
    showError('Geolocation is not supported by your browser.');
    return;
  }
  navigator.geolocation.getCurrentPosition(
    async pos => {
      const { latitude, longitude } = pos.coords;
      // Reverse geocode via OWM coords endpoint through our backend
      // For simplicity, use a well-known format the OWM API also accepts
      const city = `${latitude},${longitude}`;
      await loadWeather(city);
    },
    () => showError('Unable to retrieve your location.')
  );
});

btnCelsius.addEventListener('click', () => {
  if (currentUnit !== 'metric') {
    currentUnit = 'metric';
    setUnit('metric');
    applyUnitUI('metric');
    if (currentCity) loadWeather(currentCity);
  }
});

btnFahrenheit.addEventListener('click', () => {
  if (currentUnit !== 'imperial') {
    currentUnit = 'imperial';
    setUnit('imperial');
    applyUnitUI('imperial');
    if (currentCity) loadWeather(currentCity);
  }
});

// ── Core load function ────────────────────────────────────────────────────────
async function loadWeather(city) {
  clearError();
  showSkeleton();

  try {
    const [weatherData, forecastData] = await Promise.all([
      fetchCurrentWeather(city, currentUnit),
      fetchForecast(city, currentUnit),
    ]);

    currentCity = city;
    renderCurrentWeather(weatherData);
    renderForecast(forecastData);

    // Show add-to-favorites button if not already saved
    renderAddFavBtn(weatherData.city);

    hideSkeleton();
    showContent();
  } catch (err) {
    hideSkeleton();
    showError(err.message || 'Something went wrong. Please try again.');
  }
}

// ── Favorites helpers ─────────────────────────────────────────────────────────
function renderAddFavBtn(city) {
  const existing = document.getElementById('add-fav-btn');
  if (existing) existing.remove();

  if (getFavorites().includes(city)) return;

  const btn = document.createElement('button');
  btn.id = 'add-fav-btn';
  btn.className = 'add-fav-btn';
  btn.textContent = `+ Save "${city}" to favorites`;
  btn.addEventListener('click', () => {
    addFavorite(city);
    refreshFavoritesUI();
    btn.remove();
  });

  document.querySelector('.favorites-panel').appendChild(btn);
}

function refreshFavoritesUI() {
  renderFavorites(
    getFavorites(),
    city => { cityInput.value = city; loadWeather(city); },
    city => {
      removeFavorite(city);
      refreshFavoritesUI();
    }
  );
}

// ── Unit UI helper ────────────────────────────────────────────────────────────
function applyUnitUI(unit) {
  btnCelsius.classList.toggle('active', unit === 'metric');
  btnFahrenheit.classList.toggle('active', unit === 'imperial');
}
