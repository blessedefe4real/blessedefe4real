"""Refresh the open-source section of README.md from GitHub's public search API.

Run daily by .github/workflows/update-readme.yml, or by hand: python scripts/update_readme.py
Counts only public, merged pull requests to repositories owned by other people.
"""
import collections, datetime, json, os, pathlib, re, sys, urllib.request

USER = "blessedefe4real"
SKIP_OWNERS = {USER.lower(), "kingswithkings"}
ROOT = pathlib.Path(__file__).resolve().parents[1]
ABOUT = {
    "acados/acados": "Fast solvers for optimal control",
    "RobotLocomotion/drake": "Robot dynamics and model-based design",
    "ros-navigation/navigation2": "The ROS 2 navigation stack",
    "eclipse-sumo/sumo": "Traffic simulation",
    "ArduPilot/ardupilot": "Autopilot for drones, rovers and boats",
    "Farama-Foundation/Gymnasium": "Reinforcement learning environments",
    "Farama-Foundation/HighwayEnv": "Driving environments for reinforcement learning",
    "unit8co/darts": "Time-series forecasting",
    "isaac-sim/IsaacLab": "Robot learning on NVIDIA Isaac Sim",
    "open-edge-platform/anomalib": "Visual anomaly detection",
    "acados/qpOASES": "Quadratic programming solver",
    "google-deepmind/mujoco": "Physics simulation",
    "ray-project/ray": "Distributed computing for AI",
    "AtsushiSakai/PythonRobotics": "Robotics algorithms in Python",
    "do-mpc/do-mpc": "Model predictive control in Python",
}


def fetch():
    items, page = [], 1
    while True:
        url = f"https://api.github.com/search/issues?q=author:{USER}+type:pr+is:public+is:merged&per_page=100&page={page}"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        batch = json.load(urllib.request.urlopen(req, timeout=30))
        if batch.get("incomplete_results"):
            sys.exit("GitHub returned incomplete results; leaving the page unchanged.")
        items += batch["items"]
        if len(batch["items"]) < 100:
            return items
        page += 1


def day(d):
    return f"{d.day} {d:%b %Y}"


def chart(dates):
    """Columns: merged pull requests per week, Monday to Sunday. Shows at most the last 26 weeks."""
    monday = lambda d: d - datetime.timedelta(days=d.weekday())
    per = collections.Counter(monday(d) for d in dates)
    last = max(per)
    weeks = [w for w in (last - datetime.timedelta(weeks=k) for k in range(25, -1, -1)) if w >= min(per)]
    font = (ROOT / "assets/font.b64").read_text()
    top, step = max(per.values()), 1080 / len(weeks)
    bar = min(step * 0.62, 90)
    every = max(1, -(-len(weeks) // 9))
    out = []
    for i, w in enumerate(weeks):
        n, x = per[w], 60 + step * (i + 0.5)
        h = 170 * n / top
        out.append(f'<rect x="{x - bar / 2:.1f}" y="{262 - h:.1f}" width="{bar:.1f}" height="{h:.1f}" rx="3" fill="#ffcb05"/>')
        if n:
            out.append(f'<text x="{x:.1f}" y="{252 - h:.1f}" font-weight="750">{n}</text>')
        if i % every == 0:
            out.append(f'<text x="{x:.1f}" y="292">{w.day} {w:%b}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" role="img" aria-label="Merged pull requests per week">'
            f'<style>@font-face{{font-family:O;src:url(data:font/woff2;base64,{font}) format("woff2");font-weight:100 900}}'
            'text{font:500 22px O,"Segoe UI",Arial,sans-serif;fill:#fff;text-anchor:middle}</style>'
            '<rect width="1200" height="320" rx="14" fill="#005ea8"/>'
            '<text x="60" y="46" style="text-anchor:start;font-size:26px;font-weight:750">Merged pull requests per week</text>'
            + "".join(out) + '<rect x="60" y="262" width="1080" height="2" fill="#fff"/></svg>\n')


def main():
    items = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else fetch()
    merged = {}
    for i in items:
        repo = i["repository_url"].split("/repos/")[1]
        when = i["pull_request"].get("merged_at")
        if when and repo.split("/")[0].lower() not in SKIP_OWNERS:
            merged[i["html_url"]] = (repo, datetime.date.fromisoformat(when[:10]))
    if not merged:
        sys.exit("No merged pull requests found; leaving the page unchanged.")
    count = collections.Counter(repo for repo, _ in merged.values())
    dates = [d for _, d in merged.values()]
    lines = [f"**{len(merged)} pull requests merged into {len(count)} projects** maintained by other people, "
             f"since {min(dates):%B %Y}. Each number links to the public reviews.", "",
             '<img src="assets/merged.svg" width="100%" alt="Column chart of merged pull requests per week">', "",
             "| Project | What it is | Merged |", "|---|---|---:|"]
    for repo, n in sorted(count.items(), key=lambda t: (-t[1], t[0].lower())):
        link = f"https://github.com/{repo}/pulls?q=is%3Apr+is%3Amerged+author%3A{USER}"
        lines.append(f"| [{repo}](https://github.com/{repo}) | {ABOUT.get(repo, '')} | [{n}]({link}) |")
    lines += ["", f"<sub>Checked daily against the GitHub API. Latest merge: {day(max(dates))}.</sub>"]
    page = ROOT / "README.md"
    text, n = re.subn(r"(<!-- PRS:START -->).*?(<!-- PRS:END -->)", lambda m: m[1] + "\n" + "\n".join(lines) + "\n" + m[2],
                      page.read_text(encoding="utf-8"), flags=re.S)
    assert n == 1, "markers not found"
    page.write_text(text, encoding="utf-8")
    (ROOT / "assets/merged.svg").write_text(chart(dates), encoding="utf-8")
    print(f"{len(merged)} merged in {len(count)} projects")


if __name__ == "__main__":
    main()
