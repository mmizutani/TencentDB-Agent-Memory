#!/usr/bin/env python3
"""
seed.py — Reproduce the Memory Hub "developer-01" showcase dataset on any
local TencentDB Agent Memory instance, without clicking through the Panel UI.

What it registers (all idempotent — safe to re-run):
  - 1 team (developer-01)
  - 12 software-delivery agents (role prompt + rules prompt)
  - 15 skills (full SKILL.md, owned by their agents, shared to the team)
  - 1 wiki (team-docs-01) with 7 engineering-handbook docs + LLM ingest
  - 2 CodeGraphs (TencentDB-Agent-Memory, nanoGPT) — async clone & index
  - Asset allocations (wiki / codegraph → agents)

Usage:
  python3 seed.py                                   # defaults, reads admin key
  python3 seed.py --team-name demo-team             # seed into another team
  python3 seed.py --skip-ingest --skip-codegraph    # fast structural pass
  python3 seed.py --dry-run                         # report only

Admin key resolution order:
  1. --admin-key / TDAI_ADMIN_KEY env
  2. ../global-images/.admin-key (created by start-all.sh on first boot)

Requires only Python 3 stdlib. The Panel (default http://localhost:8125)
and its backing services must be running (deploy/global-images/start-all.sh).
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


class Panel:
    def __init__(self, base_url, service_id, user_key):
        self.base = base_url.rstrip("/")
        self.headers = {
            "Content-Type": "application/json",
            "X-Tdai-Service-Id": service_id,
            "X-Tdai-User-Key": user_key,
        }

    def post(self, path, body):
        req = urllib.request.Request(
            self.base + path, data=json.dumps(body).encode(),
            headers=self.headers, method="POST")
        try:
            with urllib.request.urlopen(req) as r:
                env = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            try:
                env = json.loads(e.read().decode())
            except Exception:
                raise RuntimeError(f"{path}: HTTP {e.code}")
        if env.get("code") != 0:
            raise RuntimeError(f"{path}: code={env.get('code')} {env.get('message')}")
        return env.get("data")


def sanitize_skill_content(raw):
    """Drop instance-specific frontmatter fields (owner ids, timestamps, version)
    so the same SKILL.md can be re-created on another machine's instance."""
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        return raw
    fm_raw, body = m.group(1), m.group(2)
    keep = {}
    for line in fm_raw.splitlines():
        kv = re.match(r"^(name|description|category):\s*(.*)$", line)
        if kv:
            keep[kv.group(1)] = kv.group(2)
    fm = "\n".join(f"{k}: {v}" for k, v in keep.items())
    return f"---\n{fm}\n---\n{body}"


def skill_name_of(raw):
    m = re.search(r"^name:\s*(\S+)", raw, re.M)
    if not m:
        raise RuntimeError("skill file missing 'name:' in frontmatter")
    return m.group(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--panel-url", default="http://localhost:8125")
    ap.add_argument("--service-id", default="default")
    ap.add_argument("--admin-key", default=os.environ.get("TDAI_ADMIN_KEY", ""))
    ap.add_argument("--team-name", default="")
    ap.add_argument("--skip-ingest", action="store_true",
                    help="upload wiki sources but skip the LLM ingest trigger")
    ap.add_argument("--force-ingest", action="store_true",
                    help="re-trigger wiki ingest even when the wiki already exists")
    ap.add_argument("--skip-codegraph", action="store_true",
                    help="skip CodeGraph registration (avoids long clone+index)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    key = args.admin_key
    if not key:
        default_key_file = os.path.join(HERE, "..", "global-images", ".admin-key")
        if os.path.exists(default_key_file):
            key = open(default_key_file).read().strip()
    if not key:
        sys.exit("error: no admin key. Pass --admin-key, set TDAI_ADMIN_KEY, "
                 "or run deploy/global-images/start-all.sh first.")

    panel = Panel(args.panel_url, args.service_id, key)
    manifest = json.load(open(os.path.join(DATA, "seed-manifest.json")))
    agents_def = json.load(open(os.path.join(DATA, "agents.json")))
    team_name = args.team_name or manifest["team"]["name"]

    created, skipped = [], []

    def note(kind, name, is_new):
        (created if is_new else skipped).append(f"{kind}: {name}")

    # ── 0. auth: resolve current user ─────────────────────────────────
    me = panel.post("/api/v1/meta/auth/verify", {"user_key": key})
    if not me.get("valid"):
        sys.exit("error: admin key failed auth/verify")
    user_id = me["user"]["user_id"]
    print(f"[ok] authenticated as {me['user'].get('username', user_id)}")

    # ── 1. team ───────────────────────────────────────────────────────
    teams = panel.post("/api/v1/meta/team/list",
                       {"user_key": key, "limit": 100}).get("items", [])
    team = next((t for t in teams if t["name"] == team_name), None)
    if team:
        note("team", team_name, False)
    elif args.dry_run:
        note("team", team_name, True)
        team = {"team_id": f"(dry-run:{team_name})"}
    else:
        team = panel.post("/api/v1/meta/team/create", {
            "name": team_name, "owner_user_id": user_id,
            "description": manifest["team"].get("description", "")})
        note("team", team_name, True)
    team_id = team["team_id"]
    print(f"[ok] team {team_name} ({team_id})")

    # ── 2. agents ─────────────────────────────────────────────────────
    existing = panel.post("/api/v1/meta/agent/list",
                          {"team_id": team_id, "limit": 100}).get("items", [])
    by_name = {a["name"]: a for a in existing}
    agent_ids = {}
    for a in agents_def:
        role = a.get("role_prompt", "")
        rules = a.get("rules_prompt", "")
        prompt = "\n\n".join(p for p in (role, rules) if p)
        ui = {"role_prompt": role, "rules_prompt": rules}
        if a.get("icon"):
            ui["icon"] = a["icon"]
        if a.get("accent"):
            ui["accent"] = a["accent"]
        if a["name"] in by_name:
            agent_ids[a["name"]] = by_name[a["name"]]["agent_id"]
            note("agent", a["name"], False)
            continue
        if args.dry_run:
            note("agent", a["name"], True)
            agent_ids[a["name"]] = f"(dry-run:{a['name']})"
            continue
        created_agent = panel.post("/api/v1/meta/agent/create", {
            "team_id": team_id, "owner_user_id": user_id,
            "name": a["name"], "description": a.get("description", ""),
            "prompt": prompt, "visibility": "team"})
        panel.post("/api/v1/meta/agent/update", {
            "agent_id": created_agent["agent_id"],
            "metadata_json": json.dumps({"ui": ui}, ensure_ascii=False)})
        agent_ids[a["name"]] = created_agent["agent_id"]
        note("agent", a["name"], True)
    print(f"[ok] agents resolved: {len(agent_ids)}")

    # ── 3. skills ─────────────────────────────────────────────────────
    for s in manifest["skills"]:
        raw = open(os.path.join(DATA, "skills", s["file"])).read()
        name = skill_name_of(raw)
        owner = agent_ids[s["owner_agent"]]
        if args.dry_run:
            note("skill", name, True)
            continue
        lst = panel.post("/api/v1/skill/list", {
            "team_id": team_id, "agent_id": owner,
            "filters": {"owner_agent_id": owner}}).get("items", [])
        if any(i["name"] == name for i in lst):
            note("skill", name, False)
            continue
        d = panel.post("/api/v1/skill/create", {
            "team_id": team_id, "agent_id": owner,
            "name": name, "content": sanitize_skill_content(raw)})
        # share to team library (asset visibility; asset_id === skill_id)
        panel.post("/api/v1/meta/asset/update",
                   {"asset_id": d["skill_id"], "visibility": "team"})
        note("skill", name, True)
    print("[ok] skills synced")

    # ── 4. wiki ───────────────────────────────────────────────────────
    wiki_name = manifest["wiki"]["name"]
    wikis = panel.post("/api/v1/knowledge/wiki/list", {"team_id": team_id})
    wiki_items = wikis.get("items", wikis if isinstance(wikis, list) else [])
    wiki = next((w for w in wiki_items if w.get("name") == wiki_name), None)
    wiki_is_new = wiki is None
    if wiki:
        note("wiki", wiki_name, False)
    elif args.dry_run:
        note("wiki", wiki_name, True)
        wiki = {"wiki_id": f"(dry-run:{wiki_name})"}
    else:
        wiki = panel.post("/api/v1/knowledge/wiki/create",
                          {"team_id": team_id, "name": wiki_name})
        note("wiki", wiki_name, True)
    wiki_id = wiki["wiki_id"]
    print(f"[ok] wiki {wiki_name} ({wiki_id})")

    if not args.dry_run:
        files = []
        for fn in sorted(os.listdir(os.path.join(DATA, "wiki"))):
            if fn.endswith(".md"):
                files.append({"filename": fn,
                              "content": open(os.path.join(DATA, "wiki", fn)).read()})
        panel.post("/api/v1/knowledge/wiki/raw/write",
                   {"team_id": team_id, "wiki_id": wiki_id, "files": files})
        print(f"[ok] wiki sources uploaded: {len(files)} files")
        if args.skip_ingest or (not wiki_is_new and not args.force_ingest):
            print("[--] ingest skipped (existing wiki; use --force-ingest to re-ingest)")
        else:
            panel.post("/api/v1/knowledge/wiki/ingest",
                       {"team_id": team_id, "wiki_id": wiki_id})
            print("[ok] wiki ingest triggered (async; pages build in minutes)")

    # ── 5. codegraphs ─────────────────────────────────────────────────
    cg_ids = {}
    if not args.skip_codegraph:
        cgs = panel.post("/api/v1/knowledge/code-graph/list",
                         {"team_id": team_id}).get("items", [])
        for c in manifest["codegraphs"]:
            found = next((x for x in cgs
                          if x.get("repo_url") == c["repo_url"]
                          and x.get("branch") == c["branch"]), None)
            if found:
                cg_ids[c["repo_url"]] = found["code_graph_id"]
                note("codegraph", c["repo_url"], False)
            elif args.dry_run:
                note("codegraph", c["repo_url"], True)
            else:
                d = panel.post("/api/v1/knowledge/code-graph/create", {
                    "team_id": team_id, "repo_url": c["repo_url"],
                    "branch": c["branch"]})
                cg_ids[c["repo_url"]] = d["code_graph_id"]
                note("codegraph", c["repo_url"], True)
        print("[ok] codegraphs synced (indexing runs async)")
    else:
        print("[--] codegraphs skipped (--skip-codegraph)")

    # ── 6. allocations ────────────────────────────────────────────────
    if not args.dry_run:
        pairs = [(wiki_id, n) for n in manifest["wiki"]["allocate_to"]]
        for c in manifest["codegraphs"]:
            if c["repo_url"] in cg_ids:
                pairs += [(cg_ids[c["repo_url"]], n) for n in c["allocate_to"]]
        ok_alloc = dup_alloc = 0
        for knowledge_id, agent_name in pairs:
            if agent_name not in agent_ids:
                continue
            try:
                panel.post("/api/v1/knowledge/allocate", {
                    "team_id": team_id, "knowledge_id": knowledge_id,
                    "agent_id": agent_ids[agent_name]})
                ok_alloc += 1
            except RuntimeError as e:
                if "already" in str(e).lower() or "409" in str(e):
                    dup_alloc += 1
                else:
                    print(f"[warn] allocate {agent_name}: {e}")
        print(f"[ok] allocations: {ok_alloc} set, {dup_alloc} already present")

    # ── summary ───────────────────────────────────────────────────────
    print("\n═══ seed summary ═══")
    print(f"  created/skipped: {len(created)}/{len(skipped)}")
    for line in created:
        print(f"    + {line}")
    if args.dry_run:
        print("  (dry run — nothing was written)")
    print("\nOpen the Panel and switch team context to see the result.")
    print("Wiki pages and CodeGraph indexes build asynchronously (minutes).")


if __name__ == "__main__":
    main()
