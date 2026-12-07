"""Envia uma pasta montada por tools/build.py como deploy de PRÉ-VISUALIZAÇÃO (nunca produção) na Vercel.
Uso: python3 tools/deploy_preview.py <pasta> <teamId> <nome-do-projeto>
A autenticação é feita fora deste script; nenhum token é lido ou gravado aqui."""
import hashlib, json, pathlib, sys, urllib.request

API = "https://api.vercel.com"


def call(method, path, body=None, headers=None, raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    h = {"Content-Type": "application/json"} if raw is None else {}
    h.update(headers or {})
    req = urllib.request.Request(API + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode()[:500]}


def main(folder, team, name):
    root = pathlib.Path(folder)
    files = []
    for f in sorted(p for p in root.rglob("*") if p.is_file()):
        b = f.read_bytes(); sha = hashlib.sha1(b).hexdigest()
        r = call("POST", f"/v2/files?teamId={team}", raw=b,
                 headers={"Content-Type": "application/octet-stream", "x-vercel-digest": sha, "Content-Length": str(len(b))})
        if r.get("error"): sys.exit(f"upload {f}: {r}")
        files.append({"file": str(f.relative_to(root)), "sha": sha, "size": len(b)})
    body = {"name": name, "files": files, "projectSettings": {"framework": None, "buildCommand": None,
            "outputDirectory": None, "installCommand": None}}
    r = call("POST", f"/v13/deployments?teamId={team}&skipAutoDetectionConfirmation=1", body)
    print(json.dumps({k: r.get(k) for k in ("id", "url", "readyState", "target", "projectId", "error", "body")}, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:4])
