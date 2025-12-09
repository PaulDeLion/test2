# YouTube Video Downloader 🎬

Een eenvoudige command-line tool om YouTube video's te downloaden.

## Features

✅ Download individuele YouTube video's
✅ Download complete playlists
✅ Kies video kwaliteit (1080p, 720p, 480p, etc.)
✅ Download alleen audio (MP3)
✅ Voortgangsindicator tijdens download
✅ Automatische video/audio merge

## Installatie

### Vereisten

- Python 3.7 of hoger
- ffmpeg (voor audio extractie en video merge)

### Stap 1: Installeer ffmpeg

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download ffmpeg van [ffmpeg.org](https://ffmpeg.org/download.html) en voeg toe aan PATH.

### Stap 2: Installeer Python dependencies

```bash
pip install -r requirements.txt
```

Of installeer direct:
```bash
pip install yt-dlp
```

## Gebruik

### Basis gebruik

Download een video (beste kwaliteit):
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Video kwaliteit kiezen

```bash
python youtube_downloader.py "URL" -q 720p
```

Beschikbare kwaliteiten: `best`, `1080p`, `720p`, `480p`, `360p`, `worst`

### Alleen audio downloaden (MP3)

```bash
python youtube_downloader.py "URL" --audio
```

### Playlist downloaden

```bash
python youtube_downloader.py "PLAYLIST_URL" --playlist
```

### Custom output map

```bash
python youtube_downloader.py "URL" -o /path/to/downloads
```

## Voorbeelden

Download video in 720p:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -q 720p
```

Download audio als MP3:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --audio
```

Download hele playlist:
```bash
python youtube_downloader.py "https://www.youtube.com/playlist?list=PLxxxx" --playlist
```

Download naar specifieke map:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -o ~/Videos
```

## Opties

```
positional arguments:
  url                   YouTube video of playlist URL

options:
  -h, --help            Toon help bericht
  -q, --quality         Video kwaliteit (best, 1080p, 720p, 480p, 360p, worst)
  -a, --audio           Download alleen audio (MP3)
  -p, --playlist        Download hele playlist
  -o, --output          Output map (standaard: downloads)
```

## Troubleshooting

### "yt-dlp is niet geïnstalleerd"
Installeer yt-dlp met: `pip install yt-dlp`

### "ffmpeg not found"
Installeer ffmpeg (zie installatie instructies hierboven)

### Video download faalt
- Controleer of de URL correct is
- Sommige video's zijn mogelijk geo-blocked of age-restricted
- Update yt-dlp: `pip install --upgrade yt-dlp`

## Licentie

MIT License - Vrij te gebruiken voor persoonlijke en educatieve doeleinden.

## Disclaimer

Deze tool is alleen bedoeld voor het downloaden van content waarvoor je toestemming hebt of die onder creative commons valt. Respecteer de auteursrechten van content creators.
