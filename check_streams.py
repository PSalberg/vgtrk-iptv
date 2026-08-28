import sys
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
