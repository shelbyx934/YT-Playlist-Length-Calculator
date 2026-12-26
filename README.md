# YouTube Playlist Length Calculator

A simple Python CLI tool that calculates the total duration of a YouTube playlist using `yt-dlp`.

## Features

- Displays playlist **title**, **channel name**, **number of videos**, and **total length** (`HH:MM:SS`)
- Colored terminal output
- Runs in a continuous loop for checking multiple playlists
- Basic URL and error validation

## Requirements

- Python 3
- `yt-dlp`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Paste a YouTube playlist URL (containing `list=`) when prompted. Type `q` to quit.
