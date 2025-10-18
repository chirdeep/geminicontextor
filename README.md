# 🎬 GeminiContextor - Video Context Generator

A powerful Python library that uses Google Gemini AI to extract rich contextual information from videos. Analyze video frames to understand scenes, emotions, objects, and narrative elements.

## ✨ Features

- **Two Analysis Modes**: File API (per-second) and Frames API (custom FPS)
- **Custom Prompts**: Use your own prompts for specialized analysis
- **Preset Analysis Types**: Basic, detailed, emotional, technical, and narrative analysis
- **Quota Management**: Built-in retry logic for free tier limits
- **Rich Output**: Structured JSON with vision labels, descriptions, emotions, and more
- **Multiple Models**: Support for various Gemini models

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/geminicontextor.git
cd geminicontextor

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup API Key

Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/welcome) and create a `.env` file:

```bash
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

### 3. Basic Usage

```bash
# Basic analysis (conservative settings for free tier)
python quota_aware_test.py --video "your_video.mp4" --fps 0.1

# Detailed analysis with custom prompts
python enhanced_test.py --video "your_video.mp4" --preset detailed --fps 0.1

# Using custom prompt file
python enhanced_test.py --video "your_video.mp4" --prompt_file prompts/emotional_analysis.txt
```

## 📊 Analysis Types

### Preset Prompts

- **`basic`**: Standard scene analysis
- **`detailed`**: Comprehensive analysis with mood, lighting, colors, textures
- **`emotional`**: Focus on emotions, body language, relationships
- **`technical`**: Technical composition, lighting, camera angles
- **`narrative`**: Storytelling elements, characters, plot points

### Custom Prompts

Create your own analysis prompts for specialized use cases:

```bash
python enhanced_test.py --video "your_video.mp4" --prompt "Your custom analysis prompt here..."
```

## 📁 Project Structure

```
geminicontextor/
├── geminicontextor/          # Main package
│   ├── __init__.py
│   ├── file_api.py           # File API implementation
│   ├── frames_api.py         # Frames API implementation
│   └── utils.py              # Utility functions
├── prompts/                  # Custom prompt examples
│   ├── detailed_analysis.txt
│   ├── emotional_analysis.txt
│   └── narrative_analysis.txt
├── demo_file_api.py          # File API demo
├── demo_frames_api.py        # Frames API demo
├── quota_aware_test.py       # Quota-aware testing
├── enhanced_test.py          # Enhanced testing with custom prompts
└── requirements.txt          # Dependencies
```

## 🎯 Usage Examples

### Basic Video Analysis

```bash
python quota_aware_test.py --video "sample.mp4" --fps 0.1 --batch_size 1
```

### Detailed Emotional Analysis

```bash
python enhanced_test.py --video "sample.mp4" --preset emotional --fps 0.25
```

### Custom Analysis

```bash
python enhanced_test.py --video "sample.mp4" --prompt_file prompts/detailed_analysis.txt --fps 0.1
```

## 📈 Output Format

The system generates JSONL files with structured context:

```json
{
  "t_start": 0.0,
  "t_end": 0.0,
  "vision.labels": ["outdoor", "porch", "lake", "people", "Adirondack chairs"],
  "vision.time_of_day": "day",
  "vision.description": "A woman sits on a porch, smiling at a man, with a scenic lake and trees in the background.",
  "vision.mood": "peaceful",
  "vision.lighting": "natural",
  "vision.colors": ["blue", "green", "white", "brown"],
  "audio": []
}
```

## ⚙️ Configuration Options

### Command Line Arguments

- `--video`: Path to video file (required)
- `--fps`: Frames per second (lower = fewer API calls)
- `--batch_size`: Number of frames per API request
- `--model`: Gemini model to use
- `--preset`: Preset analysis type
- `--prompt`: Custom prompt string
- `--prompt_file`: File containing custom prompt
- `--out_json`: Output file path

### Recommended Settings for Free Tier

- **FPS**: 0.1 (1 frame every 10 seconds)
- **Batch Size**: 1 (1 request per API call)
- **Model**: `gemini-2.5-flash` (fastest)

## 🔧 API Limits

### Free Tier Limits
- **Requests per minute**: 10
- **Requests per day**: 250
- **Tokens per day**: Limited

### Paid Tier Benefits
- Higher rate limits
- More tokens per day
- Priority processing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Google Gemini AI for powerful video understanding capabilities
- OpenCV for video processing
- Python community for excellent libraries

## 📞 Support

- Create an issue for bug reports
- Start a discussion for questions
- Check the documentation for usage examples

---

**Made with ❤️ for the video analysis community**