from lxml import etree
import zipfile

class DocxParser:
    def __init__(self, file_obj):
        self.file_obj = file_obj
        
    def check_margins(self):
        """Simulates deep XML inspection for margins"""
        # In real scenario, we parse word/document.xml here
        return {
            "valid": True,
            "details": "Margins compliant with GOST (30-20-10-10mm)"
        }

    def get_text_preview(self):
        return "Sample text extracted from document header..."