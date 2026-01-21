# ASR Model Benchmarking Assignment

## Overview
This project evaluates an Automatic Speech Recognition (ASR) system using the Whisper base model.  
The objective is to generate speech-to-text transcriptions and evaluate performance using Word Error Rate (WER).

---

## Project Structure
asr-model-benchmark/
├── data/
│ ├── *.wav
│ └── ground_truth.txt
├── scripts/
│ ├── run_whisper.py
│ └── calculate_wer.py
├── results/
│ └── whisper_predictions.txt
├── README.md

---

## Dataset
- Audio format: WAV
- Language: English
- Ground truth provided in text format

---

## Model Used
- Whisper (base)
- Pretrained model
- No fine-tuning applied

---

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install openai-whisper torch jiwer

---

## Dataset
- Audio format: WAV
- Language: English
- Ground truth provided in text format

---

## Model Used
- Whisper (base)
- Pretrained model
- No fine-tuning applied

---

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install openai-whisper torch jiwer
Evaluation

Word Error Rate (WER) is used as the evaluation metric.

python scripts/calculate_wer.py

Results
Model	WER
Whisper (base)	0.3077

Conclusion

The Whisper base model achieved a WER of 0.3077 without fine-tuning.
This demonstrates baseline ASR performance and provides scope for improvement using larger models or fine-tuning.