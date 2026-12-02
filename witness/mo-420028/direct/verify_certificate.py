"""Independent replay of the finite certificate against the text catalogue."""
import ast
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

root = Path(__file__).parent
data_file = root / "cube-unfoldings.txt"
cert_file = root.parent / "certificate.json"
rows = [ast.literal_eval(line) for line in data_file.read_text().splitlines()]
cert = json.loads(cert_file.read_bytes())
assert cert["weights"] == [1,2,4] and cert["modulus"] == 2088
assert len(cert["placements"]) == len(rows) == 261
placed = {}
for item in cert["placements"]:
    idx = item["id"]
    assert 0 <= idx < 261 and idx not in placed
    axes, signs, offset = item["axes"],item["signs"],item["offset"]
    assert sorted(axes) == [0,1,2] and all(s in [-1,1] for s in signs)
    parity = sum(axes[i] > axes[j] for i,j in [(0,1),(0,2),(1,2)])
    assert len(signs) == 3 and (-1)**parity * signs[0]*signs[1]*signs[2] == 1
    assert len(offset) == 3 and all(type(t) == int for t in offset)
    placed[idx] = [tuple(s*p[a]+t for a,s,t in zip(axes,signs,offset)) for p in rows[idx]]
cells = [p for row in placed.values() for p in row]
assert len(set(cells)) == len(cells) == 2088
assert {(x+2*y+4*z)%2088 for x,y,z in cells} == set(range(2088))

# Check supplied tree and independently discover all reached voxels without it.
tree = cert["tree"]
assert len(tree) == 260 and cert["root"] in placed
parents = {}
for edge in tree:
    i,j = edge["parent"],edge["child"]
    v,w = edge["parent_voxel"],edge["child_voxel"]
    assert 0 <= v < 8 and 0 <= w < 8 and j not in parents and j != cert["root"]
    assert sum(abs(a-b) for a,b in zip(placed[i][v],placed[j][w])) == 1
    parents[j] = i
for idx in placed:
    seen = set()
    while idx != cert["root"]:
        assert idx not in seen
        seen.add(idx)
        idx = parents[idx]
voxels = set(cells)
reached = {cells[0]}
todo = [cells[0]]
while todo:
    cell = todo.pop()
    for axis in range(3):
        for step in [-1,1]:
            q = list(cell)
            q[axis] += step
            q = tuple(q)
            if q in voxels and q not in reached:
                todo.append(q)
                reached.add(q)
assert reached == voxels
for path in [cert_file,data_file]:
    print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
print("PASS: 261 proper placements, 2088 distinct cells and residues, "
      "260 valid rooted edges, 2088 face-connected voxels.")
print("Completed UTC",datetime.now(timezone.utc).isoformat())
