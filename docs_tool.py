# pyrefly: ignore [missing-import]
from googleapiclient.discovery import build
from auth import authenticate_google

def append_to_doc(doc_id: str, content: str) -> dict:
    """
    Appends text content to the end of a Google Doc.
    """
    creds = authenticate_google()
    service = build('docs', 'v1', credentials=creds)

    # First, get the document to find its end index
    document = service.documents().get(documentId=doc_id).execute()
    
    # The end index is right before the last newline of the body
    content_list = document.get('body').get('content')
    if content_list:
        end_index = content_list[-1].get('endIndex') - 1
    else:
        end_index = 1
        
    # Build the insertText request
    requests = [
        {
            'insertText': {
                'location': {
                    'index': end_index,
                },
                'text': '\n' + content
            }
        }
    ]

    # Execute the batchUpdate request
    result = service.documents().batchUpdate(
        documentId=doc_id, body={'requests': requests}).execute()
        
    return result
