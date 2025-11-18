// Quote database organized by theme
const quotesDatabase = {
    inspirational: [
        { text: "The only way to do great work is to love what you do.", author: "Steve Jobs" },
        { text: "Innovation distinguishes between a leader and a follower.", author: "Steve Jobs" },
        { text: "Life is what happens to you while you're busy making other plans.", author: "John Lennon" },
        { text: "The future belongs to those who believe in the beauty of their dreams.", author: "Eleanor Roosevelt" },
        { text: "It is during our darkest moments that we must focus to see the light.", author: "Aristotle" },
        { text: "Success is not final, failure is not fatal: it is the courage to continue that counts.", author: "Winston Churchill" },
        { text: "The only impossible journey is the one you never begin.", author: "Tony Robbins" },
        { text: "In the middle of difficulty lies opportunity.", author: "Albert Einstein" },
        { text: "Believe you can and you're halfway there.", author: "Theodore Roosevelt" },
        { text: "The way to get started is to quit talking and begin doing.", author: "Walt Disney" },
        { text: "Don't let yesterday take up too much of today.", author: "Will Rogers" },
        { text: "You learn more from failure than from success.", author: "Unknown" },
        { text: "If you are working on something exciting that you really care about, you don't have to be pushed. The vision pulls you.", author: "Steve Jobs" },
        { text: "People who are crazy enough to think they can change the world, are the ones who do.", author: "Rob Siltanen" },
        { text: "We may encounter many defeats but we must not be defeated.", author: "Maya Angelou" }
    ],
    humor: [
        { text: "I'm not arguing, I'm just explaining why I'm right.", author: "Unknown" },
        { text: "I told my wife she was drawing her eyebrows too high. She looked surprised.", author: "Unknown" },
        { text: "I'm not lazy, I'm just in energy-saving mode.", author: "Unknown" },
        { text: "I don't need a hairstylist, my pillow gives me a new hairstyle every morning.", author: "Unknown" },
        { text: "I'm on a whiskey diet. I've lost three days already.", author: "Tommy Cooper" },
        { text: "The early bird might get the worm, but the second mouse gets the cheese.", author: "Unknown" },
        { text: "I'm not procrastinating, I'm just prioritizing my tasks in a different order.", author: "Unknown" },
        { text: "I told my computer I needed a break, and now it won't stop sending me Kit-Kat ads.", author: "Unknown" },
        { text: "I'm not saying I'm Wonder Woman, I'm just saying no one has ever seen me and Wonder Woman in the same room together.", author: "Unknown" },
        { text: "I'm not short, I'm just concentrated awesome.", author: "Unknown" },
        { text: "I don't always test my code, but when I do, I do it in production.", author: "Unknown" },
        { text: "I'm not superstitious, but I am a little stitious.", author: "Michael Scott" },
        { text: "I'm not arguing, I'm just explaining why I'm right.", author: "Unknown" },
        { text: "I'm not lazy, I'm just on my energy-saving mode.", author: "Unknown" },
        { text: "I'm not saying I'm Batman, but have you ever seen me and Batman in the same room?", author: "Unknown" }
    ],
    love: [
        { text: "The best thing to hold onto in life is each other.", author: "Audrey Hepburn" },
        { text: "Love is composed of a single soul inhabiting two bodies.", author: "Aristotle" },
        { text: "Being deeply loved by someone gives you strength, while loving someone deeply gives you courage.", author: "Lao Tzu" },
        { text: "Love is not about how many days, months, or years you have been together. Love is about how much you love each other every single day.", author: "Unknown" },
        { text: "The best love is the kind that awakens the soul and makes us reach for more.", author: "Nicholas Sparks" },
        { text: "Love recognizes no barriers. It jumps hurdles, leaps fences, penetrates walls to arrive at its destination full of hope.", author: "Maya Angelou" },
        { text: "I saw that you were perfect, and so I loved you. Then I saw that you were not perfect and I loved you even more.", author: "Angelita Lim" },
        { text: "Love is friendship that has caught fire.", author: "Ann Landers" },
        { text: "The greatest thing you'll ever learn is just to love and be loved in return.", author: "Eden Ahbez" },
        { text: "Love is when the other person's happiness is more important than your own.", author: "H. Jackson Brown Jr." },
        { text: "A successful marriage requires falling in love many times, always with the same person.", author: "Mignon McLaughlin" },
        { text: "Love is not finding someone to live with. It's finding someone you can't live without.", author: "Rafael Ortiz" },
        { text: "The best and most beautiful things in this world cannot be seen or even heard, but must be felt with the heart.", author: "Helen Keller" },
        { text: "Love is like the wind, you can't see it but you can feel it.", author: "Nicholas Sparks" },
        { text: "I have found the one whom my soul loves.", author: "Song of Solomon 3:4" }
    ]
};

// Function to get all quotes or quotes by theme
function getQuotesByTheme(theme) {
    if (theme === 'all') {
        // Return all quotes from all themes
        return Object.values(quotesDatabase).flat();
    }
    return quotesDatabase[theme] || [];
}

// Function to get a random quote from a specific theme
function getRandomQuote(theme = 'all') {
    const quotes = getQuotesByTheme(theme);
    if (quotes.length === 0) {
        return null;
    }
    const randomIndex = Math.floor(Math.random() * quotes.length);
    return {
        ...quotes[randomIndex],
        theme: theme === 'all' ? getThemeForQuote(quotes[randomIndex]) : theme
    };
}

// Helper function to determine theme for a quote when 'all' is selected
function getThemeForQuote(quote) {
    for (const [theme, quotes] of Object.entries(quotesDatabase)) {
        if (quotes.some(q => q.text === quote.text && q.author === quote.author)) {
            return theme;
        }
    }
    return 'unknown';
}

