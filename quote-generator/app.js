// DOM Elements
const generateBtn = document.getElementById('generate-btn');
const themeSelect = document.getElementById('theme-select');
const quoteDisplay = document.getElementById('quote-display');
const actionsDiv = document.getElementById('actions');
const favoriteBtn = document.getElementById('favorite-btn');
const favoritesList = document.getElementById('favorites-list');

// Current quote state
let currentQuote = null;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    loadFavorites();
    generateBtn.addEventListener('click', handleGenerateQuote);
    favoriteBtn.addEventListener('click', handleAddFavorite);
    themeSelect.addEventListener('change', () => {
        if (currentQuote) {
            handleGenerateQuote();
        }
    });
});

// Generate a random quote
function handleGenerateQuote() {
    const selectedTheme = themeSelect.value;
    currentQuote = getRandomQuote(selectedTheme);
    
    if (!currentQuote) {
        quoteDisplay.innerHTML = '<p class="placeholder">No quotes available for this theme.</p>';
        actionsDiv.style.display = 'none';
        return;
    }

    displayQuote(currentQuote);
    actionsDiv.style.display = 'block';
    
    // Check if quote is already favorited
    updateFavoriteButton();
}

// Display quote on the page
function displayQuote(quote) {
    quoteDisplay.classList.add('has-quote');
    quoteDisplay.innerHTML = `
        <div>
            <div class="quote-theme">${quote.theme}</div>
            <p class="quote-text">"${quote.text}"</p>
            <p class="quote-author">— ${quote.author}</p>
        </div>
    `;
}

// Add quote to favorites
function handleAddFavorite() {
    if (!currentQuote) return;

    const favorites = getFavorites();
    
    // Check if quote already exists
    const exists = favorites.some(fav => 
        fav.text === currentQuote.text && fav.author === currentQuote.author
    );

    if (exists) {
        // Remove from favorites
        removeFavorite(currentQuote);
        updateFavoriteButton();
    } else {
        // Add to favorites
        addFavorite(currentQuote);
        updateFavoriteButton();
    }
    
    loadFavorites();
}

// Get favorites from LocalStorage
function getFavorites() {
    const favoritesJson = localStorage.getItem('favoriteQuotes');
    return favoritesJson ? JSON.parse(favoritesJson) : [];
}

// Save favorites to LocalStorage
function saveFavorites(favorites) {
    localStorage.setItem('favoriteQuotes', JSON.stringify(favorites));
}

// Add a quote to favorites
function addFavorite(quote) {
    const favorites = getFavorites();
    favorites.push({
        text: quote.text,
        author: quote.author,
        theme: quote.theme,
        timestamp: Date.now()
    });
    saveFavorites(favorites);
}

// Remove a quote from favorites
function removeFavorite(quote) {
    const favorites = getFavorites();
    const filtered = favorites.filter(fav => 
        !(fav.text === quote.text && fav.author === quote.author)
    );
    saveFavorites(filtered);
}

// Update favorite button state
function updateFavoriteButton() {
    if (!currentQuote) return;

    const favorites = getFavorites();
    const isFavorited = favorites.some(fav => 
        fav.text === currentQuote.text && fav.author === currentQuote.author
    );

    if (isFavorited) {
        favoriteBtn.innerHTML = '<span class="icon">💔</span> Remove from Favorites';
        favoriteBtn.classList.add('btn-danger');
        favoriteBtn.classList.remove('btn-secondary');
    } else {
        favoriteBtn.innerHTML = '<span class="icon">❤️</span> Add to Favorites';
        favoriteBtn.classList.remove('btn-danger');
        favoriteBtn.classList.add('btn-secondary');
    }
}

// Load and display favorites
function loadFavorites() {
    const favorites = getFavorites();
    
    if (favorites.length === 0) {
        favoritesList.innerHTML = '<p class="empty-message">No favorite quotes yet. Start adding some!</p>';
        return;
    }

    favoritesList.innerHTML = favorites.map((fav, index) => `
        <div class="favorite-item">
            <div class="favorite-content">
                <p class="favorite-text">"${fav.text}"</p>
                <div class="favorite-meta">
                    <span class="favorite-author">— ${fav.author}</span>
                    <span class="favorite-theme">${fav.theme}</span>
                </div>
            </div>
            <button class="btn btn-danger" onclick="removeFavoriteItem(${index})">
                Remove
            </button>
        </div>
    `).join('');
}

// Remove favorite item by index
function removeFavoriteItem(index) {
    const favorites = getFavorites();
    favorites.splice(index, 1);
    saveFavorites(favorites);
    loadFavorites();
    
    // Update favorite button if current quote matches removed quote
    if (currentQuote) {
        updateFavoriteButton();
    }
}

// Make removeFavoriteItem available globally
window.removeFavoriteItem = removeFavoriteItem;

