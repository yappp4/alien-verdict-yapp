import json, urllib.request, urllib.error, os, sys, time

slug = "u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1"
cred = json.load(open(os.path.expanduser("~/.makefun/credentials")))
key = cred["keys"]["https://make.fun"]["key"]
url = f"https://make.fun/c/{slug}/kit"
out = os.path.expanduser(f"~/workspace/makefun/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1-kit/kit.tar.gz")

total = None
for attempt in range(5):
    have = os.path.getsize(out) if os.path.exists(out) else 0
    headers = {"x-api-key": key}
    if have:
        headers["Range"] = f"bytes={have}-"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            if total is None:
                cr = r.headers.get("Content-Range")
                total = int(cr.split("/")[1]) if cr else int(r.headers.get("Content-Length", 0))
            mode = "ab" if have and r.status == 206 else "wb"
            with open(out, mode) as f:
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
        print("attempt", attempt, "done, size=", os.path.getsize(out), "total=", total)
        if total and os.path.getsize(out) >= total:
            print("COMPLETE")
            sys.exit(0)
    except Exception as e:
        print("attempt", attempt, "error:", type(e).__name__, str(e)[:200],
              "have=", os.path.getsize(out) if os.path.exists(out) else 0)
        time.sleep(2)
print("FAILED after retries")
sys.exit(1)
