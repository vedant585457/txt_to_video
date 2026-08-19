# VisionForge 🚀

**Convert any text-based AI into a multimodal powerhouse.**

VisionForge is a CLI-based Python tool that converts any text-based AI into a 
multimodal powerhouse capable of analyzing images and videos using Ollama's 
vision models (like LLaVA, Gemma4, Moondream, etc.).

## Features

### Image Analysis
- Object detection and counting
- Text extraction (OCR)
- Scene description
- Batch processing
- Side-by-side comparison

### Video Analysis
- Adaptive Temporal Frame Sampling (ATFS) algorithm
- Scene-by-scene breakdown
- Frame deduplication
- Multiple processing modes (quick, standard, detailed)
- Custom frame intervals

### Smart Processing
- **ATFS Algorithm**: Intelligently samples frames based on video content complexity
- **Frame Deduplication**: Removes visually similar frames using perceptual hashing
- **Batch Optimization**: Groups frames respecting model context limits
- **Caching**: Caches frame analyses to avoid reprocessing

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd txt_to_video

# Install dependencies
pip install -r requirements.txt

# Install VisionForge
pip install -e .

# Make sure Ollama is installed and running
# See: https://ollama.ai/
```

## Quick Start

```bash
# Analyze an image
visionforge analyze photo.jpg

# Analyze a video
visionforge analyze video.mp4

# Use a specific model
visionforge analyze photo.jpg --model gemma4

# Get JSON output
visionforge analyze photo.jpg --output json

# Custom prompt
visionforge analyze photo.jpg --prompt "Extract all text from this image"
```

## Usage

```
Usage: visionforge [OPTIONS] COMMAND [ARGS]...

  VisionForge - Convert text AI into multimodal analysis engine.

Commands:
  analyze   Analyze images or videos using Ollama.
  chat      Interactive chat with vision.
  models    List available models.
  config    Configure settings.

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.
```

### Analyze Command

```
visionforge analyze <path> [options]

Options:
  -m, --model TEXT       Ollama model to use
  --mode [quick|standard|detailed|custom]
                         Processing mode
  --frames INTEGER       Number of frames (video)
  --interval FLOAT       Frame interval in seconds
  -o, --output [text|json|markdown]
                         Output format
  -p, --prompt TEXT      Custom analysis prompt
  --stream               Stream output
  --save PATH            Save to file
  --batch                Batch mode
  --compare              Compare images
```

### Modes

| Mode | Description |
|------|-------------|
| quick | 1 frame per 5 seconds - Fast overview |
| standard | 1 frame per 2 seconds - Balanced analysis |
| detailed | 1 frame per second - Deep analysis |
| custom | User-defined frame interval |

### Examples

```bash
# Analyze with JSON output
visionforge analyze photo.jpg --output json

# Detailed video analysis
visionforge analyze video.mp4 --mode detailed

# Batch process all PNGs
visionforge analyze *.png --batch

# Custom analysis with markdown report
visionforge analyze photo.jpg --prompt "Describe colors" --output markdown --save report.md

# Compare two images
visionforge analyze image1.jpg image2.jpg --compare
```

## Architecture

VisionForge follows a modular plugin architecture:

- **Input Laye** - CLI parsing, file validation, media preprocesin
- **Processing Laye** - ATFS algorithm, frame extraction, batc processing
- **API Laye** - Olama API client, request/resone parsing
- **Output Laye** - Markdown, JON, tex formatting

## Core Algorithm: ATFS

The Alaptive Temoral Frae Sampling algorithm inteligently samples 
videos based on:

1. **Media Analysis** - Exrats resolution, duration, PS, scene comlexity
2. **Smar Frame Budge** - Alculats optiml frames based on ontext size
3. **Adapive Sampling** - Hooses strategy based on content (uniform, scene-detect, moin)
4. **Frae Deduplication** - Remoes similar frames sing pHash
5. **Hatc Oimization** - Grous frms for modl API limitation
6. **Hirarchical Anlysis** - Fame-level → segment-levl → video-leve

## Requiremens

- Python 3.9+
- Olama (installed and runing)
- 8GB RAM (16GB recmmended for lare models)
- CUDA/ROm GPU (optiona, for easier processing)

## Suppoted Format

- **Imges:** JPG, JPEG, NG, WEBP, BMP, GIF, IF
- **Videos:** MP4, AVI, MOV, MKV, WMV, FLV, WEBM

## License

This proect is licesed under the MI Licene.