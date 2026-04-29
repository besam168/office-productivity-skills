# office-productivity-skills

> A curated OpenClaw skill bundle for office-style document work on Windows: Word, Excel, PowerPoint, and PDF workflows.

这个仓库的目标很简单：
把常用的 **Office / 办公文档类 OpenClaw skills** 收成一个可以直接复用、迁移、分发的独立仓库，方便另一台电脑快速补齐文档生产力。

---

## What’s inside

### Included skills

| Skill | Purpose | Typical output |
|---|---|---|
| `docx-generator` | 快速生成简单 Word 文档 | `.docx` |
| `minimax-docx` | 高级 Word 创建、编辑、模板处理、占位符替换 | `.docx` |
| `minimax-xlsx` | Excel / 表格创建、读取、编辑、分析 | `.xlsx`, `.csv` |
| `pptx-generator` | PPT / 幻灯片创建、编辑、读取 | `.pptx` |
| `word-to-pdf` | Word 文档转 PDF | `.pdf` |

---

## Repository structure

```text
office-productivity-skills/
├─ README.md
├─ skills/
│  ├─ docx-generator/
│  ├─ minimax-docx/
│  ├─ minimax-xlsx/
│  ├─ pptx-generator/
│  └─ word-to-pdf/
└─ docs/
   └─ install-guide-zh.md
```

---

## Best use cases

这个仓库适合下面几类需求：

- 在另一台 OpenClaw 电脑快速补齐 Office 能力
- 想把 Word / Excel / PPT / PDF 文档技能打包带走
- 想做一个独立、清晰、可维护的文档生产力 skill 集
- 不想每次都从总工作区里临时复制插件

---

## Quick install

### 1) Clone the repo

**SSH (recommended):**

```powershell
git clone git@github.com:besam168/office-productivity-skills.git
```

If port 22 SSH is blocked on your machine, use GitHub SSH over 443:

```powershell
git clone ssh://git@ssh.github.com:443/besam168/office-productivity-skills.git
```

### 2) Copy the skills into your OpenClaw workspace

Copy the contents under `skills/` into:

```powershell
C:\Users\<YourUser>\.openclaw\workspace\skills\
```

After copying, your target machine should look like this:

```text
workspace\skills\docx-generator\
workspace\skills\minimax-docx\
workspace\skills\minimax-xlsx\
workspace\skills\pptx-generator\
workspace\skills\word-to-pdf\
```

### 3) Restart OpenClaw

```powershell
openclaw status
openclaw gateway restart
```

---

## Environment checklist

For best results on Windows, prepare these first:

### Required / commonly needed
- Python
- Node.js
- OpenClaw

### Recommended
- LibreOffice
- Microsoft Office or WPS Office (for manual opening / final inspection)

Quick checks:

```powershell
python --version
node --version
npm --version
openclaw status
```

Optional LibreOffice install on Windows:

```powershell
winget install TheDocumentFoundation.LibreOffice
```

---

## Skill guidance

### 1. `docx-generator`
Use for fast and simple Word generation.

Good for:
- reports
- essays
- letters
- simple structured documents

### 2. `minimax-docx`
Use for advanced `.docx` workflows.

Good for:
- template-based document generation
- placeholder replacement
- structure-sensitive editing
- preserving complex formatting

### 3. `minimax-xlsx`
Use for spreadsheet workflows.

Good for:
- Excel reports
- lists and tables
- simple financial sheets
- spreadsheet editing and validation

### 4. `pptx-generator`
Use for PowerPoint generation/editing.

Good for:
- project slides
- pitch decks
- class presentations
- visual reports

### 5. `word-to-pdf`
Use when a `.docx` needs to become a PDF for delivery.

---

## Verification after installation

At minimum, verify these:

- `docx-generator` can output a `.docx`
- `minimax-xlsx` can generate or read an `.xlsx`
- `pptx-generator` can produce a `.pptx`
- `word-to-pdf` can output a `.pdf`
- target files open correctly in Word / Excel / PowerPoint / WPS

---

## Chinese installation guide

See:

- [`docs/install-guide-zh.md`](docs/install-guide-zh.md)

This guide explains:
- plugin names
- which ones to install first
- where to copy them
- how to validate them on another machine
- common dependency requirements

---

## Recommended installation order

If you want the smoothest rollout on a new machine, install in this order:

### Phase 1 — lightweight essentials
1. `docx-generator`
2. `pptx-generator`
3. `word-to-pdf`

### Phase 2 — spreadsheet capability
4. `minimax-xlsx`

### Phase 3 — advanced Word workflows
5. `minimax-docx`

This order avoids getting blocked too early by heavier dependencies.

---

## Notes

- This repo is meant to be a **portable OpenClaw office skill bundle**, not a monolithic app.
- Each skill keeps its own `SKILL.md`, scripts, and references.
- When behavior or dependencies differ, always trust the individual skill’s `SKILL.md` first.

---

## Practical GitHub SSH note

This machine has already verified a working GitHub SSH-over-443 route.

If normal SSH push fails, use:

```powershell
ssh -T -p 443 git@ssh.github.com
git remote set-url origin ssh://git@ssh.github.com:443/besam168/office-productivity-skills.git
git push -u origin main
```

---

## Maintainer intent

This repo exists so office/document productivity skills stop living as scattered ad-hoc copies in a larger workspace.

目标不是“凑一个仓库”，而是把 **能真正复用的 OpenClaw 办公技能** 单独沉淀出来，后面换电脑、补环境、做分发都更省事。
