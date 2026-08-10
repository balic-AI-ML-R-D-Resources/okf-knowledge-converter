import yaml
import json

with open(r'C:\Users\mayur\.gemini\antigravity-ide\scratch\okf-knowledge-converter\okf-knowledge-converter.yml', 'r', encoding='utf-8') as f:
    data = yaml.safe_load(f)

nodes = data['workflow']['graph']['nodes']
edges = data['workflow']['graph']['edges']
node_ids = [n['id'] for n in nodes]

print(f"Nodes: {len(nodes)}")
print(f"Edges: {len(edges)}")
print(f"DSL Version: {data['version']}")
print(f"App Mode: {data['app']['mode']}")

# Node types
for n in nodes:
    print(f"  {n['id']} -> type={n['data']['type']}, title={n['data']['title']}")

# Edge validation
edge_refs = set()
for e in edges:
    edge_refs.add(e['source'])
    edge_refs.add(e['target'])

missing = edge_refs - set(node_ids)
print(f"Missing node refs in edges: {missing if missing else 'NONE - ALL VALID'}")

# Check start node is reachable
sources = set(e['source'] for e in edges)
targets = set(e['target'] for e in edges)
orphaned = set(node_ids) - edge_refs
if 'node-start' in orphaned:
    orphaned.remove('node-start')  # start node is source only, valid
print(f"Orphaned nodes: {orphaned if orphaned else 'NONE'}")

# Check for duplicate node IDs
if len(node_ids) == len(set(node_ids)):
    print("Duplicate node IDs: NONE")
else:
    dupes = [nid for nid in node_ids if node_ids.count(nid) > 1]
    print(f"DUPLICATE NODE IDs: {set(dupes)}")

# Check edge IDs are unique
edge_ids = [e['id'] for e in edges]
if len(edge_ids) == len(set(edge_ids)):
    print("Duplicate edge IDs: NONE")
else:
    dupes = [eid for eid in edge_ids if edge_ids.count(eid) > 1]
    print(f"DUPLICATE EDGE IDs: {set(dupes)}")

# Validate sourceHandle/targetHandle
for e in edges:
    sh = e.get('sourceHandle', '')
    th = e.get('targetHandle', '')
    if sh not in ('source', 'true', 'false'):
        print(f"WARNING: Edge {e['id']} has unusual sourceHandle: {sh}")
    if th != 'target':
        print(f"WARNING: Edge {e['id']} has unusual targetHandle: {th}")

print("\n=== VALIDATION COMPLETE ===")
