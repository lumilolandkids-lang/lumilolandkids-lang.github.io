#!/usr/bin/env python3
"""gimg.py PROMPT.txt OUT.jpg IMG1 [IMG2 ...] -- Nano Banana 2 (gemini-3.1-flash-image) via Gemini API, 9:16 2K. Never prints the key."""
import base64, json, os, sys, urllib.request, urllib.error, mimetypes
prompt = open(sys.argv[1]).read(); out = sys.argv[2]
parts = []
for p in sys.argv[3:]:
    mt = mimetypes.guess_type(p)[0] or "image/jpeg"
    parts.append({"inline_data": {"mime_type": mt, "data": base64.b64encode(open(p, "rb").read()).decode()}})
parts.append({"text": prompt})
model = os.environ.get("IMG_MODEL", "gemini-3.1-flash-image")
body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": os.environ.get("AR","16:9"), "imageSize": "2K"}}}
for attempt in range(3):
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
          data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read()[:300].decode(errors="replace")); continue
    for c in r.get("candidates", []):
        for pt in c.get("content", {}).get("parts", []):
            d = pt.get("inline_data") or pt.get("inlineData")
            if d:
                open(out, "wb").write(base64.b64decode(d["data"])); print("saved", out); sys.exit(0)
    print("no image:", json.dumps(r)[:400])
sys.exit(4)
