# 🎬 abah_viz — Agentic Video Highlights Extractor

An agentic video processing tool that extracts relevant moments from raw video footage based on user-defined scenic criteria and stitches them into a cohesive highlight reel.

---

## 📖 Table of Contents
- [Overview](#-overview)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Credits](#-credits)
- [Contacts](#-contacts)
- [Buy Me a Coffee](#-buy-me-a-coffee)

---

## 📌 Overview

This project utilizes an agentic workflow powered by local LLMs/VLMs (such as **`InternVL3_5:4B`**) to:
- Analyze video content frame-by-frame.
- Detect scenes matching user-defined descriptions of "scenic" moments.
- Automatically cut and stitch relevant segments into a finished highlight reel.

---

## ⚙️ Prerequisites

- **Python:** `3.12.13` (or Python `3.12+`)
- **Ollama:** Installed and running locally
- **Source Footage:** Input videos must contain sufficient sightings of the elements you define as "scenic."

---

## 📥 Installation

1. **In the file and navigate to the project root:**

2. **Set up your Python environment:**
   Ensure you are using Python 3.12.13, then install the package in editable mode:
   ```bash
   pip install -e .
   ```

3. **Pull the required Ollama model:**
   ```bash
   ollama pull blaifa/InternVL3_5:4B
   ```

---

## 🚀 Usage

1. **Start Ollama service:**
   ```bash
   ollama serve
   ```

2. **Prepare your video:**
   Place your source video file inside the `src/abah_viz` directory (e.g., `me.mp4`).

3. **Run the CLI tool:**
   ```bash
   abah_viz
   ```

4. **Follow the interactive prompts:**
   - **Scenic Criteria:** Enter a description/list of what you consider scenic (e.g., *sunsets, mountain ridges, ocean waves, no buildings and no graffiti*).
   - **Video Filename:** Enter the exact filename including extension (e.g., `me.mp4`).
   - **Target Frame Count:** Specify the desired number of frames for the final highlight video.

> [!WARNING]  
> **Frame Count Notice:** Setting a high frame count is risky if the source video does not contain enough scenic moments matching your criteria.
---
## ⚠️ Known Issues & Limitations

> [!NOTE]
> **False Positives on Excluded Criteria:** The model may occasionally retain frames containing elements intended for exclusion, particularly when those elements appear in subtle, obscure, or partial forms. Using a higher-performance vision model may resolve this behavior; however, testing with larger models is currently limited by local hardware constraints.
> The video also has no audio.

## 👥 Credits

- **Author:** John Abah

---

## 📬 Contacts

- **Email:** [john.abah@stud.hshl.de](mailto:john.abah@stud.hshl.de)
- **LinkedIn:** [John Abah](https://www.linkedin.com/in/john-abah-311ab233a/)

---

## ☕ Buy Me a Coffee

If you found this project helpful, feel free to support:
- [[Buy Me a Coffee Link / Placeholder]](https://buymeacoffee.com/johnabah)
