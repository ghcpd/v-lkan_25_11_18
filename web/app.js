const quotes = [
  {
    id: "q1",
    text: "Progress is forged when people align their curiosity with courage.",
    author: "Maya Finley",
    theme: "inspirational",
  },
  {
    id: "q2",
    text: "A well-chosen joke is like a well-timed meeting: it keeps things moving.",
    author: "Theo Gardner",
    theme: "humor",
  },
  {
    id: "q3",
    text: "Love for the craft keeps us testing the boundaries of possibility.",
    author: "Yara Chen",
    theme: "love",
  },
  {
    id: "q4",
    text: "Innovation is remembering what everyone forgot to try last quarter.",
    author: "Priya Sethi",
    theme: "innovation",
  },
  {
    id: "q5",
    text: "We build teams that laugh together, learn together, and launch together.",
    author: "Derek Hollow",
    theme: "humor",
  },
  {
    id: "q6",
    text: "The boldest partnerships begin with a shared story of trust.",
    author: "Camille Ross",
    theme: "love",
  },
  {
    id: "q7",
    text: "Every insight is an unfinished proposal waiting for collaboration.",
    author: "Noor Valdez",
    theme: "inspirational",
  },
  {
    id: "q8",
    text: "A playful mind in the boardroom cuts through complexity.",
    author: "Liam Anders",
    theme: "humor",
  },
  {
    id: "q9",
    text: "When teams share admiration, empathy, and data, every challenge becomes an invitation.",
    author: "Rina Kobayashi",
    theme: "innovation",
  },
];

const THEME_KEY = "all";
const favoriteStorageKey = "enterpriseQuoteFavorites";

const quoteTextEl = document.getElementById("quoteText");
const quoteMetaEl = document.getElementById("quoteMeta");
const themeSelect = document.getElementById("themeSelect");
const generateBtn = document.getElementById("generateBtn");
const favoriteBtn = document.getElementById("favoriteBtn");
const favoritesList = document.getElementById("favoritesList");

let currentQuote = null;

const loadFavorites = () => {
  const raw = localStorage.getItem(favoriteStorageKey);
  if (!raw) {
    return [];
  }
  try {
    return JSON.parse(raw);
  } catch (error) {
    console.warn("Failed to parse favorites", error);
    return [];
  }
};

const persistFavorites = (favorites) => {
  localStorage.setItem(favoriteStorageKey, JSON.stringify(favorites));
  renderFavorites(favorites);
};

const renderFavorites = (favorites = loadFavorites()) => {
  favoritesList.innerHTML = "";
  if (favorites.length === 0) {
    favoritesList.innerHTML = '<li class="favorite-row">No favorites yet. Save a quote you love.</li>';
    return;
  }
  favorites.forEach((quote) => {
    const row = document.createElement("li");
    row.className = "favorite-row";
    row.innerHTML = `
      <div>
        <strong>${quote.text}</strong>
        <p class="meta">${quote.author} · ${quote.theme}</p>
      </div>
      <button type="button" data-remove="${quote.id}">Remove</button>
    `;
    favoritesList.appendChild(row);
  });
};

const getFilteredQuotes = () => {
  const selectedTheme = themeSelect.value;
  if (selectedTheme === THEME_KEY) {
    return quotes;
  }
  return quotes.filter((quote) => quote.theme === selectedTheme);
};

const pickRandomQuote = () => {
  const pool = getFilteredQuotes();
  if (pool.length === 0) {
    return null;
  }
  return pool[Math.floor(Math.random() * pool.length)];
};

const displayQuote = (quote) => {
  if (!quote) {
    quoteTextEl.textContent = "No quotes available for the selected theme.";
    quoteMetaEl.textContent = "";
    favoriteBtn.disabled = true;
    currentQuote = null;
    return;
  }
  currentQuote = quote;
  quoteTextEl.textContent = `“${quote.text}”`;
  quoteMetaEl.textContent = `${quote.author} · ${quote.theme}`;
  favoriteBtn.disabled = false;
};

const addFavorite = () => {
  if (!currentQuote) return;
  const favorites = loadFavorites();
  const exists = favorites.some((item) => item.id === currentQuote.id);
  if (exists) {
    return;
  }
  favorites.push(currentQuote);
  persistFavorites(favorites);
};

const removeFavorite = (quoteId) => {
  const favorites = loadFavorites();
  const filtered = favorites.filter((quote) => quote.id !== quoteId);
  persistFavorites(filtered);
};

generateBtn.addEventListener("click", () => {
  displayQuote(pickRandomQuote());
});

themeSelect.addEventListener("change", () => {
  if (currentQuote && themeSelect.value !== currentQuote.theme && themeSelect.value !== THEME_KEY) {
    favoriteBtn.disabled = true;
    quoteTextEl.textContent = "Press \"Generate Quote\" to find a theme-specific match.";
    quoteMetaEl.textContent = "";
    currentQuote = null;
    return;
  }
  displayQuote(pickRandomQuote());
});

favoriteBtn.addEventListener("click", () => {
  addFavorite();
});

favoritesList.addEventListener("click", (event) => {
  const target = event.target;
  if (!(target instanceof HTMLElement)) return;
  const quoteId = target.dataset.remove;
  if (!quoteId) return;
  removeFavorite(quoteId);
});

document.addEventListener("DOMContentLoaded", () => {
  renderFavorites();
  displayQuote(pickRandomQuote());
});
