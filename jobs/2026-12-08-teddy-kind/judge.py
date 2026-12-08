#!/usr/bin/env python3
"""Ask gemini-flash-latest whether an mp3 has only voices/claps/hand drum, plus a timestamped transcript. Never prints the key."""
import base64, json, os, sys, urllib.request, urllib.error
p = sys.argv[1]
b64 = base64.b64encode(open(p, "rb").read()).decode()
q = ("Listen carefully to this children's song. Return ONLY JSON: {\"pitched_instruments\": [list any pitched musical instruments you hear, e.g. piano, guitar, synth, bass, bells, xylophone, strings, flute, chimes, ukulele], "
     "\"drum_kit\": true/false (a drum kit / electronic beat, not a hand drum), \"voices_claps_handdrum_only\": true/false, "
     "\"transcript\": [{\"t\": seconds, \"text\": sung line}]}. Be strict: only voices, humming, mouth sounds, hand claps, finger snaps and a frame/hand drum are allowed.")
body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": b64}}, {"text": q}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",
      data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
try:
    r = json.loads(urllib.request.urlopen(req, timeout=300).read())
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read()[:300].decode(errors="replace")); sys.exit(4)
txt = r["candidates"][0]["content"]["parts"][0]["text"]
print(txt)
