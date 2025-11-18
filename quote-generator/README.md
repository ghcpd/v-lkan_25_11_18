# Random Quote Generator

A beautiful, interactive web application for generating random quotes with theme filtering and favorite quotes management.

## Features

- **Random Quote Generation**: Click a button to get random quotes
- **Theme Filtering**: Filter quotes by theme (Inspirational, Humor, Love, or All)
- **Favorite Quotes**: Save your favorite quotes using LocalStorage
- **Clean UI**: Modern, responsive design with smooth animations
- **Dynamic Updates**: Real-time DOM updates for all interactions

## Usage

1. **Open the application:**
   - Simply open `index.html` in your web browser
   - No server or installation required!

2. **Generate Quotes:**
   - Click the "Generate Quote" button to get a random quote
   - Use the theme dropdown to filter by specific themes

3. **Save Favorites:**
   - Click "Add to Favorites" (❤️) to save a quote
   - View all your favorites in the "Your Favorite Quotes" section
   - Click "Remove" to delete quotes from your favorites

## File Structure

```
quote-generator/
├── index.html      # Main HTML structure
├── styles.css      # Styling and animations
├── quotes.js       # Quote database and utility functions
├── app.js         # Main application logic
└── README.md      # This file
```

## Browser Compatibility

Works in all modern browsers:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Opera (latest)

## LocalStorage

Favorites are stored locally in your browser using LocalStorage. They persist across browser sessions but are specific to each browser/device.

## Customization

### Adding More Quotes

Edit `quotes.js` and add quotes to the respective theme arrays:

```javascript
inspirational: [
    { text: "Your quote here", author: "Author Name" },
    // Add more quotes...
]
```

### Changing Themes

Modify the theme options in `index.html`:

```html
<option value="your-theme">Your Theme Name</option>
```

Then add the corresponding quotes array in `quotes.js`.

## License

Free to use and modify as needed.

