import json
import os
import subprocess
import sys
import time

sys.path.insert(0, r"c:\Users\afjal\Documents\Mini-Projects\AuvidReaper")
import app as appmod

URL = "https://youtube.com/shorts/VuHXL-i96Mg?si=oD8UjwxI5vev13rk"
client = appmod.app.test_client()


def run_job(fmt, quality):
    r = client.post("/start_download", json={"url": URL, "format": fmt, "quality": quality})
    tid = r.get_json()["task_id"]
    deadline = time.time() + 180
    while time.time() < deadline:
        time.sleep(2)
        s = client.get(f"/status/{tid}").get_json()
        if s["status"] in ("completed", "error"):
            break
    t = appmod.tasks.get(tid) or {}
    result = {"format": fmt, "quality": quality, "status": s["status"], "error": s.get("error")}
    if s["status"] == "completed":
        path = t.get("filepath")
        result["filename"] = t.get("filename")
        result["profile"] = t.get("extractor_profile")
        result["size"] = os.path.getsize(path) if path and os.path.exists(path) else None
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height",
             "-of", "json", path],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        result["ffprobe"] = json.loads(probe.stdout or "{}")
        resp = client.get(f"/get_file/{tid}")
        result["get_file_status"] = resp.status_code
        result["get_file_bytes"] = len(resp.data)
    print(json.dumps(result, indent=2, default=str), flush=True)


run_job("video", "1080")
run_job("video", "best")
run_job("video", "720")
