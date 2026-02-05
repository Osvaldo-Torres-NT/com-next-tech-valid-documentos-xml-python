from typing import Optional
from pydantic import BaseModel

class loadDocumentDataModel(BaseModel):
    rfc_receptor: Optional[str]