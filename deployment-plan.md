# Railway Deployment Plan

To successfully deploy this MCP server to Railway, we need to adapt the codebase to run in a cloud environment where there is no interactive terminal and files should ideally not be hardcoded or committed to git. 

Here is the plan to make the server production-ready for Railway.

## Code Changes (Already Completed)

### `google-mcp-server/server.py`
- Modified the `uvicorn.run` command to listen on `0.0.0.0` and use the dynamic `PORT` environment variable assigned by Railway.
- Updated the `ask_approval` function to bypass the `input()` prompt if the `REQUIRE_APPROVAL` environment variable is set to `false`.

### `google-mcp-server/auth.py`
- Added logic to check for `GOOGLE_CREDENTIALS_JSON` and `GOOGLE_TOKEN_JSON` environment variables.
- Bypassed the need for physical credentials files on the cloud while keeping them working for local development.

### `google-mcp-server/.gitignore`
- Created a `.gitignore` file to ensure `credentials.json`, `token.json`, and `__pycache__` are explicitly ignored when pushing to the git repository.

### `google-mcp-server/Procfile`
- Created a standard `Procfile` containing: `web: uvicorn server:app --host 0.0.0.0 --port $PORT` to tell Railway exactly how to start the FastAPI server.

## Next Steps for You (Railway Setup)

> [!IMPORTANT]
> **Handling Google Credentials**
> `credentials.json` and `token.json` contain sensitive secrets and should **never** be committed to your GitHub repository. The setup below ensures they are safely injected.

Once you are ready to deploy, follow these steps:
1. Initialize a Git repository, commit the files, and push to GitHub.
2. Go to your [Railway Dashboard](https://railway.app/).
3. Click **New Project** -> **Deploy from GitHub repo** and select your repository.
4. Go to the **Variables** tab in your Railway project.
5. Add the following variables:
   - `REQUIRE_APPROVAL` = `false`
   - `GOOGLE_CREDENTIALS_JSON` = *(Paste the entire contents of your local `credentials.json` file)*
   - `GOOGLE_TOKEN_JSON` = *(Paste the entire contents of your local `token.json` file)*
6. Railway will automatically build and deploy your app. You can then generate a public domain for your service in the **Settings** tab.
