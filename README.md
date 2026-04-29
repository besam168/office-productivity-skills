# office-productivity-skills

OpenClaw 办公文档技能合集。

## 包含内容

- `skills/docx-generator`：生成简单 Word `.docx`
- `skills/minimax-docx`：高级 Word `.docx` 创建、编辑、模板处理
- `skills/minimax-xlsx`：Excel / `.xlsx` / `.csv` 创建、读取、编辑、分析
- `skills/pptx-generator`：PPT / `.pptx` 创建、编辑、读取
- `skills/word-to-pdf`：Word 转 PDF

## 适用场景

适用于另一台 OpenClaw 电脑快速补齐办公室文档能力：
- 写 Word
- 做 Excel
- 出 PPT
- 转 PDF

## 推荐目录结构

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

## 安装方法

### 1. 克隆仓库

```powershell
git clone git@github.com:besam168/office-productivity-skills.git
```

### 2. 复制 skills 到 OpenClaw 工作区

把仓库里的 `skills/` 目录内容复制到：

```powershell
C:\Users\<用户名>\.openclaw\workspace\skills\
```

### 3. 重启 OpenClaw

```powershell
openclaw status
openclaw gateway restart
```

## 中文教程

详见：
- `docs/install-guide-zh.md`

## 说明

- 建议 Windows 机器预装 Python 与 Node.js
- 某些高级 Word 能力可能还会用到 LibreOffice
- 具体使用方法请阅读各 skill 目录内的 `SKILL.md`
