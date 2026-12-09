import urllib.request

from src.config import USER_AGENT, SUBMISSIONS_URL


def fetch_submissions_raw(cik: int) -> bytes:
    """Fetch one company's submissions JSON from SEC and return the raw bytes."""
    # SEC needs the CIK padded to 10 digits, e.g. 320193 -> 0000320193
    url = SUBMISSIONS_URL.format(cik=str(cik).zfill(10))
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status != 200:
            raise RuntimeError(f"SEC returned {resp.status} for CIK {cik}")
        return resp.read()