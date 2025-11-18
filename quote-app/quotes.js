// Quote Database
const quotesDatabase = {
    inspirational: [
        { text: "The only way to do great work is to love what you do.", author: "Steve Jobs" },
        { text: "Believe you can and you're halfway there.", author: "Theodore Roosevelt" },
        { text: "It does not matter how slowly you go as long as you do not stop.", author: "Confucius" },
        { text: "Everything you've ever wanted is on the other side of fear.", author: "George Addair" },
        { text: "Success is not final, failure is not fatal: it is the courage to continue that counts.", author: "Winston Churchill" },
        { text: "Hardships often prepare ordinary people for an extraordinary destiny.", author: "C.S. Lewis" },
        { text: "The future belongs to those who believe in the beauty of their dreams.", author: "Eleanor Roosevelt" },
        { text: "It is during our darkest moments that we must focus to see the light.", author: "Aristotle" },
        { text: "You are never too old to set another goal or to dream a new dream.", author: "C.S. Lewis" },
        { text: "The only impossible journey is the one you never begin.", author: "Tony Robbins" }
    ],
    humor: [
        { text: "I'm not superstitious, but I am a little stitious.", author: "Michael Scott" },
        { text: "I told my wife she was drawing her eyebrows too high. She looked surprised.", author: "Unknown" },
        { text: "I'm on a whiskey diet. I've lost three days already.", author: "Tommy Cooper" },
        { text: "Why do they call it rush hour when nothing moves?", author: "Robin Williams" },
        { text: "I intend to live forever. So far, so good.", author: "Steven Wright" },
        { text: "Age is of no importance unless you're a cheese.", author: "Billie Burke" },
        { text: "I'm writing a book. I've got the page numbers done.", author: "Steven Wright" },
        { text: "The road to success is dotted with many tempting parking spaces.", author: "Will Rogers" },
        { text: "Before you marry a person, you should first make them use a computer with slow Internet to see who they really are.", author: "Will Ferrell" },
        { text: "I haven't slept for ten days, because that would be too long.", author: "Mitch Hedberg" }
    ],
    love: [
        { text: "The best thing to hold onto in life is each other.", author: "Audrey Hepburn" },
        { text: "Love is composed of a single soul inhabiting two bodies.", author: "Aristotle" },
        { text: "Where there is love there is life.", author: "Mahatma Gandhi" },
        { text: "You know you're in love when you can't fall asleep because reality is finally better than your dreams.", author: "Dr. Seuss" },
        { text: "Being deeply loved by someone gives you strength, while loving someone deeply gives you courage.", author: "Lao Tzu" },
        { text: "Love is not about how many days, months, or years you have been together. Love is about how much you love each other every single day.", author: "Unknown" },
        { text: "The greatest happiness of life is the conviction that we are loved.", author: "Victor Hugo" },
        { text: "Love doesn't make the world go round. Love is what makes the ride worthwhile.", author: "Franklin P. Jones" },
        { text: "To love and be loved is to feel the sun from both sides.", author: "David Viscott" },
        { text: "The best and most beautiful things in this world cannot be seen or even heard, but must be felt with the heart.", author: "Helen Keller" }
    ],
    wisdom: [
        { text: "The only true wisdom is in knowing you know nothing.", author: "Socrates" },
        { text: "The journey of a thousand miles begins with one step.", author: "Lao Tzu" },
        { text: "In the middle of difficulty lies opportunity.", author: "Albert Einstein" },
        { text: "An unexamined life is not worth living.", author: "Socrates" },
        { text: "Turn your wounds into wisdom.", author: "Oprah Winfrey" },
        { text: "The only way to make sense out of change is to plunge into it, move with it, and join the dance.", author: "Alan Watts" },
        { text: "We cannot solve our problems with the same thinking we used when we created them.", author: "Albert Einstein" },
        { text: "Yesterday I was clever, so I wanted to change the world. Today I am wise, so I am changing myself.", author: "Rumi" },
        { text: "The mind is everything. What you think you become.", author: "Buddha" },
        { text: "Knowing yourself is the beginning of all wisdom.", author: "Aristotle" }
    ],
    success: [
        { text: "Success is not the key to happiness. Happiness is the key to success.", author: "Albert Schweitzer" },
        { text: "Don't watch the clock; do what it does. Keep going.", author: "Sam Levenson" },
        { text: "The way to get started is to quit talking and begin doing.", author: "Walt Disney" },
        { text: "Success usually comes to those who are too busy to be looking for it.", author: "Henry David Thoreau" },
        { text: "Opportunities don't happen. You create them.", author: "Chris Grosser" },
        { text: "Don't be afraid to give up the good to go for the great.", author: "John D. Rockefeller" },
        { text: "I find that the harder I work, the more luck I seem to have.", author: "Thomas Jefferson" },
        { text: "Success is walking from failure to failure with no loss of enthusiasm.", author: "Winston Churchill" },
        { text: "The only place where success comes before work is in the dictionary.", author: "Vidal Sassoon" },
        { text: "If you are not willing to risk the usual, you will have to settle for the ordinary.", author: "Jim Rohn" }
    ]
};

// Get all quotes from all themes
function getAllQuotes() {
    const allQuotes = [];
    for (const theme in quotesDatabase) {
        quotesDatabase[theme].forEach(quote => {
            allQuotes.push({
                text: quote.text,
                author: quote.author,
                theme: theme
            });
        });
    }
    return allQuotes;
}
