# OKF Knowledge Converter — Validation Checklist

Use this checklist to manually validate the workflow after importing into Dify.

---

## Pre-Import Checks

- [ ] `okf-knowledge-converter.yml` opens without YAML syntax errors
- [ ] File size is reasonable (not corrupted)
- [ ] DSL version field reads `0.6.0`

## Import Verification

- [ ] File imports successfully via Dify → Studio → Import DSL
- [ ] Workflow canvas shows all 19 nodes
- [ ] Workflow canvas shows all 18 edges (connections)
- [ ] No orphaned (disconnected) nodes
- [ ] No error indicators on any node

## Node Configuration

### Start Node
- [ ] `source_document` variable exists with type `file`
- [ ] `source_name` variable exists with type `text-input`
- [ ] `source_document` is marked as required
- [ ] `source_name` is marked as optional
- [ ] Allowed file extensions include: .pdf, .docx, .doc, .md, .txt

### Document Extractor Node
- [ ] Connected to Start node
- [ ] Input variable selector points to `node-start.source_document`
- [ ] Node type is `document-extractor`

### LLM Nodes (6 total)
- [ ] All 6 LLM nodes have a valid model configured
- [ ] Model provider matches your Dify installation
- [ ] Temperature is set low (0.05–0.1) for extraction nodes
- [ ] System prompts are present and correctly structured
- [ ] User prompts reference correct upstream variables
- [ ] No broken variable references (shown as red highlights in Dify)

### Code Nodes (4 total)
- [ ] OKF Markdown Generator code compiles without errors
- [ ] Validator (1) code compiles without errors
- [ ] Validator (2) code compiles without errors
- [ ] Validator (3) code compiles without errors
- [ ] All code nodes use `python3` language
- [ ] Input variable selectors point to correct upstream nodes
- [ ] Output variable types are correctly declared

### IF/ELSE Nodes (3 total)
- [ ] Validation Check 1 evaluates `node-code-validator-1.valid`
- [ ] Validation Check 2 evaluates `node-code-validator-2.valid`
- [ ] Validation Check 3 evaluates `node-code-validator-3.valid`
- [ ] Comparison operator is `is` with value `true`
- [ ] True branch → success End node
- [ ] False branch → correction LLM (or FAILED End for the final check)

### End Nodes (4 total)
- [ ] Output — Valid (Pass 1): outputs 7 variables
- [ ] Output — Valid (Pass 2): outputs 7 variables
- [ ] Output — Valid (Pass 3): outputs 7 variables
- [ ] Output — FAILED: outputs 6 variables (no validation_status = "true")
- [ ] All variable selectors resolve correctly

---

## Functional Testing

### Test 1: Markdown Document (Happy Path)
- [ ] Upload `test-input.md`
- [ ] Set `source_name` to "Customer Claims Processing Guide"
- [ ] Run the workflow
- [ ] Verify `validation_status` is `true`
- [ ] Verify `okf_markdown` starts with `---` (YAML frontmatter)
- [ ] Verify frontmatter contains `type:`, `title:`, `generated:` fields
- [ ] Verify `generated.by` is `okf-converter/dify`
- [ ] Verify `generated.at` contains a valid ISO timestamp
- [ ] Verify concept type is `procedure` (high confidence)
- [ ] Verify relationships are present and source-grounded
- [ ] Verify `concept_summary` mentions the primary concept
- [ ] Verify `relationship_summary` shows relationship count
- [ ] Verify `knowledge_json` is valid JSON

### Test 2: Empty/Minimal Document
- [ ] Upload a nearly empty .txt file (e.g., just "Hello")
- [ ] Run the workflow
- [ ] Verify it still produces valid OKF Markdown
- [ ] Verify concept type falls back to `knowledge` or `document`
- [ ] Verify no fabricated relationships appear

### Test 3: PDF Document
- [ ] Upload a real PDF document
- [ ] Run the workflow
- [ ] Verify Document Extractor successfully extracts text
- [ ] Verify downstream processing works correctly

### Test 4: DOCX Document
- [ ] Upload a real DOCX document
- [ ] Run the workflow
- [ ] Verify Document Extractor successfully extracts text

---

## OKF Output Validation

### Structural Checks
- [ ] YAML frontmatter starts with `---` and ends with `---`
- [ ] YAML frontmatter parses without errors
- [ ] No duplicate metadata keys
- [ ] Markdown body follows the frontmatter

### Content Checks
- [ ] `type` field matches the extracted concept type
- [ ] `title` field matches the extracted concept title
- [ ] Content is derived from the source document (not fabricated)
- [ ] Domain terminology is preserved accurately

### Trust Checks
- [ ] `generated.by` is `okf-converter/dify` (not fabricated)
- [ ] `generated.at` is a valid ISO timestamp (not fabricated)
- [ ] No `verified.by` field exists (unless explicitly provided)
- [ ] No `verified.at` field exists (unless explicitly provided)
- [ ] No `stale_after` field exists (unless explicitly provided)

### Link Checks
- [ ] Markdown links are syntactically valid `[text](url)`
- [ ] No empty link targets
- [ ] Dependency links use relative paths

---

## Correction Loop Validation

- [ ] Intentionally break the OKF Markdown (e.g., remove frontmatter)
- [ ] Verify the validator catches the error
- [ ] Verify the correction LLM fixes the issue
- [ ] Verify the re-validator confirms the fix
- [ ] Verify the loop terminates after at most 3 correction attempts

---

## Security Checks

- [ ] No raw source document content leaked in final output
- [ ] No system prompts exposed in the response
- [ ] No API keys or credentials visible
- [ ] Debug outputs do not contain full document text
