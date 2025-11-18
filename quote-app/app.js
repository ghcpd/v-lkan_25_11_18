// DOM Elements
const themeDropdown = document.getElementById('theme-dropdown');
const generateBtn = document.getElementById('generate-btn');
const favoriteBtn = document.getElementById('favorite-btn');
const quoteText = document.getElementById('quote-text');
const quoteAuthor = document.getElementById('quote-author');
const quoteTheme = document.getElementById('quote-theme');
const favoritesList = document.getElementById('favorites-list');
const emptyMessage = document.getElementById('empty-message');
const toggleFavoritesBtn = document.getElementById('toggle-favorites-btn');
const favoritesContainer = document.getElementById('favorites-container');
const toggleIcon = document.getElementById('toggle-icon');

// State
let currentQuote = null;
let favorites = [];

// LocalStorage Keys
const STORAGE_KEY = 'favoriteQuotes';

// Initialize the application
function init() {
    loadFavoritesFromStorage();
    renderFavorites();
    attachEventListeners();
}

// Attach event listeners
function attachEventListeners() {
    generateBtn.addEventListener('click', generateQuote);
    favoriteBtn.addEventListener('click', addToFavorites);
    toggleFavoritesBtn.addEventListener('click', toggleFavorites);
    themeDropdown.addEventListener('change', generateQuote);
}

// Generate a random quote based on selected theme
function generateQuote() {
    const selectedTheme = themeDropdown.value;
    let availableQuotes = [];

    if (selectedTheme === 'all') {
        availableQuotes = getAllQuotes();
    } else {
        availableQuotes = quotesDatabase[selectedTheme].map(quote => ({
            text: quote.text,
            author: quote.author,
            theme: selectedTheme
        }));
    }

    if (availableQuotes.length === 0) {
        return;
    }

    // Get a random quote
    const randomIndex = Math.floor(Math.random() * availableQuotes.length);
    currentQuote = availableQuotes[randomIndex];

    // Display the quote with animation
    displayQuote(currentQuote);

    // Enable the favorite button
    favoriteBtn.disabled = false;
}

// Display quote with smooth transition
function displayQuote(quote) {
    // Add fade-out effect
    quoteText.style.opacity = '0';
    quoteAuthor.style.opacity = '0';
    quoteTheme.style.opacity = '0';

    setTimeout(() => {
        quoteText.textContent = quote.text;
        quoteAuthor.textContent = quote.author;
        quoteTheme.textContent = quote.theme.charAt(0).toUpperCase() + quote.theme.slice(1);

        // Add fade-in effect
        quoteText.style.transition = 'opacity 0.5s ease';
        quoteAuthor.style.transition = 'opacity 0.5s ease';
        quoteTheme.style.transition = 'opacity 0.5s ease';

        quoteText.style.opacity = '1';
        quoteAuthor.style.opacity = '1';
        quoteTheme.style.opacity = '1';
    }, 300);
}

// Add current quote to favorites
function addToFavorites() {
    if (!currentQuote) {
        return;
    }

    // Check if quote already exists in favorites
    const isDuplicate = favorites.some(fav => 
        fav.text === currentQuote.text && fav.author === currentQuote.author
    );

    if (isDuplicate) {
        showNotification('This quote is already in your favorites!');
        return;
    }

    // Add unique ID and timestamp
    const favoriteQuote = {
        ...currentQuote,
        id: Date.now(),
        addedAt: new Date().toISOString()
    };

    favorites.unshift(favoriteQuote); // Add to beginning of array
    saveFavoritesToStorage();
    renderFavorites();
    showNotification('Quote added to favorites! ❤️');
}

// Remove quote from favorites
function removeFromFavorites(id) {
    favorites = favorites.filter(fav => fav.id !== id);
    saveFavoritesToStorage();
    renderFavorites();
    showNotification('Quote removed from favorites');
}

// Render favorites list
function renderFavorites() {
    if (favorites.length === 0) {
        emptyMessage.style.display = 'block';
        favoritesList.innerHTML = '';
        return;
    }

    emptyMessage.style.display = 'none';
    favoritesList.innerHTML = '';

    favorites.forEach(quote => {
        const favoriteItem = createFavoriteElement(quote);
        favoritesList.appendChild(favoriteItem);
    });
}

// Create a favorite quote element
function createFavoriteElement(quote) {
    const div = document.createElement('div');
    div.className = 'favorite-item';
    div.innerHTML = `
        <p class="quote-text">${quote.text}</p>
        <p class="quote-author">${quote.author}</p>
        <div class="favorite-item-footer">
            <span class="quote-theme">${quote.theme.charAt(0).toUpperCase() + quote.theme.slice(1)}</span>
            <button class="btn btn-remove btn-small" onclick="removeFromFavorites(${quote.id})">
                <span class="btn-icon">🗑️</span>
                Remove
            </button>
        </div>
    `;
    return div;
}

// Toggle favorites section visibility
function toggleFavorites() {
    favoritesContainer.classList.toggle('hidden');
    toggleIcon.classList.toggle('rotated');
    
    if (favoritesContainer.classList.contains('hidden')) {
        toggleIcon.textContent = '▼';
    } else {
        toggleIcon.textContent = '▲';
    }
}

// Save favorites to LocalStorage
function saveFavoritesToStorage() {
    try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(favorites));
    } catch (error) {
        console.error('Error saving to LocalStorage:', error);
        showNotification('Error saving favorites. Storage might be full.');
    }
}

// Load favorites from LocalStorage
function loadFavoritesFromStorage() {
    try {
        const stored = localStorage.getItem(STORAGE_KEY);
        if (stored) {
            favorites = JSON.parse(stored);
        }
    } catch (error) {
        console.error('Error loading from LocalStorage:', error);
        favorites = [];
    }
}

// Show notification (simple implementation)
function showNotification(message) {
    // Create notification element
    const notification = document.createElement('div');
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 16px 24px;
        border-radius: 10px;
        box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
        z-index: 1000;
        font-weight: 600;
        animation: slideIn 0.3s ease;
    `;

    // Add animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideIn {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        @keyframes slideOut {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(400px);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);

    document.body.appendChild(notification);

    // Remove notification after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Clear all favorites (utility function)
function clearAllFavorites() {
    if (confirm('Are you sure you want to clear all favorites?')) {
        favorites = [];
        saveFavoritesToStorage();
        renderFavorites();
        showNotification('All favorites cleared');
    }
}

// Export favorites as JSON (utility function)
function exportFavorites() {
    const dataStr = JSON.stringify(favorites, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'favorite-quotes.json';
    link.click();
    URL.revokeObjectURL(url);
    showNotification('Favorites exported successfully!');
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', init);
