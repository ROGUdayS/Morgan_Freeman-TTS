# XTTS-v2 Voice Cloning with TTS

This project uses the **XTTS-v2 model** from Coqui.ai to clone voices and generate speech from text using just a 6-second audio reference.

## 🎯 Features

- **Voice Cloning**: Clone any voice using just 6 seconds of audio
- **17 Languages**: Supports English, Spanish, French, German, Italian, Portuguese, Polish, Turkish, Russian, Dutch, Czech, Arabic, Chinese, Japanese, Hungarian, Korean, and Hindi
- **High Quality**: 24kHz audio output with natural prosody
- **No Training Required**: Uses pre-trained model - just provide reference audio
- **Automatic Download**: Model files are downloaded automatically on first run

## 📁 Project Structure

```
Morgan_Freeman-TTS/
├── voice-1.mp3           # Reference voice samples
├── voice-2.mp3           # Your voice reference (used for cloning)
├── tts.ipynb             # Jupyter notebook (recommended)
├── run_tts.py            # Python script alternative
├── requirements.txt      # Dependencies
├── setup.sh              # Setup script
├── .gitignore            # Git ignore file
└── README.md             # This file
```

**Note:** The XTTS-v2 model (~1.7GB) will be automatically downloaded to a `models_cache/` folder in your project directory on first run.

## 🚀 Quick Start

### Option 1: Using Jupyter Notebook (Recommended)

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # Or use the setup script
   ./setup.sh
   ```

2. **Open the notebook**:
   ```bash
   jupyter notebook tts.ipynb
   ```

3. **Run the cells in order**:
   - Cell 0: Introduction
   - Cell 1: Import libraries and check device (GPU/CPU)
   - Cell 2: Load XTTS-v2 model (auto-downloads on first run)
   - Cell 3: Configure your text and reference voice
   - Cell 4: Generate speech
   - Cell 5: Play the audio in the notebook
   - Cell 6: Define helper function for easy generation
   - Cell 7: Generate a custom example
   - Cell 8: Batch generation examples

### Option 2: Using Python Script

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # Or use the setup script
   ./setup.sh
   ```

2. **Basic usage**:
   ```bash
   python run_tts.py --text "Your text here" --speaker ./voice-2.mp3 --output output.wav
   ```

3. **Advanced usage**:
   ```bash
   python run_tts.py \
     --text "Your custom text to convert to speech" \
     --speaker ./voice-2.mp3 \
     --output my_output.wav \
     --language en
   ```

## 🔧 Parameters

### Text-to-Speech Function

- **text**: The text you want to convert to speech
- **speaker_wav**: Path to your reference voice audio file (MP3, WAV, etc.)
- **output_file**: Name/path for the generated audio file
- **language**: Language code
  - `en` - English
  - `es` - Spanish
  - `fr` - French
  - `de` - German
  - `it` - Italian
  - `pt` - Portuguese
  - `pl` - Polish
  - `tr` - Turkish
  - `ru` - Russian
  - `nl` - Dutch
  - `cs` - Czech
  - `ar` - Arabic
  - `zh-cn` - Chinese
  - `ja` - Japanese
  - `hu` - Hungarian
  - `ko` - Korean
  - `hi` - Hindi

## 📝 Usage Examples

### Example 1: Simple text-to-speech
```python
text = "Hello, this is a test of voice cloning."
text_to_speech(text, "output.wav")
```

### Example 2: Different language
```python
text = "Bonjour, comment allez-vous?"
text_to_speech(text, "french_output.wav", language="fr")
```

### Example 3: Batch generation
```python
texts = [
    "First sentence to generate.",
    "Second sentence to generate.",
    "Third sentence to generate."
]

for i, text in enumerate(texts, 1):
    text_to_speech(text, f"output_{i}.wav")
```

## 💡 Tips for Best Results

1. **Reference Audio Quality**:
   - Use clear, high-quality audio for your reference voice
   - 6-10 seconds is ideal (minimum 3 seconds)
   - Avoid background noise, music, or multiple speakers
   - Single speaker, clear speech works best

2. **Text Considerations**:
   - Proper punctuation improves prosody
   - Shorter sentences often sound more natural
   - Match the language of your text with the language parameter

3. **GPU Acceleration**:
   - If you have an NVIDIA GPU with CUDA, the model will automatically use it
   - GPU provides 10-50x faster generation than CPU
   - CPU will work but will be slower

## 🛠️ Troubleshooting

### Issue: Model download fails
- Ensure you have a stable internet connection
- Check that you have ~2GB of free disk space in the project folder
- The model will be cached in `models_cache/` within your project directory
- If download was interrupted, delete the `models_cache/` folder and try again

### Issue: Import errors or module not found
- Activate your conda environment: `conda activate ml-env`
- Ensure all dependencies are installed: `pip install -r requirements.txt`

### Issue: CUDA out of memory
- Reduce batch size or generate one at a time
- Use CPU instead: set `device = "cpu"` before loading model

### Issue: Poor quality output
- Check your reference audio quality
- Ensure text language matches the language parameter
- Try a different reference audio clip (clearer, less noise)

### Issue: Slow generation on CPU
- Consider using Google Colab with GPU
- Or use a cloud instance with NVIDIA GPU

## 📚 Model Information

- **Model**: XTTS-v2 (Coqui TTS)
- **Source**: [https://huggingface.co/coqui/XTTS-v2](https://huggingface.co/coqui/XTTS-v2)
- **License**: Coqui Public Model License
- **Sample Rate**: 24kHz
- **Languages**: 17 supported languages

## 🔗 Resources

- [Coqui TTS Documentation](https://tts.readthedocs.io/en/latest/)
- [XTTS-v2 on Hugging Face](https://huggingface.co/coqui/XTTS-v2)
- [Coqui TTS GitHub](https://github.com/coqui-ai/TTS)
- [XTTS Demo Space](https://huggingface.co/spaces/coqui/xtts)

## 📄 License

This model is licensed under the Coqui Public Model License. See the `XTTS-v2/LICENSE.txt` file for details.

## 🎉 Getting Started

You're all set! Simply run the Jupyter notebook cells in order, or use the Python script to start generating speech with your cloned voice.

```bash
# Quick test
python run_tts.py --text "Hello world, this is my cloned voice!"
```

Enjoy voice cloning! 🎤

