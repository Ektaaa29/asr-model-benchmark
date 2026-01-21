import whisper
import os

MODEL_NAME = "base"
AUDIO_DIR = "data/sample_audio"
OUTPUT_FILE = "results/whisper_predictions.txt"

os.makedirs("results", exist_ok=True)

model = whisper.load_model(MODEL_NAME)

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for file in os.listdir(AUDIO_DIR):
        if file.endswith(".wav"):
            file_id = file.replace(".wav", "")
            audio_path = os.path.join(AUDIO_DIR, file)

            result = model.transcribe(audio_path)
            text = result["text"].strip().lower()

            out.write(f"{file_id} {text}\n")
            print(f"Transcribed: {file}")
