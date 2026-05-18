import zipfile
import json

model_path = "lstm_model.keras"

with zipfile.ZipFile(model_path, "r") as z:
    with z.open("metadata.json") as f:
        metadata = json.load(f)

print(metadata)