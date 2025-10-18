import argparse, json
from geminicontextor.frames_api import analyze_video_framesapi

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--fps", type=float, default=4.0)
    ap.add_argument("--batch_size", type=int, default=8)
    ap.add_argument("--model", default="gemini-2.0-flash-exp")
    ap.add_argument("--out_json", default="framesapi_descriptors.jsonl")
    args = ap.parse_args()

    data = analyze_video_framesapi(args.video, fps=args.fps, batch_size=args.batch_size, model=args.model)
    with open(args.out_json, "w", encoding="utf-8") as f:
        for row in data:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Wrote {len(data)} frame entries to {args.out_json}")

if __name__ == "__main__":
    main()
