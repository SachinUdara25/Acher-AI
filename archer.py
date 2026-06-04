import os
import time
import threading
import speech_recognition as sr
from gtts import gTTS
import pygame
from google import genai
from pathlib import Path

# Placeholder for configuration
API_KEY = "YOUR_GEMINI_API_KEY"
client = genai.Client(api_key=API_KEY)

class ArcherAI:
    def __init__(self):
        self.model_id = 'gemini-2.0-flash'
        self.is_listening = False
        self.is_speaking = False

        # Initialize Pygame for Avatar
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((400, 400))
        pygame.display.set_caption("Archer AI")

    def listen(self):
        """Listen for the wake word 'Archer' and capture Sinhala speech."""
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening for 'Archer'...")
            audio = recognizer.listen(source)
            try:
                text = recognizer.recognize_google(audio)
                if "archer" in text.lower():
                    print("Wake word detected!")
                    print("Listening for command in Sinhala...")
                    audio = recognizer.listen(source)
                    sinhala_text = recognizer.recognize_google(audio, language="si-LK")
                    print(f"Recognized: {sinhala_text}")
                    return sinhala_text
            except Exception as e:
                print(f"Error: {e}")
        return None

    def process_command(self, text):
        """Process the recognized text."""
        if not text:
            return

        # Check for file search command (in Sinhala)
        # Sinhala for "find file" is often "ගොනුව සොයන්න" (gonuva soyanna)
        # or just naming the file.
        if "සොයන්න" in text or "find" in text.lower():
            filename = text.replace("සොයන්න", "").replace("find", "").strip()
            result = self.find_file(filename)
            self.speak(result)
            return

        # Use Gemini for other queries (including oil prices)
        try:
            response = client.models.generate_content(
                model=self.model_id,
                contents=f"Please respond in Sinhala. {text}"
            )
            self.speak(response.text)
        except Exception as e:
            print(f"Gemini Error: {e}")
            self.speak("සමාවන්න, මට එම ප්‍රශ්නයට පිළිතුරු දීමට නොහැක.") # Sorry, I can't answer that question.

    def speak(self, text):
        """Convert text to Sinhala speech and animate avatar."""
        print(f"Speaking: {text}")
        if not text:
            return

        try:
            tts = gTTS(text=text, lang='si')
            tts.save("response.mp3")

            # Start audio
            pygame.mixer.music.load("response.mp3")
            pygame.mixer.music.play()

            self.is_speaking = True

            # Duration check (approximate or wait for mixer)
            while pygame.mixer.music.get_busy():
                # Mouth movement logic will be handled in the main loop
                # based on self.is_speaking
                time.sleep(0.1)

            self.is_speaking = False
        except Exception as e:
            print(f"TTS Error: {e}")

    def find_file(self, filename):
        """Search for a file on the laptop (limited depth for performance)."""
        print(f"Searching for: {filename}")
        search_path = str(Path.home())
        max_depth = 3
        current_path_depth = search_path.count(os.sep)

        for root, dirs, files in os.walk(search_path):
            depth = root.count(os.sep) - current_path_depth
            if depth > max_depth:
                del dirs[:] # Don't go deeper
                continue

            for file in files:
                if filename.lower() in file.lower():
                    full_path = os.path.join(root, file)
                    return f"මම ගොනුව සොයා ගත්තා. එය තිබෙන්නේ මෙහි: {full_path}"
        return "සමාවන්න, මට එම ගොනුව සොයා ගැනීමට නොහැකි විය."

    def run(self):
        """Main loop for the agent."""
        running = True
        clock = pygame.time.Clock()

        # Simple Avatar colors
        AVATAR_COLOR = (50, 150, 250)
        MOUTH_COLOR = (255, 100, 100)

        # Start listening in a separate thread to not block UI
        listen_thread = threading.Thread(target=self.continuous_listen, daemon=True)
        listen_thread.start()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.screen.fill((255, 255, 255))

            # Draw Head
            pygame.draw.circle(self.screen, AVATAR_COLOR, (200, 200), 100)
            # Draw Eyes
            pygame.draw.circle(self.screen, (0,0,0), (160, 180), 10)
            pygame.draw.circle(self.screen, (0,0,0), (240, 180), 10)

            # Draw Mouth
            if self.is_speaking:
                # Animate mouth (oscillate size)
                mouth_height = 10 + 20 * (time.time() % 0.5 > 0.25)
                pygame.draw.ellipse(self.screen, MOUTH_COLOR, (175, 240, 50, mouth_height))
            else:
                pygame.draw.line(self.screen, MOUTH_COLOR, (175, 250), (225, 250), 5)

            pygame.display.flip()
            clock.tick(30)

        pygame.quit()

    def continuous_listen(self):
        while True:
            text = self.listen()
            if text:
                self.process_command(text)

if __name__ == "__main__":
    archer = ArcherAI()
    archer.run()
