---
name: docx-generator
description: "Generate simple Word .docx documents locally on Windows from JSON, Markdown, or plain text. Use when the user asks to create a Word document, essay, report, letter, article, or formatted text document. Supports title, headings, paragraphs, and bullet lists."
license: MIT
metadata:
  version: "1.0"
  category: productivity
---

# DOCX Generator

This skill creates `.docx` files locally using Python.

## Supported Inputs

- JSON spec
- Markdown outline
- Plain text

## Recommended usage

```powershell
python skills/docx-generator/scripts/make-docx.py --input test_outputs/demo_docx_spec.json --output test_outputs/demo.docx
```

Or via PowerShell wrapper:

```powershell
powershell -ExecutionPolicy Bypass -File skills/docx-generator/scripts/make-docx.ps1 -InputFile test_outputs/demo_docx_spec.json -OutputDocx test_outputs/demo.docx
```

## JSON format

```json
{
  "title": "Document Title",
  "author": "OpenClaw",
  "sections": [
    {
      "heading": "Section 1",
      "paragraphs": ["First paragraph", "Second paragraph"],
      "bullets": ["Point A", "Point B"]
    }
  ]
}
```

## Markdown rules

- First `# ` line becomes document title
- `## ` starts a new section
- `- ` / `* ` become bullets
- Other non-empty lines become paragraphs

## Notes

- Current version focuses on practical local generation
- It does not require Microsoft Word GUI to create the file
- Generated `.docx` should open normally in Microsoft Word or WPS
