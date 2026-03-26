import json
import os
import time
import tkinter as tk
from tkinter import filedialog, messagebox

import requests

# Speechmatics V2 API endpoint
API_URL = "https://asr.api.speechmatics.com/v2"


def get_api_key():
    """Retrieve the API key from environment variables."""
    api_key = os.environ.get("SPEECHMATICS_API_KEY")
    if not api_key:
        messagebox.showerror(
            "Error", "SPEECHMATICS_API_KEY environment variable not set."
        )
        exit(1)
    return api_key


def submit_job(file_path, api_key):
    url = f"{API_URL}/jobs/"
    headers = {"Authorization": f"Bearer {api_key}"}

    # Added 'additional_vocab' to handle technical terms
    custom_words = ["ARAM", "Shyvana"] # League of Legends terms

    config = {
        "type": "transcription",
        "transcription_config": {
            "language": "en",
            "operating_point": "enhanced",
            "output_locale": "en-GB",
            "diarization": "speaker",
            "enable_entities": True,
            "additional_vocab": [{"content": word} for word in custom_words],
        },
    }

    print(f"Uploading {os.path.basename(file_path)}...")
    with open(file_path, "rb") as f:
        files = {
            "data_file": (os.path.basename(file_path), f, "application/octet-stream"),
            "config": (None, json.dumps(config), "application/json"),
        }
        response = requests.post(url, headers=headers, files=files)

    if response.status_code in [200, 201]:
        return response.json().get("id")
    else:
        print(f"Error submitting job: {response.status_code} - {response.text}")
        return None


def wait_for_job(job_id, api_key):
    """Polls the API until the transcription is finished."""
    url = f"{API_URL}/jobs/{job_id}"
    headers = {"Authorization": f"Bearer {api_key}"}

    print("Waiting for transcription to complete (this may take a few minutes)...")
    while True:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            status = response.json().get("job", {}).get("status")
            if status == "done":
                return True
            elif status in ["failed", "rejected", "deleted", "expired"]:
                print(f"Job failed with status: {status}")
                return False
        else:
            print("Error polling job status.")
            return False

        time.sleep(5)  # Wait 5 seconds before checking again


def download_results(job_id, api_key, base_path):
    headers = {"Authorization": f"Bearer {api_key}"}

    formats = {
        "txt": f"{API_URL}/jobs/{job_id}/transcript?format=txt",
        "json": f"{API_URL}/jobs/{job_id}/transcript",  # Default is JSON
    }

    for ext, url in formats.items():
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            file_name = f"{base_path}.{ext}"
            with open(file_name, "w", encoding="utf-8") as f:
                # If it's JSON, let's pretty-print it so it's readable
                if ext == "json":
                    json_data = response.json()
                    f.write(json.dumps(json_data, indent=4))
                else:
                    f.write(response.text)
            print(f"Saved: {file_name}")
        else:
            print(f"Failed to download {ext} format. Status: {response.status_code}")


def main():
    # Hide the main Tkinter window
    root = tk.Tk()
    root.withdraw()

    api_key = get_api_key()

    # Open file picker
    file_paths = filedialog.askopenfilenames(
        title="Select Audio/Video Files for Transcription",
        filetypes=[
            ("Media Files", "*.mp4 *.m4a *.wav *.mp3 *.mkv"),
            ("All Files", "*.*"),
        ],
    )

    if not file_paths:
        print("No files selected. Exiting.")
        return

    results = []

    for path in file_paths:
        base_path = os.path.splitext(path)[0]
        file_name = os.path.basename(path)

        job_id = submit_job(path, api_key)
        if job_id:
            success = wait_for_job(job_id, api_key)
            if success:
                download_results(job_id, api_key, base_path)
                results.append(f"✅ {file_name} - Success")
            else:
                results.append(f"❌ {file_name} - Processing Failed")
        else:
            results.append(f"❌ {file_name} - Upload Failed")

    # Show final summary
    messagebox.showinfo("Transcription Complete", "\n".join(results))


if __name__ == "__main__":
    main()
