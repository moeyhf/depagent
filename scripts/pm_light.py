import json, os, re, urllib.request, urllib.error
J = os.path.expanduser('~/projects/testbed-runs/npm-base-20261203/js_npm49.jsonl')
def get(url, H=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=H or {}), timeout=60) as f: return f.read()
    except urllib.error.HTTPError: return None
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
op = urllib.request.build_opener(NoRedir)
def blob(url, H):
    try: return op.open(urllib.request.Request(url, headers=H), timeout=60).read()
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 307, 308): return get(e.headers['Location'])
        raise
NPM = {n['version'].lstrip('v'): n.get('npm', '') for n in json.loads(get('https://nodejs.org/dist/index.json'))}
ACC = ",".join(["application/vnd.docker.distribution.manifest.v2+json", "application/vnd.oci.image.manifest.v1+json",
                "application/vnd.docker.distribution.manifest.list.v2+json", "application/vnd.oci.image.index.v1+json"])
def cfg(img):
    name, _, tag = img.partition(':'); tag = tag or 'latest'
    tok = json.loads(get(f"https://auth.docker.io/token?service=registry.docker.io&scope=repository:{name}:pull"))['token']
    H = {'Authorization': 'Bearer ' + tok, 'Accept': ACC}
    m = json.loads(get(f"https://registry-1.docker.io/v2/{name}/manifests/{tag}", H))
    if 'manifests' in m:
        d = [x for x in m['manifests'] if x.get('platform', {}).get('architecture') == 'amd64'][0]['digest']
        m = json.loads(get(f"https://registry-1.docker.io/v2/{name}/manifests/{d}", H))
    return json.loads(blob(f"https://registry-1.docker.io/v2/{name}/blobs/{m['config']['digest']}", H))
HIST = re.compile(r"npm@|corepack|pnpm|yarn", re.I)
CFGW = re.compile(r"ignore-scripts|allow-scripts|allowScripts|onlyBuiltDependencies|neverBuiltDependencies|ignoredBuiltDependencies|dangerouslyAllowAllBuilds|enableScripts")
out = open(os.path.expanduser('~/pm_light.tsv'), 'w')
out.write("task\tnode\tbundled_npm\tyarn_env\tpackageManager\tscript_cfg\thistory_hits\n")
for r in map(json.loads, open(J)):
    tid = r.get('instance_id'); row = [tid]
    try:
        c = cfg(r['docker_image']); env = dict(e.split('=', 1) for e in c.get('config', {}).get('Env', []))
        nv = env.get('NODE_VERSION', ''); row += [nv, NPM.get(nv.lstrip('v'), '?'), env.get('YARN_VERSION', '')]
        hist = [h.get('created_by', '') for h in c.get('history', []) if HIST.search(h.get('created_by', ''))]
    except Exception as e:
        row += ['IMG_ERR:' + type(e).__name__, '', '']; hist = []
    raw = f"https://raw.githubusercontent.com/{r.get('repo')}/{r.get('base_commit')}/"
    pj = get(raw + 'package.json'); pm = ''
    hits = []
    if pj:
        try: pm = json.loads(pj).get('packageManager', '')
        except Exception: pm = 'PJ_PARSE_ERR'
        if CFGW.search(pj.decode('utf8', 'ignore')): hits.append('package.json')
    else: pm = 'NO_PACKAGE_JSON'
    for f in ['.npmrc', 'pnpm-workspace.yaml', '.yarnrc.yml']:
        b = get(raw + f)
        if b and CFGW.search(b.decode('utf8', 'ignore')): hits.append(f)
    row += [pm, ",".join(hits), " | ".join(h[:120].replace('\t', ' ') for h in hist[:3])]
    out.write("\t".join(row) + "\n"); print(tid, flush=True)
out.close()
