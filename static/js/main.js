/**
 * Weatherly - Main JavaScript File
 * Handles API calls, UI interactions, authentication, and geolocation
 */

// DOM Elements
const cityInput = document.getElementById('cityInput');
const searchBtn = document.getElementById('searchBtn');
const locationBtn = document.getElementById('locationBtn');
const weatherCard = document.getElementById('weatherCard');
const loading = document.getElementById('loading');
const errorMessage = document.getElementById('errorMessage');
const successMessage = document.getElementById('successMessage');
const themeToggle = document.getElementById('themeToggle');
const themeIcon = themeToggle.querySelector('.theme-icon');

// Auth Elements
const authModal = document.getElementById('authModal');
const modalClose = document.getElementById('modalClose');
const loginTab = document.getElementById('loginTab');
const signupTab = document.getElementById('signupTab');
const authForm = document.getElementById('authForm');
const usernameInput = document.getElementById('usernameInput');
const emailInputAuth = document.getElementById('emailInputAuth');
const passwordInput = document.getElementById('passwordInput');
const authSubmitBtn = document.getElementById('authSubmitBtn');
const modalTitle = document.getElementById('modalTitle');
const emailGroup = document.getElementById('emailGroup');
const showAuthBtn = document.getElementById('showAuthBtn');
const authPrompt = document.getElementById('authPrompt');
const userInfo = document.getElementById('userInfo');
const userName = document.getElementById('userName');
const logoutBtn = document.getElementById('logoutBtn');

// State
let currentCity = '';
let isLoginMode = true;
let currentUser = null;

// ============================================
// Theme Management
// ============================================

function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    setTheme(savedTheme);
}

function setTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    themeIcon.textContent = theme === 'dark' ? '☀️' : '🌙';
    localStorage.setItem('theme', theme);
}

themeToggle.addEventListener('click', () => {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    setTheme(newTheme);
});

initTheme();

// ============================================
// Authentication
// ============================================

function checkAuthStatus() {
    // Check if user is logged in by trying to fetch user info
    fetch('/api/user')
        .then(response => {
            if (response.ok) {
                return response.json();
            }
            throw new Error('Not authenticated');
        })
        .then(data => {
            if (data.success) {
                currentUser = data.user;
                updateUIForAuth(true);
            } else {
                updateUIForAuth(false);
            }
        })
        .catch(() => {
            updateUIForAuth(false);
        });
}

function updateUIForAuth(isAuthenticated) {
    if (isAuthenticated) {
        userInfo.style.display = 'flex';
        userName.textContent = currentUser.username;
        authPrompt.style.display = 'none';
        
        // Check for rain alerts if user has location
        if (currentUser.location_city) {
            checkRainAlerts();
        }
    } else {
        userInfo.style.display = 'none';
        authPrompt.style.display = 'block';
    }
}

function showAuthModal() {
    authModal.classList.add('show');
    setLoginMode(true);
}

function hideAuthModal() {
    authModal.classList.remove('show');
    authForm.reset();
}

function setLoginMode(login) {
    isLoginMode = login;
    if (login) {
        loginTab.classList.add('active');
        signupTab.classList.remove('active');
        modalTitle.textContent = 'Login';
        authSubmitBtn.textContent = 'Login';
        emailGroup.style.display = 'none';
        emailInputAuth.removeAttribute('required');
    } else {
        loginTab.classList.remove('active');
        signupTab.classList.add('active');
        modalTitle.textContent = 'Sign Up';
        authSubmitBtn.textContent = 'Sign Up';
        emailGroup.style.display = 'block';
        emailInputAuth.setAttribute('required', 'required');
    }
}

loginTab.addEventListener('click', () => setLoginMode(true));
signupTab.addEventListener('click', () => setLoginMode(false));
modalClose.addEventListener('click', hideAuthModal);
showAuthBtn.addEventListener('click', showAuthModal);

authModal.addEventListener('click', (e) => {
    if (e.target === authModal) {
        hideAuthModal();
    }
});

authForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = usernameInput.value.trim();
    const email = emailInputAuth.value.trim();
    const password = passwordInput.value;
    
    if (!username || !password) {
        showError('Username and password are required');
        return;
    }
    
    if (!isLoginMode && !email) {
        showError('Email is required for sign up');
        return;
    }
    
    try {
        const endpoint = isLoginMode ? '/api/login' : '/api/signup';
        const body = isLoginMode 
            ? { username, password }
            : { username, email, password };
        
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(body),
        });
        
        const data = await response.json();
        
        if (!data.success) {
            throw new Error(data.error || 'Authentication failed');
        }
        
        currentUser = data.user;
        updateUIForAuth(true);
        hideAuthModal();
        showSuccess(data.message);
        
        // If user has location, fetch weather
        if (currentUser.location_city) {
            fetchWeatherByCity(currentUser.location_city);
        }
        
    } catch (error) {
        showError(error.message);
    }
});

logoutBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/logout', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentUser = null;
            updateUIForAuth(false);
            showSuccess('Logged out successfully');
        }
    } catch (error) {
        showError('Failed to logout');
    }
});

// ============================================
// Utility Functions
// ============================================

function showLoading() {
    loading.style.display = 'block';
    weatherCard.style.display = 'none';
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';
}

function hideLoading() {
    loading.style.display = 'none';
}

function showError(message) {
    errorMessage.style.display = 'flex';
    document.getElementById('errorText').textContent = message;
    successMessage.style.display = 'none';
    
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

function showSuccess(message) {
    successMessage.style.display = 'flex';
    document.getElementById('successText').textContent = message;
    errorMessage.style.display = 'none';
    
    setTimeout(() => {
        successMessage.style.display = 'none';
    }, 5000);
}

function hideMessages() {
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';
}

// ============================================
// Geolocation
// ============================================

locationBtn.addEventListener('click', () => {
    if (!navigator.geolocation) {
        showError('Geolocation is not supported by your browser');
        return;
    }
    
    showLoading();
    hideMessages();
    
    navigator.geolocation.getCurrentPosition(
        async (position) => {
            const lat = position.coords.latitude;
            const lon = position.coords.longitude;
            
            try {
                const response = await fetch('/api/geolocation', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ lat, lon }),
                });
                
                const data = await response.json();
                
                if (!data.success) {
                    throw new Error(data.error || 'Failed to fetch weather data');
                }
                
                displayWeather(data.weather);
                currentCity = data.weather.city;
                
                if (data.weather.email_sent) {
                    showSuccess('Rain alert email sent to your registered email!');
                }
                
            } catch (error) {
                showError(error.message);
                weatherCard.style.display = 'none';
            } finally {
                hideLoading();
            }
        },
        (error) => {
            hideLoading();
            showError('Unable to retrieve your location. Please allow location access or search for a city.');
        }
    );
});

// ============================================
// Weather API Functions
// ============================================

async function fetchWeatherByCity(city) {
    try {
        showLoading();
        hideMessages();
        
        const response = await fetch('/api/weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ city: city }),
        });
        
        const data = await response.json();
        
        if (!data.success) {
            throw new Error(data.error || 'Failed to fetch weather data');
        }
        
        displayWeather(data.weather);
        currentCity = city;
        
        if (data.weather.email_sent) {
            showSuccess('Rain alert email sent to your registered email!');
        }
        
    } catch (error) {
        showError(error.message);
        weatherCard.style.display = 'none';
    } finally {
        hideLoading();
    }
}

function displayWeather(weather) {
    // Update weather card content
    document.getElementById('cityName').textContent = weather.city;
    document.getElementById('countryName').textContent = weather.country;
    document.getElementById('temperature').textContent = weather.temperature;
    document.getElementById('feelsLike').textContent = weather.feels_like;
    document.getElementById('weatherDescription').textContent = weather.description;
    document.getElementById('humidity').textContent = `${weather.humidity}%`;
    document.getElementById('windSpeed').textContent = `${weather.wind_speed} km/h`;
    
    // Update weather icon
    const iconUrl = `https://openweathermap.org/img/wn/${weather.icon}@2x.png`;
    document.getElementById('weatherIcon').src = iconUrl;
    document.getElementById('weatherIcon').alt = weather.description;
    
    // Show/hide rain alert with dates
    const rainAlert = document.getElementById('rainAlert');
    const rainDates = document.getElementById('rainDates');
    
    if (weather.rain_predicted && weather.rain_dates && weather.rain_dates.length > 0) {
        rainAlert.style.display = 'block';
        rainDates.innerHTML = '';
        
        weather.rain_dates.forEach(dateInfo => {
            const dateItem = document.createElement('div');
            dateItem.className = 'rain-date-item';
            dateItem.innerHTML = `<strong>${dateInfo.date}</strong> at ${dateInfo.time} - ${dateInfo.description}`;
            rainDates.appendChild(dateItem);
        });
    } else {
        rainAlert.style.display = 'none';
    }
    
    // Show weather card with animation
    weatherCard.style.display = 'block';
}

async function checkRainAlerts() {
    if (!currentUser || !currentUser.location_city) {
        return;
    }
    
    try {
        const response = await fetch('/api/check-rain-alerts', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
        });
        
        const data = await response.json();
        
        if (data.success && data.rain_predicted && data.email_sent) {
            showSuccess('Rain alert email sent! Check your inbox.');
        }
    } catch (error) {
        console.error('Error checking rain alerts:', error);
    }
}

// ============================================
// Event Listeners
// ============================================

// Search button click
searchBtn.addEventListener('click', () => {
    const city = cityInput.value.trim();
    if (city) {
        fetchWeatherByCity(city);
    } else {
        showError('Please enter a city name');
    }
});

// Enter key in city input
cityInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        searchBtn.click();
    }
});

// ============================================
// Initialization
// ============================================

// Check authentication status on load
checkAuthStatus();

// Focus on city input when page loads
window.addEventListener('load', () => {
    cityInput.focus();
    
    // Auto-detect location if user is logged in and has location
    if (currentUser && currentUser.location_city) {
        fetchWeatherByCity(currentUser.location_city);
    }
});

// Periodically check for rain alerts (every 30 minutes)
setInterval(() => {
    if (currentUser) {
        checkRainAlerts();
    }
}, 30 * 60 * 1000);
