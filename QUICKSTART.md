# XTTS-v2 Voice Cloning - Quick Reference

## 🚀 Quick Start (Using ml-env)

```bash
# Activate your conda environment
conda activate ml-env

# Install dependencies (first time only)
cd /Volumes/Macbook-Extended/Projects/Morgan_Freeman-TTS
pip install -r requirements.txt

# Start Jupyter
jupyter notebook tts.ipynb
```

## 📝 Jupyter Notebook - Run Cells in Order

1. **Cell 1**: Import libraries (checks for GPU/CPU)
2. **Cell 2**: Load model (downloads ~1.7GB on first run)
3. **Cell 3**: Configure text and voice reference
4. **Cell 4**: Generate speech
5. **Cell 5**: Play audio
6. **Cell 6**: Define helper function
7. **Cell 7**: Custom example
8. **Cell 8**: Batch generation

## 💻 Python Script Usage

```bash
# Activate environment
conda activate ml-env

# Basic usage
python run_tts.py --text "Your text here" --speaker ./voice-2.mp3

# Custom output filename
python run_tts.py \
  --text "Hello world" \
  --speaker ./voice-2.mp3 \
  --output my_voice.wav

# Different language (Spanish example)
python run_tts.py \
  --text "Hola mundo" \
  --speaker ./voice-2.mp3 \
  --output spanish.wav \
  --language es
```

## 🌍 Supported Languages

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

## 🎤 Voice Reference Tips

- **Duration**: 6-10 seconds ideal (minimum 3 seconds)
- **Quality**: Clear, no background noise
- **Content**: Single speaker only
- **Format**: MP3, WAV, FLAC, etc. (most audio formats work)

## 🔧 Helper Function (in Notebook)

```python
# Generate speech easily
text_to_speech("Your text here", "output.wav", language="en")

# Batch generation
texts = ["First sentence.", "Second sentence.", "Third sentence."]
for i, text in enumerate(texts, 1):
    text_to_speech(text, f"output_{i}.wav")
```

## ⚡ Performance

- **With GPU (CUDA)**: ~2-5 seconds per sentence
- **With CPU**: ~20-60 seconds per sentence
- **First run**: Additional time for model download (~1.7GB to `models_cache/` folder)
- **Model location**: `./models_cache/` in your project directory

## 📂 Output Files

All generated audio files are saved as:
- **Format**: WAV
- **Sample Rate**: 24kHz
- **Location**: Same directory as notebook/script

## ❗ Common Issues

### "Module not found" error
```bash
conda activate ml-env
pip install -r requirements.txt
```

### Model download fails
- Check internet connection
- Ensure ~2GB free disk space in project folder
- Model caches to `./models_cache/` in project directory
- If interrupted, delete `models_cache/` folder and restart

### "invalid load key" error
- This has been fixed! Use the updated notebook
- The issue was with Git LFS pointer files
- Now using TTS API with local cache directory

## 💡 Pro Tips

1. **Test first**: Start with a short sentence to verify everything works
2. **Punctuation matters**: Use proper punctuation for better prosody
3. **Match language**: Make sure text language matches the language parameter
4. **Reference audio**: Use the clearest part of your reference audio (trim if needed)
5. **Batch processing**: Use the helper function for multiple sentences

## 🔗 Resources

- [Hugging Face Model](https://huggingface.co/coqui/XTTS-v2)
- [Coqui TTS Docs](https://tts.readthedocs.io/)
- [Demo Space](https://huggingface.co/spaces/coqui/xtts)

---

**Ready to go!** Just activate `ml-env` and run the notebook cells in order. 🎉

