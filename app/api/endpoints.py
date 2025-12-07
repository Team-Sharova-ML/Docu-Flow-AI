from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.docx_parser import DocxParser
from app.services.llm_service import LLMService

router = APIRouter()

@router.post("/audit-document")
async def audit_document(file: UploadFile = File(...)):
    """
    Full document audit: Geometry checks + AI Content Analysis.
    """
    if not file.filename.endswith('.docx'):
        raise HTTPException(status_code=400, detail="Only .docx files supported")
    
    # 1. Parsing Logic (Simulation)
    parser = DocxParser(file.file)
    margins = parser.check_margins()
    
    # 2. AI Analysis Logic (Simulation call to Ollama)
    ai_summary = await LLMService.analyze_text(parser.get_text_preview())
    
    return {
        "filename": file.filename,
        "compliance_status": "Review Needed" if not margins['valid'] else "Pass",
        "geometry_check": margins,
        "ai_insight": ai_summary
    }