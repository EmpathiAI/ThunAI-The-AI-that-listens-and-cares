import os
from voice_engine import VoiceEngine

engine = VoiceEngine()

text = "I can understand how you feel.I am here for you.Take your time."

speaker_file = os.path.join(
    "voices",
    "Arul_voice.mp4"
)

output_file = engine.generate_voice(
    text=text,
    speaker_wav=speaker_file
)

print("Voice generated:", output_file)