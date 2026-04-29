import argparse
import json
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8')


def load_json(path: Path) -> dict:
    return json.loads(read_text(path))


def parse_markdown(text: str) -> dict:
    lines = text.replace('\r\n', '\n').split('\n')
    title = 'Untitled Document'
    sections = []
    current = None

    def push_current():
        nonlocal current
        if current:
            sections.append(current)
            current = None

    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line.startswith('# '):
            if title == 'Untitled Document':
                title = line[2:].strip()
            else:
                push_current()
                current = {'heading': line[2:].strip(), 'paragraphs': [], 'bullets': []}
            continue
        if line.startswith('## '):
            push_current()
            current = {'heading': line[3:].strip(), 'paragraphs': [], 'bullets': []}
            continue
        if current is None:
            current = {'heading': '', 'paragraphs': [], 'bullets': []}
        if line.startswith('- ') or line.startswith('* '):
            current['bullets'].append(line[2:].strip())
        else:
            current['paragraphs'].append(line)

    push_current()
    if not sections:
        sections = [{'heading': '', 'paragraphs': [text.strip()], 'bullets': []}]
    return {'title': title, 'sections': sections}


def load_spec(input_path: Path) -> dict:
    ext = input_path.suffix.lower()
    if ext == '.json':
        return load_json(input_path)
    if ext in {'.md', '.markdown', '.txt'}:
        return parse_markdown(read_text(input_path))
    raise SystemExit(f'Unsupported input type: {ext}')


def style_document(doc: Document, title: str, author: str = ''):
    core = doc.core_properties
    core.author = author or 'OpenClaw'
    core.title = title

    style = doc.styles['Normal']
    style.font.name = 'Microsoft YaHei'
    style.font.size = Pt(12)


def add_title(doc: Document, title: str):
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    r = p.add_run(title)
    r.bold = True
    r.font.name = 'Microsoft YaHei'
    r.font.size = Pt(18)


def add_section(doc: Document, section: dict):
    heading = str(section.get('heading', '')).strip()
    if heading:
        h = doc.add_paragraph()
        rh = h.add_run(heading)
        rh.bold = True
        rh.font.name = 'Microsoft YaHei'
        rh.font.size = Pt(14)
    for para in section.get('paragraphs', []) or []:
        p = doc.add_paragraph()
        rp = p.add_run(str(para))
        rp.font.name = 'Microsoft YaHei'
        rp.font.size = Pt(12)
        p.paragraph_format.first_line_indent = Pt(24)
    for bullet in section.get('bullets', []) or []:
        p = doc.add_paragraph(style='List Bullet')
        rb = p.add_run(str(bullet))
        rb.font.name = 'Microsoft YaHei'
        rb.font.size = Pt(12)


def build_docx(spec: dict, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    title = str(spec.get('title', 'Untitled Document'))
    author = str(spec.get('author', 'OpenClaw'))
    style_document(doc, title, author)
    add_title(doc, title)
    for section in spec.get('sections', []) or []:
        add_section(doc, section)
    doc.save(str(output_path))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    spec = load_spec(Path(args.input))
    build_docx(spec, Path(args.output))
    print(Path(args.output).resolve())


if __name__ == '__main__':
    main()
