# Speechmatics Audio Transcriber

A simple, graphical tool for Windows that uploads audio/video files to Speechmatics and automatically downloads highly accurate `.txt` and `.json` transcripts. 

It handles large files securely and includes a custom dictionary for industry-specific jargon.

## 1. Prerequisites (One-time setup)
You need to install Python on your computer to run this script.
1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest version for Windows.
2. Run the installer. **CRITICAL STEP:** At the very bottom of the first installation screen, you must check the box that says **"Add Python.exe to PATH"** before clicking Install.

## 2. Install Required Packages
Once Python is installed:
1. Open the **Command Prompt** (Press the Windows key, type `cmd`, and hit Enter).
2. Type the following command and press Enter:
   ```cmd
   pip install requests
   ```

## 3. Set Your API Key
You need a Speechmatics API key to process the audio securely.
1. Log into your [Speechmatics Dashboard](https://portal.speechmatics.com/) and generate a new API Key.
2. Open the **Command Prompt** and type the following (replace `YOUR_KEY_HERE` with your actual key, keeping the quote marks):
   ```cmd
   setx SPEECHMATICS_API_KEY "YOUR_KEY_HERE"
   ```
3. **Close the Command Prompt window** so the computer registers the new key.

## 4. How to Use
1. Download or save the `transcribe.py` file to your computer.
2. Double-click `transcribe.py` (or run `python transcribe.py` in your Command Prompt).
3. A file picker window will pop up. Select the audio or video files you want to transcribe.
4. The tool will run in the background. A popup box will tell you when it is finished!
5. Your new `.txt` and `.json` files will be saved in the exact same folder as your original audio file.

## Optional: Custom Dictionary
If the AI struggles with specific industry terms, open `transcribe.py` in Notepad or any text editor, find the `custom_words` list (line 29), and add your own jargon:
```python
custom_words =["SIPP", "ISA"]
```
