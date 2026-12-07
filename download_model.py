from pathlib import Path
from huggingface_hub import snapshot_download

root_dir = Path(__file__).parent

models = {
    "stt": {
        "repo_id": "Systran/faster-whisper-small",
        "local_dir": root_dir / "data/models/stt/faster-whisper-small"
    },
    "tts": {
        "repo_id": "ResembleAI/chatterbox-turbo",
        "local_dir": root_dir / "data/models/tts/chatterbox-turbo"
    },
    "embeddings": {
        "repo_id": "sentence-transformers/all-MiniLM-L6-v2",
        "local_dir": root_dir / "data/models/embeddings/all-MiniLM-L6-v2",
    },
}

def download_model():
    for model_name, model_info in models.items():
        repo_id = model_info["repo_id"]
        local_dir = model_info["local_dir"]

        # Create the local directory if it doesn't exist
        local_dir.mkdir(parents=True, exist_ok=True)

        # Download the model from Hugging Face Hub
        print(f"Downloading {model_name} model from {repo_id} to {local_dir}...")
        snapshot_download(repo_id=repo_id, cache_dir=local_dir)


if __name__ == "__main__":
    download_model()