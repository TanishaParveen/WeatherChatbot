# 🌤️ Weather Chatbot

A simple web-based weather chatbot that provides current weather information for any city worldwide. Built with Python Flask for the backend and HTML/CSS/JavaScript for the frontend.

## ✨ Features

- Get current weather conditions for any city
- Clean and responsive user interface
- Real-time weather updates
- No API key required (uses Open-Meteo's free API)
- Detailed weather information including temperature, conditions, and wind speed

## 🛠️ Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Web browser with JavaScript enabled

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/weather-chatbot.git
   cd weather-chatbot
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv venv
   .\venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🏃‍♂️ Running the Application

1. **Start the Flask development server**
   ```bash
   python app.py
   ```

2. **Open your web browser and visit**
   ```
   http://127.0.0.1:5000
   ```

3. **Start chatting!**
   - Enter a city name in the chat input
   - Press Enter or click the send button
   - Get instant weather information

## 🏗️ Project Structure

```
weather-chatbot/
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── static/
│   ├── script.js      # Frontend JavaScript
│   └── style.css      # Styling
├── templates/
│   └── index.html     # Main HTML template
└── README.md          # This file
```

## 🌐 API Used

This project uses the [Open-Meteo](https://open-meteo.com/) API for weather data, which provides free access without requiring an API key.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Open-Meteo](https://open-meteo.com/) for the free weather API
- [Flask](https://flask.palletsprojects.com/) for the web framework
- All contributors who helped improve this project

---

<div align="center">
  Made with ❤️ by Your Name
</div>
