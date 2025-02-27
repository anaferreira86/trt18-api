from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="TRT-18 Jurisprudence Extraction API",
              description="API para extração de jurisprudência do TRT-18",
              version="1.0.0")

class JurisprudenceRequest(BaseModel):
    caseDetails: str
    jurisprudenceScope: str
    citationFormat: str

class JurisprudenceItem(BaseModel):
    caseId: str
    summary: str
    citation: str

class JurisprudenceResponse(BaseModel):
    jurisprudence: List[JurisprudenceItem]

@app.post("/extract-jurisprudence", response_model=JurisprudenceResponse)
def extract_jurisprudence(request: JurisprudenceRequest):
    if request.citationFormat not in ["summary", "transcription", "full_reference"]:
        raise HTTPException(status_code=400, detail="Formato de citação inválido.")
    
    response_data = JurisprudenceResponse(
        jurisprudence=[
            JurisprudenceItem(
                caseId="RO 0001234-56.2023.5.18.0000",
                summary="Vínculo empregatício não reconhecido por falta de subordinação.",
                citation="TRT-18, 3ª Turma, RO 0001234-56.2023.5.18.0000."
            )
        ]
    )
    
    return response_data
