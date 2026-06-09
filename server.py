import asyncio
# pyrefly: ignore [missing-import]
from fastapi import FastAPI, HTTPException
# pyrefly: ignore [missing-import]
from pydantic import BaseModel
import sys
import os

# pyrefly: ignore [missing-import]
from docs_tool import append_to_doc
# pyrefly: ignore [missing-import]
from gmail_tool import create_email_draft

app = FastAPI(title="Google MCP Server")

@app.get("/")
def read_root():
    return {"message": "Welcome"}

class AppendDocRequest(BaseModel):
    doc_id: str
    content: str

class CreateEmailDraftRequest(BaseModel):
    to: str
    subject: str
    body: str

async def ask_approval(action_name: str, payload: dict) -> bool:
    """
    Asynchronously asks for approval in the terminal.
    """
    print(f"\n--- ACTION REQUIRED ---")
    print(f"Action: {action_name}")
    print(f"Payload: {payload}")
    
    # Check if approval is disabled via environment variable
    require_approval_env = os.environ.get("REQUIRE_APPROVAL", "true").lower()
    if require_approval_env in ("false", "0", "no"):
        print("Approval skipped (REQUIRE_APPROVAL is false).")
        return True

    # We use asyncio to run the input prompt in a separate thread so it doesn't block the FastAPI event loop
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, input, "Approve? (y/n): ")
    
    return response.strip().lower() == 'y'

@app.post("/append_to_doc")
async def handle_append_to_doc(req: AppendDocRequest):
    payload = req.model_dump()
    approved = await ask_approval("append_to_doc", payload)
    
    if not approved:
        raise HTTPException(status_code=403, detail="Action rejected by user in terminal.")
        
    try:
        # Run synchronous API call in executor
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, append_to_doc, req.doc_id, req.content)
        return {"status": "success", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/create_email_draft")
async def handle_create_email_draft(req: CreateEmailDraftRequest):
    payload = req.model_dump()
    approved = await ask_approval("create_email_draft", payload)
    
    if not approved:
        raise HTTPException(status_code=403, detail="Action rejected by user in terminal.")
        
    try:
        # Run synchronous API call in executor
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, create_email_draft, req.to, req.subject, req.body)
        return {"status": "success", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # pyrefly: ignore [missing-import]
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=True)
