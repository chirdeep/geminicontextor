import argparse, json
from geminicontextor.file_api import analyze_video_fileapi

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--model", default="gemini-2.0-pro-exp-02-05")
    ap.add_argument("--out_json", default="fileapi_descriptors.jsonl")
    args = ap.parse_args()
    data = analyze_video_fileapi(args.video, model=args.model)
    with open(args.out_json, "w", encoding="utf-8") as f:
        for row in data:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Wrote {len(data)} entries to {args.out_json}")

if __name__ == "__main__":
    main()
