from google.auth.transport.requests import Request
from googleapiclient.http import MediaIoBaseDownload
import io
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os
from google_drive.extractor import extract_text
from tenacity import retry, stop_after_attempt, wait_exponential

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

CREDENTIALS_FILE = "config/credentials.json"
TOKEN_FILE = "config/token.json"


def authenticate():
    credentials = None

    if os.path.exists(TOKEN_FILE):
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE,
                SCOPES
            )
            credentials = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(credentials.to_json())

    return credentials

def extract_text(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except UnicodeDecodeError:
        with open(file_path, "r", encoding="latin-1") as file:
            return file.read()

    except Exception as e:
        print(f"Failed to extract content from {file_path}: {e}")
        return ""

def list_files(service, folder_id="root", path=""):
    results = service.files().list(
        q=f"'{folder_id}' in parents and trashed = false",
        pageSize=100,
        fields="nextPageToken, files(id, name, mimeType, size, createdTime, modifiedTime, parents, owners)"
    ).execute()

    files = results.get("files", [])

    for file in files:
        current_path = f"{path}/{file['name']}"

        print(f"Path: {current_path}")
        print(f"Metadata: {file}")
        print("-" * 80)

        # Google Drive folder
        if file["mimeType"] == "application/vnd.google-apps.folder":
            list_files(
                service,
                folder_id=file["id"],
                path=current_path
            )

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
def download_file(service, file_id, file_name):
    request = service.files().get_media(fileId=file_id)

    file_buffer = io.BytesIO()
    downloader = MediaIoBaseDownload(file_buffer, request)

    done = False

    while not done:
        status, done = downloader.next_chunk()

    file_buffer.seek(0)

    with open(file_name, "wb") as file:
        file.write(file_buffer.read())

    logger.info("Downloaded: %s", file_name)


def extract_text(file_path):
    if extension == ".zip":
        return extract_zip(file_path)
    if path.stat().st_size == 0:
        return ""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except UnicodeDecodeError:
        with open(file_path, "r", encoding="latin-1") as file:
            return file.read()

    except Exception as e:
        print(f"Failed to extract content from {file_path}: {e}")
        return ""

if __name__ == "__main__":
    credentials = authenticate()

    service = build(
        "drive",
        "v3",
        credentials=credentials
    )

    file_id = "1cUcHPFoKAHzGy3f8Rakx8Ya0M0WfMKy6"

    download_file(
        service,
        file_id,
        "hello_downloaded.txt"
    )