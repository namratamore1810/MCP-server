import os.path
import json

# pyrefly: ignore [missing-import]
from google.auth.transport.requests import Request
# pyrefly: ignore [missing-import]
from google.oauth2.credentials import Credentials
# pyrefly: ignore [missing-import]
from google_auth_oauthlib.flow import InstalledAppFlow

# If modifying these scopes, delete the file token.json.
SCOPES = [
    'https://www.googleapis.com/auth/documents',
    'https://www.googleapis.com/auth/gmail.compose'
]

def authenticate_google():
    """Shows basic usage of the Docs API and Gmail API.
    Prints the document title and creates a draft email.
    """
    creds = None
    
    # Try loading token from environment variable first
    token_env = os.environ.get("GOOGLE_TOKEN_JSON")
    if token_env:
        try:
            token_data = json.loads(token_env)
            creds = Credentials.from_authorized_user_info(token_data, SCOPES)
        except Exception as e:
            print(f"Error loading GOOGLE_TOKEN_JSON from env: {e}")

    # Fallback to token.json file
    if not creds and os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Check if we are running in Railway where we cannot authenticate interactively
            if os.environ.get("RAILWAY_ENVIRONMENT") or os.environ.get("REQUIRE_APPROVAL", "").lower() in ("false", "0", "no"):
                raise Exception("Missing or invalid GOOGLE_TOKEN_JSON. Cannot perform interactive OAuth login in a cloud environment.")
                
            creds_env = os.environ.get("GOOGLE_CREDENTIALS_JSON")
            if creds_env:
                client_config = json.loads(creds_env)
                flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
            else:
                if not os.path.exists('credentials.json'):
                    raise FileNotFoundError("credentials.json not found. Please download it from Google Cloud Console or set GOOGLE_CREDENTIALS_JSON.")
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                
            creds = flow.run_local_server(port=0)
            
        # Save the credentials for the next run if local
        if not os.environ.get("RAILWAY_ENVIRONMENT"):
            with open('token.json', 'w') as token:
                token.write(creds.to_json())

    return creds

if __name__ == '__main__':
    authenticate_google()
