"""Build a checked countdown from a pair of OpenVGD snapshots. Python 3.10+."""
import argparse
import csv
import json
import re
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

SITE = "https://www.openvideogamedata.com"


def load(kind, slug, folder):
    if folder:
        raw = (folder / f"{kind}.json").read_bytes()
    else:
        url = f"{SITE}/lists/{kind}/{slug}.json"
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / f"{kind}.json"
            subprocess.run(["curl", "-fsSL", "--max-time", "45", "--retry", "6",
                            "--retry-all-errors", "--retry-delay", "1", "-o", target, url], check=True)
            raw = target.read_bytes()
    doc = json.loads(raw)
    if doc["slug"] != slug:
        raise ValueError(f"Wrong list in {kind}.json")
    return doc


def prepare(final, critic, count):
    data = final["data"]
    ranking = data["topWinnersByCritics"]
    lists = critic["data"]
    n = len(lists)
    if not 1 <= count <= len(ranking):
        raise ValueError(f"Choose between 1 and {len(ranking)} games")
    if not n or n != critic["totalItems"] or len({s["id"] for s in lists}) != n:
        raise ValueError("Missing or duplicate critic lists")
    urls = [s["sourceListUrl"] for s in lists]
    if Counter(urls) != Counter(s["sourceUrl"] for s in data["sources"]):
        raise ValueError("Source URLs differ across snapshots. Review before rendering.")
    sources = []
    votes = {}
    for i, source in enumerate(lists, 1):
        if source["byUser"]:
            raise ValueError("Unexpected user list")
        sources.append({"index": i, "name": source["source"]["name"], "url": source["sourceListUrl"]})
        for item in source["items"]:
            ballot = votes.setdefault(item["gameId"], {})
            if i in ballot:
                raise ValueError(f"Duplicate game in list {i}")
            ballot[i] = item

    if len({g["gameId"] for g in ranking}) != len(ranking):
        raise ValueError("Duplicate ranked games")
    ties = Counter(g["score"] for g in ranking)
    games = []
    for rank, g in enumerate(ranking[:count], 1):
        ballot = votes.get(g["gameId"], {})
        hits = len(ballot)
        pct = g["porcentageOfCitations"]
        if (not hits or hits != g["citations"] or abs(pct - 100 * hits / n) > 0.500001
                or sum(v["score"] for v in ballot.values()) != g["score"]):
            raise ValueError(f"Inconsistent votes for {g['gameTitle']}. Check both snapshots.")
        games.append(dict(rank=rank, id=g["gameId"], title=g["gameTitle"],
                          year=g["releaseYear"], cover=g["coverImageUrl"],
                          citations=hits, presence=pct, source_indices=sorted(ballot),
                          first_places=sum(v["position"] == 1 for v in ballot.values()),
                          tied=ties[g["score"]] > 1, spoken_title=g["gameTitle"],
                          fact="", fact_url="", footage_url="", player="", permission=""))
    return dict(url=f"{SITE}/#/list/{final['slug']}", title=data["finalGameList"]["title"],
                synced_at=final["syncedAt"], source_count=n, sources=sources, games=games[::-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("list", help="OpenVGD list URL or slug")
    parser.add_argument("output", type=Path, help="New episode folder")
    parser.add_argument("--input", type=Path, help="Offline folder with final.json and critic.json")
    parser.add_argument("--top", type=int, default=15)
    args = parser.parse_args()
    slug = args.list.rstrip("/").split("/")[-1]
    if not re.fullmatch("[a-z0-9-]+", slug):
        parser.error("Invalid slug")
    docs = {k: load(k, slug, args.input) for k in ("final", "critic")}
    plan = prepare(**docs, count=args.top)
    args.output.mkdir(parents=True, exist_ok=False)
    for name, doc in {**docs, "episode": plan}.items():
        (args.output / f"{name}.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (args.output / "audit.csv").open("w", newline="", encoding="utf-8-sig") as file:
        fields = ["rank", "title", "year", "citations", "presence", "first_places", "tied"]
        writer = csv.writer(file)
        writer.writerow(fields + [s["name"] for s in plan["sources"]])
        for game in plan["games"]:
            writer.writerow([game[k] for k in fields] +
                            [int(s["index"] in game["source_indices"]) for s in plan["sources"]])
    print(f"{len(plan['games'])} games, {plan['source_count']} critic lists in {args.output}")


if __name__ == "__main__":
    main()
