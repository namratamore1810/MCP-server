# Google MCP Server

This is an MCP-style server built with FastAPI that integrates with Google Docs and Gmail.

## Features
- `POST /append_to_doc`: Appends text to a Google Doc.
- `POST /create_email_draft`: Creates a Gmail draft.
- Terminal Approval: Before executing any action, the server prompts for `Approve? (y/n)` in the terminal.

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Google Cloud Project Setup**:
   - Go to the [Google Cloud Console](https://console.cloud.google.com/).
   - Create a new project or select an existing one.
   - Enable the **Google Docs API** and **Gmail API**.
   - Set up the **OAuth consent screen** (Internal or External).
   - Go to **Credentials** -> Create Credentials -> **OAuth client ID**.
   - Select **Desktop app** as the application type.
   - Download the JSON file and rename it to `credentials.json`.
   - Place `credentials.json` in the root of this `google-mcp-server` directory.

3. **Run the server**:
   ```bash
   python server.py
   ```
   *Alternatively, you can run:*
   ```bash
   uvicorn server:app --reload
   ```

4. **Authentication**:
   - The first time you trigger an action (or if you run `python auth.py` directly), a browser window will open asking you to log in with your Google Account and grant the necessary permissions.
   - Once granted, a `token.json` file will be created to store your access and refresh tokens.

## Usage

You can use `curl` or Postman to test the endpoints.

### Append to Google Doc

```bash
curl -X POST "http://localhost:8000/append_to_doc" \
     -H "Content-Type: application/json" \
     -d '{"doc_id": "YOUR_DOC_ID_HERE", "content": "Hello from MCP server!"}'
```
*Note: You can find your `doc_id` in the URL of your Google Doc: `https://docs.google.com/document/d/<DOC_ID>/edit`.*

### Create Gmail Draft

```bash
curl -X POST "http://localhost:8000/create_email_draft" \
     -H "Content-Type: application/json" \
     -d '{"to": "example@example.com", "subject": "Test Draft", "body": "This is a draft email."}'
```
