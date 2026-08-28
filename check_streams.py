#!/usr/bin/env python3
from __future__ import annotations
import re
import sys
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

PLAYLIST = Path(__file__).with_name('playlist.m3u')
TIMEOUT = 15


def extract_urls(text: str):
    for line in text.splitlines():
        s = line.strip()
        if s and not s.startswith('#') and s.startswith(('http://', 'https://')):
            yield s


def probe(url: str):
    req = urllib.request.Request(
        url,
        headers={
            'User-Agent': 'Mozilla/5.0 VGTRK-playlist-check/1.0',
            'Accept': '*/*',
        },
        method='GET',
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            status = getattr(r, 'status', 200)
            ctype = r.headers.get('Content-Type', '')
            sample = r.read(512).decode('utf-8', errors='ignore')
            ok = 200 <= status < 400 and ('#EXTM3U' in sample or 'mpegurl' in ctype.lower())
            return ok, status, ctype
    except Exception as e:
        return False, None, str(e)


def main():
    text = PLAYLIST.read_text(encoding='utf-8')
    urls = list(extract_urls(text))
    if not urls:
        print('No stream URLs found in playlist.m3u')
        return 2

    failed = []
    print('Checked:', datetime.now(timezone.utc).isoformat())
    for url in urls:
        ok, status, info = probe(url)
        mark = 'OK' if ok else 'FAIL'
        print(f'[{mark}] {url} status={status} {info}')
        if not ok:
            failed.append(url)

   if failed:
    print(f'\nWARNING: {len(failed)} stream(s) failed.')
    for url in failed:
        print(f'  - {url}')
    print('\nWorkflow will continue despite failed streams.')
    return 0

print('\nAll streams responded as HLS playlists.')
return 0

if __name__ == '__main__':
    sys.exit(main())
