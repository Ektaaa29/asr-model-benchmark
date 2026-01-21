from jiwer import wer

ground_truth = {}
predictions = {}

with open("data/ground_truth.txt", "r", encoding="utf-8") as gt:
    for line in gt:
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            ground_truth[parts[0]] = parts[1]

with open("results/whisper_predictions.txt", "r", encoding="utf-8") as pred:
    for line in pred:
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            predictions[parts[0]] = parts[1]

refs = []
hyps = []

for key in ground_truth:
    if key in predictions:
        refs.append(ground_truth[key])
        hyps.append(predictions[key])

error = wer(refs, hyps)
print(f"Whisper WER: {error:.4f}")
