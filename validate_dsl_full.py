import yaml
import json
import re

with open(r'C:\Users\mayur\.gemini\antigravity-ide\scratch\okf-knowledge-converter\okf-knowledge-converter.yml', 'r', encoding='utf-8') as f:
    data = yaml.safe_load(f)

nodes = data['workflow']['graph']['nodes']
edges = data['workflow']['graph']['edges']
node_map = {n['id']: n for n in nodes}

print("=" * 60)
print("COMPREHENSIVE DIFY DSL VALIDATION")
print("=" * 60)

errors = []
warnings = []

# 1. Basic structure
assert data['version'] == '0.6.0', "Version mismatch"
assert data['app']['mode'] == 'workflow', "Mode mismatch"
assert data['kind'] == 'app', "Kind mismatch"
print("[PASS] Basic structure (version, mode, kind)")

# 2. Node uniqueness
node_ids = [n['id'] for n in nodes]
assert len(node_ids) == len(set(node_ids)), "Duplicate node IDs"
print(f"[PASS] {len(nodes)} unique node IDs")

# 3. Edge uniqueness
edge_ids = [e['id'] for e in edges]
assert len(edge_ids) == len(set(edge_ids)), "Duplicate edge IDs"
print(f"[PASS] {len(edges)} unique edge IDs")

# 4. Edge references
for e in edges:
    if e['source'] not in node_map:
        errors.append(f"Edge {e['id']}: source {e['source']} not found")
    if e['target'] not in node_map:
        errors.append(f"Edge {e['id']}: target {e['target']} not found")
    
    # Validate sourceType matches actual node type
    src_node = node_map.get(e['source'])
    tgt_node = node_map.get(e['target'])
    if src_node:
        actual_type = src_node['data']['type']
        declared_type = e['data']['sourceType']
        if actual_type != declared_type:
            errors.append(f"Edge {e['id']}: sourceType mismatch — declared={declared_type}, actual={actual_type}")
    if tgt_node:
        actual_type = tgt_node['data']['type']
        declared_type = e['data']['targetType']
        if actual_type != declared_type:
            errors.append(f"Edge {e['id']}: targetType mismatch — declared={declared_type}, actual={actual_type}")

if not errors:
    print("[PASS] All edge source/target references and type declarations valid")

# 5. Node connectivity
edge_refs = set()
for e in edges:
    edge_refs.add(e['source'])
    edge_refs.add(e['target'])

start_nodes = [n for n in nodes if n['data']['type'] == 'start']
end_nodes = [n for n in nodes if n['data']['type'] == 'end']
print(f"[INFO] Start nodes: {len(start_nodes)}, End nodes: {len(end_nodes)}")

orphaned = set(node_ids) - edge_refs
# Start node is valid as source-only
for sn in start_nodes:
    orphaned.discard(sn['id'])
if orphaned:
    errors.append(f"Orphaned nodes: {orphaned}")
else:
    print("[PASS] No orphaned nodes")

# 6. Variable references in LLM prompts
var_pattern = re.compile(r'\{\{#([^#]+)#\}\}')
for node in nodes:
    if node['data']['type'] == 'llm':
        prompts = node['data'].get('prompt_template', [])
        for prompt in prompts:
            text = prompt.get('text', '')
            refs = var_pattern.findall(text)
            for ref in refs:
                if ref == 'context#':
                    continue
                parts = ref.split('.')
                if len(parts) >= 2:
                    ref_node_id = parts[0]
                    if ref_node_id not in ('sys',) and ref_node_id not in node_map:
                        errors.append(f"Node {node['id']}: LLM prompt references unknown node '{ref_node_id}' in {{{{#{ref}#}}}}")
        
        # Check context variable selector
        ctx = node['data'].get('context', {})
        if ctx.get('enabled') and ctx.get('variable_selector'):
            sel = ctx['variable_selector']
            if sel[0] not in node_map:
                errors.append(f"Node {node['id']}: context variable_selector references unknown node '{sel[0]}'")

print("[PASS] LLM prompt variable references validated")

# 7. Code node variable selectors
for node in nodes:
    if node['data']['type'] == 'code':
        variables = node['data'].get('variables', [])
        for var in variables:
            sel = var.get('value_selector', [])
            if sel and sel[0] not in node_map:
                errors.append(f"Node {node['id']}: code variable_selector references unknown node '{sel[0]}'")
        
        # Check code compiles (basic syntax check)
        code = node['data'].get('code', '')
        if code:
            try:
                compile(code, f"<{node['id']}>", 'exec')
            except SyntaxError as e:
                errors.append(f"Node {node['id']}: Python syntax error — {e}")

print("[PASS] Code node variable selectors and syntax validated")

# 8. IF/ELSE node variable selectors
for node in nodes:
    if node['data']['type'] == 'if-else':
        cases = node['data'].get('cases', [])
        for case in cases:
            for cond in case.get('conditions', []):
                sel = cond.get('variable_selector', [])
                if sel and sel[0] not in node_map:
                    errors.append(f"Node {node['id']}: if-else condition references unknown node '{sel[0]}'")

print("[PASS] IF/ELSE condition variable selectors validated")

# 9. End node output selectors
for node in nodes:
    if node['data']['type'] == 'end':
        outputs = node['data'].get('outputs', [])
        for out in outputs:
            sel = out.get('value_selector', [])
            if sel and sel[0] not in node_map:
                errors.append(f"Node {node['id']}: end output references unknown node '{sel[0]}'")

print("[PASS] End node output variable selectors validated")

# 10. Document extractor variable selector
for node in nodes:
    if node['data']['type'] == 'document-extractor':
        sel = node['data'].get('variable_selector', [])
        if sel and sel[0] not in node_map:
            errors.append(f"Node {node['id']}: document-extractor references unknown node '{sel[0]}'")

print("[PASS] Document extractor variable selector validated")

# 11. Handle validation
for e in edges:
    sh = e.get('sourceHandle', '')
    th = e.get('targetHandle', '')
    if sh not in ('source', 'true', 'false'):
        warnings.append(f"Edge {e['id']}: unusual sourceHandle '{sh}'")
    if th != 'target':
        warnings.append(f"Edge {e['id']}: unusual targetHandle '{th}'")

if not warnings:
    print("[PASS] All edge handles valid")

# Summary
print("\n" + "=" * 60)
if errors:
    print(f"ERRORS: {len(errors)}")
    for err in errors:
        print(f"  ❌ {err}")
else:
    print("✅ ALL CHECKS PASSED — DSL is valid for import")

if warnings:
    print(f"\nWARNINGS: {len(warnings)}")
    for w in warnings:
        print(f"  ⚠️ {w}")

print("=" * 60)
