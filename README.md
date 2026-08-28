# VGTRK playlist for Televizo

`playlist.m3u` is the playlist to add to Televizo by URL.

## Permanent playlist URL

After you create a **public** GitHub repository and upload these files, use this address in Televizo:

```text
https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY/main/playlist.m3u
```

Replace `YOUR_GITHUB_USERNAME` and `YOUR_REPOSITORY` with your GitHub username and repository name.

## How automatic updating works

Televizo downloads the current `playlist.m3u` from the permanent Raw GitHub URL whenever it updates the playlist. Therefore any change you commit to `playlist.m3u` becomes available to Televizo without replacing the URL.

The included GitHub Action runs every day at **05:17 Europe/Riga time** and also supports manual runs. It checks whether each stream URL still responds as an HLS playlist. It does **not** guess or scrape replacement URLs automatically; if a provider changes a temporary/tokenized stream URL, edit that URL in `playlist.m3u` and commit the change.

## Setup

1. Create a new **public** GitHub repository, for example `vgtrk-playlist`.
2. Upload the entire contents of this folder, including `.github/workflows/check.yml`.
3. Make sure the default branch is `main`.
4. Open the repository's **Actions** tab and allow workflows if GitHub asks.
5. Open `Check IPTV streams` and run it once with **Run workflow**.
6. In Televizo, add a playlist **by URL**, using:

```text
https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY/main/playlist.m3u
```

7. In Televizo, enable periodic playlist/EPG updates if that option is available in your version.

## Files

- `playlist.m3u` - the Televizo playlist with EPG metadata.
- `check_streams.py` - checks each stream in the M3U.
- `.github/workflows/check.yml` - daily GitHub Actions schedule.

## Important

Some stream addresses in the playlist may be temporary or tokenized. GitHub Actions can detect that they stopped working, but cannot safely infer a new valid source without a known stable upstream address.
