import sys
import time
import urllib.request

sys.path.insert(0, r"c:\Users\afjal\Documents\Mini-Projects\AuvidReaper")
import app, yt_dlp

url = "https://www.youtube.com/watch?v=VuHXL-i96Mg"
opts = app.build_base_ydl_info_opts()
info, _, profile = app.run_ytdlp_with_fallback(url, opts, download=False, for_info=False)
print("profile:", profile)
formats = {f["format_id"]: f for f in info.get("formats") or []}

for fid in ["788", "787", "779", "135", "134", "396", "140"]:
    f = formats.get(fid)
    if not f or not f.get("url"):
        print(fid, "missing")
        continue
    target = f["url"]
    results = []
    for i in range(5):
        req = urllib.request.Request(target, headers={"Range": "bytes=0-1023", "User-Agent": app.get_rotated_user_agent()})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                results.append(resp.status)
        except Exception as e:
            results.append(str(e)[:45])
        time.sleep(0.4)
    print(f"{fid:>4s} h={str(f.get('height')):>5s} vc={str(f.get('vcodec'))[:10]:10s} {results}")
