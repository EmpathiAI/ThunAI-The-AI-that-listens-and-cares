import os
from TTS.api import TTS
from pydub import AudioSegment
from pydub.effects import compress_dynamic_range


class VoiceEngine:
    def __init__(self, model_name="tts_models/multilingual/multi-dataset/xtts_v2"):
        print("Loading XTTS model...")
        self.tts = TTS(model_name)
        print("Model loaded successfully!")

    def convert_to_wav(self, input_path):
        if input_path.lower().endswith(".wav"):
            return input_path

        print("Converting audio to WAV format...")
        audio = AudioSegment.from_file(input_path)
        wav_path = "temp_speaker.wav"
        audio.export(wav_path, format="wav")
        return wav_path

    def enhance_emotion(self, input_path, output_path):
        """
        Keeps original speed and pitch.
        Only applies gentle compression for warmth.
        """
        audio = AudioSegment.from_wav(input_path)

        # Gentle compression only
        compressed = compress_dynamic_range(
            audio,
            threshold=-20.0,
            ratio=2.0
        )

        compressed.export(output_path, format="wav")

    def clone_voice(self, text, speaker_wav, output_path="output_eng.wav"):
        speaker_wav = self.convert_to_wav(speaker_wav)

        print("Generating English voice with natural accent...")

        self.tts.tts_to_file(
            text=text,
            speaker_wav=speaker_wav,
            language="en",
            file_path=output_path
        )

        # Apply emotional enhancement
        self.enhance_emotion(output_path, output_path)

        return output_path

    def generate_voice(self, text, speaker_wav=None):
        output_file = "output_eng.wav"

        if speaker_wav:
            return self.clone_voice(
                text=text,
                speaker_wav=speaker_wav,
                output_path=output_file
            )
        else:
            print("Using default English voice...")
            self.tts.tts_to_file(
                text=text,
                language="en",
                file_path=output_file
            )

            self.enhance_emotion(output_file, output_file)

            return output_file