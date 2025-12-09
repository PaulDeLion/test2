#!/usr/bin/env python3
"""
YouTube Video Downloader
Een eenvoudige tool om YouTube video's te downloaden
"""

import argparse
import sys
import os
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is niet geïnstalleerd.")
    print("Installeer het met: pip install yt-dlp")
    sys.exit(1)


class YouTubeDownloader:
    """YouTube video downloader class"""

    def __init__(self, output_path="downloads"):
        self.output_path = Path(output_path)
        self.output_path.mkdir(exist_ok=True)

    def download_video(self, url, quality="best", audio_only=False, playlist=False):
        """
        Download een YouTube video

        Args:
            url: YouTube video URL
            quality: Video kwaliteit (best, 1080p, 720p, 480p, worst)
            audio_only: Download alleen audio
            playlist: Download hele playlist
        """

        # Configureer download opties
        ydl_opts = {
            'outtmpl': str(self.output_path / '%(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
        }

        if audio_only:
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        else:
            # Video kwaliteit mapping
            quality_map = {
                'best': 'bestvideo+bestaudio/best',
                '1080p': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
                '720p': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
                '480p': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
                '360p': 'bestvideo[height<=360]+bestaudio/best[height<=360]',
                'worst': 'worstvideo+worstaudio/worst',
            }
            ydl_opts['format'] = quality_map.get(quality, quality_map['best'])
            ydl_opts['merge_output_format'] = 'mp4'

        if not playlist:
            ydl_opts['noplaylist'] = True

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"\n📥 Downloaden van: {url}")
                print(f"📂 Opslaan in: {self.output_path.absolute()}\n")
                ydl.download([url])
                print("\n✅ Download voltooid!")
        except Exception as e:
            print(f"\n❌ Fout bij downloaden: {str(e)}")
            sys.exit(1)

    def _progress_hook(self, d):
        """Toon download voortgang"""
        if d['status'] == 'downloading':
            if 'total_bytes' in d:
                percent = d['downloaded_bytes'] / d['total_bytes'] * 100
                print(f"\rVoortgang: {percent:.1f}%", end='', flush=True)
            elif '_percent_str' in d:
                print(f"\r{d['_percent_str']}", end='', flush=True)
        elif d['status'] == 'finished':
            print(f"\n✓ Download afgerond, bezig met verwerken...")


def main():
    parser = argparse.ArgumentParser(
        description="YouTube Video Downloader - Download video's van YouTube",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Voorbeelden:
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ -q 720p
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ --audio
  %(prog)s https://www.youtube.com/playlist?list=PLxxxx --playlist
        """
    )

    parser.add_argument(
        'url',
        help='YouTube video of playlist URL'
    )

    parser.add_argument(
        '-q', '--quality',
        choices=['best', '1080p', '720p', '480p', '360p', 'worst'],
        default='best',
        help='Video kwaliteit (standaard: best)'
    )

    parser.add_argument(
        '-a', '--audio',
        action='store_true',
        help='Download alleen audio (MP3)'
    )

    parser.add_argument(
        '-p', '--playlist',
        action='store_true',
        help='Download hele playlist'
    )

    parser.add_argument(
        '-o', '--output',
        default='downloads',
        help='Output map (standaard: downloads)'
    )

    args = parser.parse_args()

    # Print header
    print("=" * 50)
    print("🎬 YouTube Video Downloader")
    print("=" * 50)

    # Maak downloader en start download
    downloader = YouTubeDownloader(output_path=args.output)
    downloader.download_video(
        url=args.url,
        quality=args.quality,
        audio_only=args.audio,
        playlist=args.playlist
    )


if __name__ == "__main__":
    main()
