# OKF Knowledge Converter — Dify Workflow

## Purpose

Converts unstructured enterprise documents (PDF, DOCX, Markdown, TXT) into validated **OKF v0.2-compatible Markdown knowledge concepts** using AI-assisted extraction.

This is **not** a simple PDF-to-Markdown converter. It is an intelligent **knowledge production pipeline** that:

1. Extracts document content
2. Analyses and understands the document
3. Classifies the concept type
4. Extracts primary and secondary concepts with evidence
5. Extracts relationships between concepts
6. Builds a canonical intermediate JSON model
7. Deterministically generates OKF Markdown (YAML frontmatter + body)
8. Validates the output
9. Self-corrects up to 3 times if validation fails
10. Returns the final OKF Markdown with full validation report

---

## Architecture

```
UPLOAD DOCUMENT
      ↓
[Start Node] — source_document (file) + source_name (text)
      ↓
[Document Extractor] — Native Dify extraction (PDF/DOCX/MD/TXT → text)
      ↓
[LLM — Document Analysis] — Identifies concept type, title, sections, terminology
      ↓
[LLM — Concept Extraction] — Extracts primary + secondary concepts with evidence
      ↓
[LLM — Relationship Extraction] — Extracts source-grounded relationships only
      ↓
[LLM — OKF JSON Model] — Builds the canonical intermediate JSON
      ↓
[Code — OKF Generator] — Deterministic YAML frontmatter + Markdown generation
      ↓
[Code — Validator] — Structural, content, link, and trust validation
      ↓
[IF/ELSE] — Valid? → Output success | Invalid? → Correction loop
      ↓
[LLM — Correction] × up to 3 attempts → Re-validate each time
      ↓
[End] — Returns OKF Markdown + validation report + JSON + summaries
```

### Node Inventory (19 nodes, 18 edges)

| # | Node ID | Type | Purpose |
|---|---------|------|---------|
| 1 | `node-start` | start | User inputs: file upload + optional name |
| 2 | `node-doc-extractor` | document-extractor | Extracts text from uploaded file |
| 3 | `node-llm-analysis` | llm | Document understanding and classification |
| 4 | `node-llm-concepts` | llm | Concept extraction with evidence |
| 5 | `node-llm-relationships` | llm | Relationship extraction (source-grounded) |
| 6 | `node-llm-json-model` | llm | OKF v0.2 intermediate JSON assembly |
| 7 | `node-code-okf-generator` | code | Deterministic OKF Markdown generation |
| 8 | `node-code-validator-1` | code | First validation pass |
| 9 | `node-ifelse-1` | if-else | Route: valid → end, invalid → correction |
| 10 | `node-end-success` | end | Output if valid on first pass |
| 11 | `node-llm-correction-1` | llm | First correction attempt |
| 12 | `node-code-validator-2` | code | Second validation pass |
| 13 | `node-ifelse-2` | if-else | Route: valid → end, invalid → correction 2 |
| 14 | `node-end-success-2` | end | Output if valid on second pass |
| 15 | `node-llm-correction-2` | llm | Second correction attempt |
| 16 | `node-code-validator-3` | code | Third (final) validation pass |
| 17 | `node-ifelse-3` | if-else | Route: valid → end, invalid → FAILED |
| 18 | `node-end-success-3` | end | Output if valid on third pass |
| 19 | `node-end-failed` | end | Output with FAILED status (max corrections exceeded) |

---

## Dify Version Assumptions

| Property | Value |
|----------|-------|
| **DSL Version** | `0.6.0` |
| **App Mode** | `workflow` |
| **Target Dify** | v0.6.x+ (self-hosted or cloud) |
| **Node Types Used** | `start`, `document-extractor`, `llm`, `code`, `if-else`, `end` |
| **Code Language** | Python 3 (sandbox) |

### LLM Model Configuration

The workflow is configured with `gpt-4o-mini` on Azure OpenAI by default:

```yaml
provider: langgenius/azure_openai/azure_openai
name: gpt-4o-mini
```

**After importing, you MUST reconfigure the LLM nodes** to match your actual model setup. The workflow will work with any chat-mode LLM that supports:
- Long context (8K+ recommended)
- JSON mode / structured output
- Low temperature (0.05–0.1)

Recommended models:
- GPT-4o / GPT-4o-mini (Azure OpenAI or OpenAI)
- Claude 3.5 Sonnet / Claude 4
- Gemini 2.5 Pro / Flash

---

## Required Model Configuration

After import, update **all 6 LLM nodes** with your provider:

1. **LLM — Document Analysis** (`node-llm-analysis`)
2. **LLM — Concept Extraction** (`node-llm-concepts`)
3. **LLM — Relationship Extraction** (`node-llm-relationships`)
4. **LLM — OKF JSON Model** (`node-llm-json-model`)
5. **LLM — Correction (Attempt 1)** (`node-llm-correction-1`)
6. **LLM — Correction (Attempt 2)** (`node-llm-correction-2`)

---

## How to Import

1. Open your Dify instance
2. Navigate to **Studio** → **Create App** → **Import DSL**
3. Upload `okf-knowledge-converter.yml`
4. The workflow will be created with all 19 nodes and 18 edges
5. **Reconfigure the LLM model** in all LLM nodes to match your provider
6. Save and test

---

## How to Test

1. Import the workflow into Dify
2. Configure LLM nodes with your model
3. Click **Test** or **Run**
4. Upload `test-input.md` (included in this project) as the source document
5. Optionally set `source_name` to `Customer Claims Processing Guide`
6. Run the workflow
7. Verify the output matches the expected structure in `expected-output.md`
8. Check validation status is `true`
9. Review the `knowledge_json` for extracted concepts and relationships

---

## Expected Input

| Input | Type | Required | Description |
|-------|------|----------|-------------|
| `source_document` | File | Yes | PDF, DOCX, MD, or TXT document |
| `source_name` | Text | No | Override name for the source |

---

## Expected Output

| Output | Type | Description |
|--------|------|-------------|
| `okf_markdown` | String | Complete OKF v0.2 Markdown with YAML frontmatter |
| `validation_status` | String | `"true"` or `"false"` |
| `validation_errors` | String | JSON array of errors (empty if valid) |
| `validation_warnings` | String | JSON array of warnings |
| `knowledge_json` | String | Intermediate OKF JSON model |
| `concept_summary` | String | Human-readable concept summary |
| `relationship_summary` | String | Human-readable relationship count |

---

## OKF Markdown Output Structure

```markdown
---
type: procedure
title: "Customer Claims Processing"
description: "Enterprise procedure for processing customer insurance claims"
status: active
generated:
  by: "okf-converter/dify"
  at: "2026-08-10T09:30:00Z"
tags:
  - claims
  - operations
  - insurance
sources:
  - "claims_process.pdf"
---

# Customer Claims Processing

## Purpose
...

## Process
...

## Dependencies
- [Claims Management System](../claims_management_system.md)

## Relationships
- **Claims Processing** depends_on **Claims Management System**

## Source
- Original document: claims_process.pdf
```

---

## Known Limitations

1. **Single Primary Concept**: Version 1 generates one OKF file for the primary concept. Secondary concepts are available in `knowledge_json` but not rendered as separate files.

2. **No Loop Node**: Dify v0.6.x does not support true backward loops in the DSL. The correction chain is implemented as a bounded sequence: Validator → Correction 1 → Validator 2 → Correction 2 → Validator 3 → Final.

3. **No File Output**: The workflow returns OKF Markdown as a text string (`okf_markdown`), not as a downloadable file. Dify Code nodes cannot produce file-type outputs.

4. **Model Dependency**: LLM nodes must be manually reconfigured after import. Dataset IDs and model provider strings are workspace-specific.

5. **Code Sandbox Limits**: Python code nodes run in a sandboxed environment with 120s timeout and 256MB memory. Very large documents may hit these limits.

6. **YAML Frontmatter Parsing**: The validator uses simple string parsing rather than a full YAML parser (since `yaml` may not be available in the sandbox). This covers standard cases but may miss edge cases with complex YAML.

7. **Document Size**: Very large documents (100+ pages) may exceed LLM context windows. Consider chunking for production use.

---

## Future Extension Points

This workflow is designed to be extended to support:

- **Multi-concept output** → Generate multiple OKF Markdown files per document
- **Knowledge Graph** → Build graph relationships between OKF concepts
- **Git Repository** → Push generated OKF files to a Git repo
- **GraphRAG** → Index OKF concepts for retrieval-augmented generation
- **AI Agent** → Use OKF concepts as grounding for enterprise AI agents

---

## Files in This Project

| File | Description |
|------|-------------|
| `okf-knowledge-converter.yml` | **Primary deliverable** — importable Dify DSL |
| `README.md` | This documentation |
| `test-input.md` | Sample enterprise document for testing |
| `expected-output.md` | Expected OKF output for the test document |
| `validation-checklist.md` | Manual validation checklist |
