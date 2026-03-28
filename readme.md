# 🎬 AI Video Generation Pipeline

## 📌 Overview

This project is an automated AI pipeline that generates short cinematic videos using:

* AI-generated scripts
* AI-generated images
* AI-generated voice
* Video composition

The system is modular and designed using separate environments for stability and scalability.

---

## 🧠 System Architecture

```
User Input (Run Script)
        ↓
Gemini API (Text Generation)
        ↓
Script (script.txt)
        ↓
Stable Diffusion (Image Generation)
        ↓
Images (img1.png, img2.png, img3.png)
        ↓
gTTS (Text-to-Speech)
        ↓
Audio (voice.mp3)
        ↓
MoviePy (Video Processing)
        ↓
Final Output (final.mp4)
```

---

## 🧩 Components Explained

### 1. Gemini (Text Generation)

* Generates random dark, suspenseful stories
* Ensures uniqueness using timestamp
* Output: `script.txt`

---

### 2. Stable Diffusion (Image Generation)

* Converts text prompts into images
* Uses GPU (RTX 3050 via CUDA)
* Powered by PyTorch
* Model downloaded from Hugging Face

---

### 3. gTTS (Text-to-Speech)

* Converts script into audio narration
* Output: `voice.mp3`

---

### 4. MoviePy (Video Creation)

* Combines images + audio
* Adds zoom effects
* Exports final video

---

## ⚙️ Technology Stack

| Component    | Role                      |
| ------------ | ------------------------- |
| Hugging Face | Model hosting             |
| diffusers    | Image generation pipeline |
| transformers | Text processing           |
| PyTorch      | Deep learning backend     |
| CUDA         | GPU acceleration          |
| Gemini API   | Story generation          |
| gTTS         | Voice generation          |
| MoviePy      | Video editing             |

---

## 🗂️ Project Structure

```
project/
│
├── ai_part.py          # Script + Image generation
├── media_part.py       # Voice + Video generation
│
├── script.txt
├── img1.png
├── img2.png
├── img3.png
├── voice.mp3
├── final.mp4
│
├── ai_env/             # AI environment (PyTorch, diffusers)
├── media_env/          # Media environment (moviepy, gtts)
```

---

## 🔧 Environments

### 🟢 AI Environment (ai_env)

Used for:

* Gemini API
* Stable Diffusion
* GPU processing

Dependencies:

```
torch
diffusers
transformers
accelerate
google-genai
```

---

### 🟣 Media Environment (media_env)

Used for:

* Audio generation
* Video creation

Dependencies:

```
gtts
moviepy
click==8.1.7
```

---

## 🚀 How to Run

### Step 1: Generate Script + Images

```
ai_env\Scripts\activate
python ai_part.py
```

---

### Step 2: Generate Voice + Video

```
media_env\Scripts\activate
python media_part.py
```

---

## ⚡ GPU Usage

* Enabled using CUDA with PyTorch
* Required for fast image generation
* Verified using:

```python
import torch
print(torch.cuda.is_available())
```

---

## 🔥 Key Concepts Learned

* Modular architecture (separation of concerns)
* Virtual environments for dependency isolation
* AI pipeline design
* GPU acceleration with CUDA
* Model usage via Hugging Face
* Prompt engineering for generative AI

---

## ⚠️ Notes

* First run downloads ~5GB model (slow)
* Subsequent runs are fast
* GPU significantly improves performance

---

## 🚀 Future Improvements

* Better voice models (realistic narration)
* Background music integration
* Scene-to-audio synchronization
* Automatic YouTube upload
* Improved image prompts (cinematic style)

---

## 🧠 Summary

This project combines multiple AI systems into a single pipeline:

```
Text AI + Image AI + Audio AI + Video Processing = Automated Content Generation
```

---

## 💡 Author Goal

To build a fully automated AI system capable of generating daily YouTube Shorts using minimal manual intervention.

---
