const OWM_ICON_URL = 'https://openweathermap.org/img/wn';

function renderCurrentWeather(data) {
  const c = data.current;

  document.getElementById('city-name').textContent = `${data.city}, ${data.country}`;
  document.getElementById('temperature').textContent = `${c.temperature}${c.temp_unit}`;
  document.getElementById('condition').textContent = c.condition;
  document.getElementById('feels-like').textContent = `Feels like ${c.feels_like}${c.temp_unit}`;
  document.getElementById('humidity').textContent = `${c.humidity}%`;
  document.getElementById('wind-speed').textContent = `${c.wind_speed} ${c.wind_unit}`;
  document.getElementById('pressure').textContent = `${c.pressure} hPa`;
  document.getElementById('visibility').textContent = `${c.visibility} km`;

  const icon = document.getElementById('weather-icon');
  icon.src = `${OWM_ICON_URL}/${c.icon}@2x.png`;
  icon.alt = c.condition;

  const updated = new Date(data.last_updated);
  document.getElementById('last-updated').textContent =
    `Updated: ${updated.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}`;
}

function renderForecast(data) {
  const grid = document.getElementById('forecast-grid');
  grid.innerHTML = '';

  data.forecast.forEach(day => {
    const date = new Date(day.date + 'T12:00:00');
    const label = date.toLocaleDateString([], { weekday: 'short', month: 'short', day: 'numeric' });

    const tile = document.createElement('div');
    tile.className = 'forecast-tile';
    tile.innerHTML = `
      <span class="forecast-date">${label}</span>
      <img class="forecast-icon" src="${OWM_ICON_URL}/${day.icon}.png" alt="${day.condition}" />
      <span class="forecast-condition">${day.condition}</span>
      <span class="forecast-high">${day.high}${day.temp_unit}</span>
      <span class="forecast-low">${day.low}${day.temp_unit}</span>
    `;
    grid.appendChild(tile);
  });
}

function renderFavorites(favorites, onSelect, onRemove) {
  const list = document.getElementById('favorites-list');
  list.innerHTML = '';

  favorites.forEach(city => {
    const li = document.createElement('li');
    li.className = 'fav-item';
    li.innerHTML = `
      <button class="fav-name" aria-label="Load weather for ${city}">${city}</button>
      <button class="fav-remove" aria-label="Remove ${city} from favorites">&times;</button>
    `;
    li.querySelector('.fav-name').addEventListener('click', () => onSelect(city));
    li.querySelector('.fav-remove').addEventListener('click', () => onRemove(city));
    list.appendChild(li);
  });
}

function showError(message) {
  const el = document.getElementById('error-msg');
  el.textContent = message;
  el.hidden = false;
}

function clearError() {
  const el = document.getElementById('error-msg');
  el.textContent = '';
  el.hidden = true;
}

function showSkeleton() {
  document.getElementById('skeleton').hidden = false;
  document.getElementById('main-content').hidden = true;
}

function hideSkeleton() {
  document.getElementById('skeleton').hidden = true;
}

function showContent() {
  document.getElementById('main-content').hidden = false;
}
