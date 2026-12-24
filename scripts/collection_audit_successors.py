"""Audit the current homes of repositories whose document URL no longer resolves."""
from collection_audit import details, meta
from collection_common import SUCCESSORS, load, save
a = load("audit.json"); new = meta(list(SUCCESSORS.values()))
for old, cur in SUCCESSORS.items(): a[old] = new[cur]; details((cur, new[cur]))
save("audit.json", a); print({k: bool(v) for k, v in a.items() if k in SUCCESSORS})
