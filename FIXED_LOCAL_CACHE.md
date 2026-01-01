# ✅ FIXED: Model Downloads to Project Folder

## 🎯 Problem Solved

The model was downloading to your user Library folder:
```
/Users/udays/Library/Application Support/tts/
```

**Now it downloads to your project folder:**
```
/Volumes/Macbook-Extended/Projects/Morgan_Freeman-TTS/models_cache/
```

---

## 🔧 Changes Made

### 1. **Notebook Updated** (`tts.ipynb`)
Cell 1 now sets the cache directory:
```python
# Set TTS cache directory to local project folder
os.environ["COQUI_TOS_AGREED"] = "1"  # Auto-agree to terms
model_cache_dir = os.path.join(os.getcwd(), "models_cache")
os.environ["TTS_HOME"] = model_cache_dir
os.makedirs(model_cache_dir, exist_ok=True)
```

### 2. **Python Script Updated** (`run_tts.py`)
Now downloads to `./models_cache/` in project directory

### 3. **Created `.gitignore`**
Excludes the models_cache folder from git

### 4. **Documentation Updated**
README and QUICKSTART reflect the new cache location

---

## 🚀 How to Use Now

### **Jupyter Notebook:**

```bash
conda activate ml-env
cd /Volumes/Macbook-Extended/Projects/Morgan_Freeman-TTS
jupyter notebook tts.ipynb
```

**Run cells in order:**
1. ✅ Cell 1: Sets cache to `./models_cache/` and checks device
2. ✅ Cell 2: Downloads model to project folder (~1.7GB)
3. ✅ Cell 3-8: Generate speech!

### **Python Script:**

```bash
conda activate ml-env
cd /Volumes/Macbook-Extended/Projects/Morgan_Freeman-TTS
python run_tts.py --text "Hello, this is a test" --speaker ./voice-2.mp3
```

---

## 📁 Project Structure After Download

```
Morgan_Freeman-TTS/
├── models_cache/              # 🆕 Model files downloaded here (~1.7GB)
│   └── tts_models--multilingual--multi-dataset--xtts_v2/
├── voice-1.mp3
├── voice-2.mp3
├── tts.ipynb
├── run_tts.py
├── requirements.txt
└── ...
```

---

## ⚡ What Happens on First Run

1. **Script checks**: `models_cache/` folder
2. **If not found**: Downloads ~1.7GB from Hugging Face
3. **Progress shown**: You'll see download percentage
4. **Saved locally**: All files in `./models_cache/`
5. **Future runs**: Uses cached files (no download needed!)

---

## 💡 Benefits

✅ **Portable**: Keep models with your project  
✅ **No system pollution**: Doesn't clutter user directories  
✅ **Easy cleanup**: Just delete `models_cache/` folder  
✅ **Multiple projects**: Each project can have its own cache  
✅ **External SSD**: Models stored on your Macbook-Extended drive  

---

## 🔄 If Download Was Interrupted

Since your download was interrupted at 91%, just restart:

```bash
conda activate ml-env
cd /Volumes/Macbook-Extended/Projects/Morgan_Freeman-TTS

# Try the script again
python run_tts.py --text "Test" --speaker ./voice-2.mp3

# Or use the notebook
jupyter notebook tts.ipynb
```

The download will start fresh in the project folder this time!

---

## 🎉 You're Ready!

Just run the notebook or script. The model will download to your project folder automatically.

**No more downloads to hidden system folders!** [[memory:12836658]]



