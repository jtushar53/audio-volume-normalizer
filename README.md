# Audio Volume Normalizer

A beginner-friendly Python project that demonstrates audio processing concepts including sound generation, volume variation simulation, and audio normalization.

## Features

- **Chirp Sound Generation**: Creates a 2-second frequency sweep from 200Hz to 800Hz
- **Volume Variation**: Adds realistic volume fluctuations to simulate real-world audio
- **Audio Normalization**: Prevents clipping while maintaining dynamic range
- **Before/After Analysis**: Shows detailed volume measurements and comparisons
- **Visual Comparison**: Generates waveform plots for educational purposes
- **Immediate Results**: Works out-of-the-box with generated sample data

## Installation

1. Clone this repository:
```bash
git clone https://github.com/jtushar53/audio-volume-normalizer.git
cd audio-volume-normalizer
```

2. Install required dependencies:
```bash
pip install -r python/requirements.txt
```

## Usage

Run the main script:
```bash
python python/audio_normalizer.py
```

The script will:
1. Generate a chirp sound (frequency sweep)
2. Add volume variations to simulate real audio
3. Normalize the audio to prevent clipping
4. Save both original and processed audio files
5. Create a visual comparison chart
6. Display detailed before/after measurements

## Output Files

All files are saved in the `output/` directory:
- `original_with_variations.wav` - Audio with volume variations
- `normalized_audio.wav` - Processed audio with clipping prevention
- `audio_comparison.png` - Visual waveform comparison

## Learning Objectives

This project teaches:
- Audio signal generation using numpy
- File I/O with soundfile library
- Volume measurement and analysis
- Audio normalization techniques
- Data visualization with matplotlib
- Real-world audio processing workflows

## Requirements

- Python 3.7+
- numpy (mathematical operations)
- soundfile (audio file I/O)
- matplotlib (visualization)

## License

MIT License - feel free to use for educational purposes!