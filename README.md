# Archer-AI

Archer-AI is a Sinhala-speaking AI agent with a visual avatar. It can answer questions in Sinhala, provide real-time information (like oil prices) via Gemini, and find files on your local system.

## Features
- **Sinhala STT**: Understands spoken Sinhala.
- **Sinhala TTS**: Responds in a natural Sinhala voice.
- **Avatar Animation**: A simple visual avatar that moves its mouth while speaking.
- **File Search**: Can find files on your laptop based on Sinhala commands.
- **Gemini Powered**: Uses Google Gemini for advanced conversational capabilities.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: On Linux, you may need `portaudio19-dev` installed.*

2. **Configure API Key**:
   Open `archer.py` and replace `YOUR_GEMINI_API_KEY` with your actual Google Gemini API key.

3. **Run the Agent**:
   ```bash
   python archer.py
   ```

## Usage
1. Say "**Archer**" to wake up the agent.
2. Ask a question in Sinhala (e.g., "තෙල් මිල අද කොහොමද?" - How are oil prices today?).
3. To find a file, say "Archer" followed by "**[file_name] සොයන්න**".

## Releasing as Software
To package Archer-AI as a standalone executable for any laptop, use `PyInstaller`:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Create the executable:
   ```bash
   pyinstaller --onefile --noconsole archer.py
   ```
   This will generate a single `.exe` (on Windows) or a binary (on Linux/Mac) in the `dist` folder that you can share.
