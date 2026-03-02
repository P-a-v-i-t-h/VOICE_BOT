# 🤖 Voice Bot - Jarvis

A Python-based AI voice assistant that listens to voice commands and responds intelligently using text-to-speech. Named after the famous AI assistant "Jarvis," this bot can perform a variety of tasks through natural voice interaction.

## ✨ Features

- **Voice Recognition**: Listens to microphone input and converts speech to text using Google Speech Recognition API
- **Text-to-Speech**: Responds to user commands with natural speech synthesis using pyttsx3
- **Smart Greetings**: Greets users based on time of day (morning, afternoon, evening)
- **Wikipedia Integration**: Fetch information from Wikipedia by voice command
- **Web Browsing**: Open websites via voice commands
- **Screenshot Capture**: Take screenshots and save them to your Pictures folder
- **Joke Generator**: Get random jokes to lighten the mood
- **System Commands**: Execute various system operations
- **Time & Date Information**: Get current time and date on demand
- **Email Integration**: Send emails through voice commands

## 🛠️ Requirements

### System Requirements
- Python 3.7+
- Microphone (for voice input)
- Speaker (for audio output)

### Python Dependencies
- `pyttsx3` - Text-to-speech engine
- `speech_recognition` - Speech recognition library
- `wikipedia` - Wikipedia API wrapper
- `pyautogui` - GUI automation for screenshots
- `pyjokes` - Joke generation
- `pyaudio` - Audio interface
- `pillow` (PIL) - Image library

## 📦 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/Voice_Bot.git
cd Voice_Bot
```

### 2. Create a Virtual Environment (Recommended)
```bash
# On Windows
python -m venv env
env\Scripts\activate

# On macOS/Linux
python3 -m venv env
source env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Run the Voice Assistant
```bash
python app.py
```

Once started, Jarvis will:
1. Greet you with a time-appropriate welcome message
2. Listen for your voice commands
3. Process and respond to your requests

### Example Commands
- **"What time is it?"** - Get current time
- **"What's today's date?"** - Get current date
- **"Tell me a joke"** - Hear a random joke
- **"Wikipedia [topic]"** - Get information about a topic
- **"Open [website]"** - Open a website (e.g., "Open Google")
- **"Take a screenshot"** - Capture and save a screenshot
- **"Send email"** - Send an email (with prompts for recipient and content)

## ⚙️ Configuration

### Adjust Voice Settings
Edit the voice properties in `app.py`:

```python
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # 0 for male, 1 for female
engine.setProperty('rate', 150)            # Speech rate (default: 200)
engine.setProperty('volume', 1)            # Volume (0.0 to 1.0)
```

### Change Assistant Name
Edit `assistant_name.txt` to customize the assistant's name:
```
jarvis
```

## 📁 Project Structure

```
Voice_Bot/
├── app.py                   # Main application file
├── utils.py               # Utility functions
├── requirements.txt       # Project dependencies
├── assistant_name.txt     # Assistant name configuration
└── README.md             # This file
```

## 🔧 Troubleshooting

### "takeCommand is not defined"
Ensure `utils.py` is in the same directory as `app.py` and contains the `takeCommand()` function.

### Microphone not detected
- Check that your microphone is connected and recognized by your system
- Verify microphone permissions are granted
- Test with: `python -c "import pyaudio; print('PyAudio works!')"`

### Google Speech Recognition fails
- Ensure you have an active internet connection
- Google's Speech Recognition API may occasionally be unavailable
- Try again after a few seconds

### Text-to-speech not working
- On Windows, ensure audio drivers are up to date
- Check system volume is not muted
- Try: `pyttsx3.init()` to test the TTS engine

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 💬 Future Enhancements

- [ ] Integration with more web services (Weather, News, etc.)
- [ ] Custom voice training
- [ ] Multi-language support
- [ ] GUI Interface
- [ ] Integration with smart home devices
- [ ] Improved NLP for better command understanding
- [ ] Database for storing preferences

## 📧 Contact & Support

For questions, suggestions, or issues, please open an issue on GitHub or contact the project maintainer.

---

**Enjoy interacting with Jarvis! 🎙️**