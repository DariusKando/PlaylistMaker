# pip install pandas google_auth_oauthlib google-api-python-client
import pandas as pd
import google_auth_oauthlib.flow as auth
import googleapiclient.discovery
import googleapiclient.errors

API_SERVICE_NAME = 'youtube'
API_VERSION = 'v3'
CLIENT_SECRET_FILE = 'client_secret.json'

# Function to authenticate and build the YouTube service
def get_authenticated_service():
    scopes = ["https://www.googleapis.com/auth/youtube.force-ssl"]
    flow = auth.InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, scopes)
    credentials = flow.run_local_server(port=0)
    return googleapiclient.discovery.build(API_SERVICE_NAME, API_VERSION, credentials=credentials)

# Function to create a playlist
def create_playlist(youtube, title, description):
    body = {
        'snippet': {
            'title': title,
            'description': description,
            'defaultLanguage': 'en'
        },
        'status': {
            'privacyStatus': 'private'  # 'public' or 'private' or 'unlisted'
        }
    }
    playlist_response = youtube.playlists().insert(
        part='snippet,status',
        body=body
    ).execute()
    
    return playlist_response['id']

# Function to add videos to an existing playlist
def add_video_to_playlist(youtube, playlist_id, video_id):
    body = {
        'snippet': {
            'playlistId': playlist_id,
            'resourceId': {
                'kind': 'youtube#video',
                'videoId': video_id
            }
        }
    }
    youtube.playlistItems().insert(
        part='snippet',
        body=body
    ).execute()

# Load YouTube links from an Excel file
def load_links_from_excel(file_path):
    df = pd.read_excel(file_path)  # Read the Excel file into a DataFrame
    links = []  # List to store all collected YouTube links

    # Iterate through each row in the DataFrame
    for index, row in df.iterrows():
        # Collect all links in the row (ignore the first element if it's the date)
        row_links = row[1:].dropna().tolist()  # Exclude the first column (date)
        links.extend(row_links)  # Add the links to the main list

    return links

# Main function
def main():
    # Authenticate and build YouTube service
    youtube = get_authenticated_service()
    
    # Load links from Excel
    file_path = 'zenek.xlsx'   # Path
    youtube_links = load_links_from_excel(file_path)
    
    # Create a new playlist
    playlist_id = create_playlist(youtube, 'Zenék', "Let's party")
    
    # Add each video to the playlist
    for link in youtube_links:
        video_id = link.split('v=')[-1]
        if "&" in video_id:
            video_id = video_id.split('&')[0]
        print(f"Adding video ID: {video_id} to playlist")
        add_video_to_playlist(youtube, playlist_id, video_id)

if __name__ == '__main__':
    main()
    print('Done')