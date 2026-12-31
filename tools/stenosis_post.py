"""Recompute geometry, flow and wall quantities from a Fluent case/data pair.

Usage: python stenosis_post.py CASE.cas.h5 DATA.dat.h5 NAME OUT.npz
"""
import re, sys, json
import h5py
import numpy as np

case, dat, name, out = sys.argv[1:5]
c, d = h5py.File(case), h5py.File(dat)
txt = "\n".join((lambda v: v.decode("utf-8", "ignore") if isinstance(v, bytes) else str(v))(
    (lambda a: a[0] if getattr(a, "shape", ()) else a)(c["settings"][k][()])) for k in c["settings"] if c["settings"][k].dtype.kind in "OS")
i = txt.index("(materials ((blood fluid"); blk = txt[i:i + 6000]; print(name, "viscosity:", re.search(r"\(viscosity .{0,120}", blk).group(0))
for p in (r'\(name \. "wave"\) \(definition \. "[^"]*"', r'\(name \. "v_profile"\) \(definition \. "[^"]*"', r"\(udf/libname[^)]*\)", r"\(p \(constant \. 13332\)"):
    print("  ", [m.group(0) for m in re.finditer(p, txt)][:2])
m = c["meshes/1"]
xyz = m["nodes/coords"][list(m["nodes/coords"])[0]][()]; print("  bounds", xyz.min(0), xyz.max(0))
nn = m["faces/nodes/1/nnodes"][()].astype(int); fn = m["faces/nodes/1/nodes"][()].astype(int) - 1
st = np.concatenate([[0], np.cumsum(nn)[:-1]])
fc = np.add.reduceat(xyz[fn], st) / nn[:, None]
c0 = m["faces/c0/1"][()].astype(int) - 1; c1 = m["faces/c1/1"][()].astype(int) - 1
nc = int(m.attrs["cellCount"][0]); cc = np.zeros((nc, 3)); k = np.zeros(nc); fi = fc[: len(c1)]
np.add.at(cc, c0, fc); np.add.at(k, c0, 1)
np.add.at(cc, c1, fi); np.add.at(k, c1, 1); cc /= k[:, None]
z = m["faces/zoneTopology"]; names = z["name"][0].decode().split(";"); lo, hi = z["minId"][()], z["maxId"][()]
zones = {n: (int(a) - 1, int(b)) for n, a, b in zip(names, lo, hi)}; print("  zones", zones)
R = d["results/1/phase-1"]
def ff(var):
    """Return {(first, last): array} for a face variable, with 0-based face ids."""
    g = R["faces"][var]; o = {}
    for s in g:
        a = g[s].attrs; o[(int(a["minId"][0]) - 1, int(a["maxId"][0]))] = g[s][()]
    return o
flux = np.concatenate(list(ff("SV_FLUX").values())) if len(ff("SV_FLUX")) == 1 else None
q = {n: float(flux[a:b].sum()) for n, (a, b) in zones.items() if n in ("inlet", "outlet")}; print("  mass flux kg/s", q)
U = np.stack([R["cells"][v]["1"][()] for v in ("SV_U", "SV_V", "SV_W")], 1); P = R["cells/SV_P/1"][()]; MU = R["cells/SV_MU_LAM/1"][()]
ax = int(np.argmax(np.ptp(xyz, 0))); r = np.linalg.norm(np.delete(cc, ax, 1), axis=1)
ws = ff("SV_WALL_SHEAR"); print("  wall shear blocks", {k: v.shape for k, v in ws.items()})
walls = [n for n in zones if n.startswith("wall")]; ids = np.concatenate([np.arange(*zones[n]) for n in walls])
arr = np.concatenate(list(ws.values())); key = np.concatenate([np.arange(a, b) for a, b in ws])
pos = np.searchsorted(key, ids) if np.all(np.diff(key) > 0) else np.array([np.where(key == j)[0][0] for j in ids])
v = xyz[fn]; tri = nn[ids]; area = np.zeros(len(ids))
for t in range(1, nn[ids].max() - 1):
    s = tri > t + 1; a0 = v[st[ids[s]]]; area[s] += 0.5 * np.linalg.norm(np.cross(v[st[ids[s]] + t] - a0, v[st[ids[s]] + t + 1] - a0), axis=1)
raw = np.linalg.norm(arr[pos], axis=1); tau_a = raw / area
wz, wr = fc[ids][:, ax], np.linalg.norm(np.delete(fc[ids], ax, 1), axis=1)
print("  raw wall max/min", raw.max(), raw.min(), " /area", tau_a.max(), tau_a.min())
sp = np.linalg.norm(U, axis=1); print("  speed max", sp.max(), " P", P.min(), P.max(), " mu", MU.min(), MU.max(), " rmin", wr.min(), "rmax", wr.max(), "z throat", wz[wr.argmin()])
np.savez_compressed(out, cc=cc, U=U, P=P, MU=MU, wz=wz, wr=wr, raw=raw, area=area, ax=ax)
