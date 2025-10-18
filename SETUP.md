# Video Context Generator Setup Guide

## Quick Setup

1. **Get your Gemini API Key**:
   - Visit: https://ai.google.dev/gemini-api/docs/quickstart
   - Create a new API key
   - Copy the key

2. **Create .env file**:
   ```bash
   echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
   ```
   Replace `your_actual_api_key_here` with your actual API key.

3. **Activate virtual environment**:
   ```bash
   source .venv/bin/activate
   ```

## Usage Examples

### Mode 1: File API (Per-second analysis)
```bash
python demo_file_api.py --video path/to/your/video.mp4 --model gemini-2.0-pro-exp-02-05 --out_json fileapi_descriptors.jsonl
```

### Mode 2: Frames API (Custom FPS analysis)
```bash
python demo_frames_api.py --video path/to/your/video.mp4 --fps 4 --batch_size 8 --model gemini-2.0-flash-exp --out_json framesapi_descriptors.jsonl
```

## Output Format

Both modes output JSONL files with structured video context:
- `vision.labels`: Scene/object tags
- `vision.time_of_day`: day|night|dusk|dawn
- `vision.description`: Short visual description
- `audio.events`: Notable sounds (File API only)
- `audio.loudness`: quiet|moderate|loud (File API only)
- `t_start`/`t_end`: Timestamp information

## Models Available

- **File API**: `gemini-2.0-pro-exp-02-05` (recommended)
- **Frames API**: `gemini-2.0-flash-exp` (faster, cheaper)

## Troubleshooting

- Make sure your `.env` file contains a valid `GEMINI_API_KEY`
- Ensure the virtual environment is activated: `source .venv/bin/activate`
- Check that your video file path is correct and accessible
