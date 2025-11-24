from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import re

class HTMLValidatorInput(BaseModel):
    """Input schema for HTMLValidator."""
    html_code: str = Field(..., description="HTML code to validate")

class HTMLValidatorTool(BaseTool):
    name: str = "HTML Validator"
    description: str = "Validates HTML code and checks for common issues like unclosed tags, missing attributes, and syntax errors"
    args_schema: Type[BaseModel] = HTMLValidatorInput

    def _run(self, html_code: str) -> str:
        issues = []
        
        # Check for basic HTML structure
        if not re.search(r'<!DOCTYPE html>', html_code, re.IGNORECASE):
            issues.append("Missing DOCTYPE declaration")
        
        # Check for unclosed tags
        opening_tags = re.findall(r'<(\w+)[^>]*>', html_code)
        closing_tags = re.findall(r'</(\w+)>', html_code)
        
        # Self-closing tags to ignore
        self_closing = ['img', 'br', 'hr', 'input', 'meta', 'link']
        
        for tag in opening_tags:
            if tag.lower() not in self_closing:
                if opening_tags.count(tag) > closing_tags.count(tag):
                    issues.append(f"Unclosed <{tag}> tag")
        
        # Check for required attributes
        img_tags = re.findall(r'<img[^>]*>', html_code)
        for img in img_tags:
            if 'alt=' not in img:
                issues.append("Image tag missing 'alt' attribute")
        
        # Check for basic structure tags
        if '<html' not in html_code.lower():
            issues.append("Missing <html> tag")
        if '<head' not in html_code.lower():
            issues.append("Missing <head> tag")
        if '<body' not in html_code.lower():
            issues.append("Missing <body> tag")
        
        if issues:
            return f"HTML Validation Issues Found:\n" + "\n".join(f"- {issue}" for issue in issues)
        else:
            return "HTML is valid! No issues found."