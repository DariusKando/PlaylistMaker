# YouTube Playlist Creator from Excel

A simple Python application that reads YouTube video links from an Excel file and automatically creates a YouTube playlist with all the videos.

## Features

* Authenticate with your YouTube account using OAuth 2.0
* Read YouTube links from an Excel spreadsheet
* Automatically create a new playlist
* Add all videos from the spreadsheet into the playlist
* Supports private, public, and unlisted playlists

---

## Requirements

* Python 3.8+
* A Google Cloud project with YouTube Data API v3 enabled
* OAuth client credentials (`client_secret.json`)

---

## Installation

Install the required Python packages:

```bash
pip install pandas google_auth_oauthlib google-api-python-client openpyxl
```

---

## Google API Setup

### 1. Create a Google Cloud Project

Go to:

* https://console.cloud.google.com/

Create a new project.

---

### 2. Enable YouTube Data API v3

Navigate to:

* APIs & Services → Library

Search for:

* YouTube Data API v3

Enable it.

---

### 3. Create OAuth Credentials

Go to:

* APIs & Services → Credentials

Create:

* OAuth Client ID

Application type:

* Desktop App

Download the credentials JSON file and rename it to:

```text
client_secret.json
```

Place it in the same folder as the script.

---

## Excel File Format

Create an Excel file named:

```text
zenek.xlsx
```

Example structure:

| Date       | Song 1                                    | Song 2                                    | Song 3 |
| ---------- | ----------------------------------------- | ----------------------------------------- | ------ |
| 2026-01-01 | https://www.youtube.com/watch?v=VIDEO_ID1 | https://www.youtube.com/watch?v=VIDEO_ID2 |        |
| 2026-01-02 | https://www.youtube.com/watch?v=VIDEO_ID3 |                                           |        |

### Notes

* The first column is ignored (can contain dates or labels)
* Every other column should contain YouTube video links
* Empty cells are ignored

---

## Running the Application

Run the script:

```bash
python main.py
```

On the first run:

1. A browser window will open
2. Log into your Google account
3. Grant YouTube permissions

The app will then:

* Create a playlist named `Zenék`
* Add all videos from the Excel file

---

## Playlist Privacy

In the `create_playlist()` function:

```python
'privacyStatus': 'private'
```

Possible values:

* `private`
* `public`
* `unlisted`

---

## Project Structure

```text
project-folder/
│
├── main.py
├── client_secret.json
├── zenek.xlsx
└── README.md
```

---

## Example Output

```text
Adding video ID: abc123 to playlist
Adding video ID: xyz456 to playlist
Done
```

---

## Possible Improvements

* Detect duplicate videos
* Support multiple playlists
* Export playlist URL after creation
* GUI version using Tkinter or PyQt
* Drag & drop Excel upload

---

## License

This project is free to use for educational and personal purposes.
