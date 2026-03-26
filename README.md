# Minutes of Meeting (MoM) - Audio-to-Summary Generator

A PyQt5 desktop application leveraging OpenAI's GPT-4 to transcribe meeting audio and automatically generate concise meeting minutes. Includes features like abstract summaries, key point extraction, action item detection, and sentiment analysis.

---

## Features

- 🎤 **Audio Transcription:** Convert meeting audio (speech) to text.
- 📝 **Abstract Summary Extraction:** Get a concise summary of the discussion.
- 🗂 **Key Points & Action Items:** Extract main points and actionable tasks.
- 😊 **Sentiment Analysis:** Understand the overall tone and emotion of the meeting.
- 🖥 **PyQt5 Desktop App:** Simple and intuitive local GUI interface.
- 🚀 **OpenAI GPT-4 Integration:** Powerful LLM-backed extraction and summary.

---

## Getting Started

### Requirements

- Python 3.7+
- [PyQt5](https://pypi.org/project/PyQt5/)
- [openai](https://pypi.org/project/openai/)
- OpenAI API key with GPT-4 access

### Installation

```bash
pip install PyQt5 openai
```

### Usage

1. **Clone or download** the repo.
2. **Set your OpenAI API key**  
   - You must provide your OpenAI API key in the `mom.py` file. _Do **not** hardcode the key if sharing code._
   - Consider adding a UI input for the API key or read from an environment variable.
3. **Run the PyQt UI:**  
   ```
   python pyqtui.py
   ```
   - The UI will show up. Follow prompts to input/upload audio and get summarized MoM.

---

## Project Structure

```
minutes-of-meeting/
├── mom.py         # Core logic for summary, action item & sentiment extraction
├── pyqtui.py      # PyQt5 GUI (simple main window)
├── README.md      # This file
├── selling.txt    # Notes and feature TODOs
```

---

## Example: How It Works

- The app transcribes your meeting audio (through STT - not included out-of-the-box).
- The raw transcription is sent to GPT-4-based functions in `mom.py`.
  - `abstract_summary_extraction(transcription)` for a high-level summary.
  - `sentiment_analysis(transcription)` to classify tone (positive/negative/neutral).
- All output is displayed in a structured way for easy copying/sharing.

---

## TODO / Improvements

- Add built-in **audio file upload** and **transcription** (currently expects transcribed text).
- API key setup via UI (not hardcoded).
- Error handling and user feedback.
- Export to PDF/Word.
- Packaged Windows executable (see `selling.txt` for notes).

---

## Credits

- Developed by [Raman Singh](https://github.com/r123singh)
- Uses OpenAI GPT-4 APIs for robust summarization.
- UI built with PyQt5.

---
