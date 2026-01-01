#!/usr/bin/env python3
"""
XTTS-v2 Voice Cloning Script
Clones a voice from a reference audio file and generates speech from text.
"""

import torch
from TTS.api import TTS
import sys
import os
import argparse


def load_model():
    """Load the XTTS-v2 model (downloads automatically if needed)."""
    print("Loading XTTS-v2 model...")
    print("(First run will download ~1.7GB of model files)")
    
    # Set TTS cache directory to local project folder
    os.environ["COQUI_TOS_AGREED"] = "1"  # Auto-agree to terms
    script_dir = os.path.dirname(os.path.abspath(__file__))
    model_cache_dir = os.path.join(script_dir, "models_cache")
    os.environ["TTS_HOME"] = model_cache_dir
    os.makedirs(model_cache_dir, exist_ok=True)
    
    print(f"Models will be cached in: {model_cache_dir}")
    
    # Check device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    # Load model using TTS API
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=(device == "cuda"))
    
    print("✓ Model loaded successfully!")
    return tts, device


def generate_speech(
    tts, 
    text, 
    speaker_wav, 
    output_file="output.wav",
    language="en"
):
    """
    Generate speech from text using voice cloning.
    
    Args:
        tts: The loaded TTS model
        text: Text to convert to speech
        speaker_wav: Path to reference voice audio file
        output_file: Output audio file path
        language: Language code (en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko, hi)
    """
    print(f"\nGenerating speech...")
    print(f"Text: {text[:100]}{'...' if len(text) > 100 else ''}")
    print(f"Reference voice: {speaker_wav}")
    print(f"Language: {language}")
    
    # Generate speech
    tts.tts_to_file(
        text=text,
        speaker_wav=speaker_wav,
        language=language,
        file_path=output_file
    )
    
    print(f"✓ Audio saved to: {output_file}")
    return output_file


def main():
    parser = argparse.ArgumentParser(
        description="Generate speech using XTTS-v2 voice cloning"
    )
    parser.add_argument(
        "--text",
        type=str,
        default="It took me quite a long time to develop a voice, and now that I have it, I'm not going to be silent.",
        help="Text to convert to speech"
    )
    parser.add_argument(
        "--speaker",
        type=str,
        default="./voice-2.mp3",
        help="Path to reference voice audio file"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output_cloned_voice.wav",
        help="Output audio file path"
    )
    parser.add_argument(
        "--language",
        type=str,
        default="en",
        help="Language code (en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko, hi)"
    )
    args = parser.parse_args()
    
    # Load model
    tts, device = load_model()
    
    # Generate speech
    generate_speech(
        tts,
        args.text,
        args.speaker,
        args.output,
        args.language
    )
    
    print("\n✅ Done!")


if __name__ == "__main__":
    main()

