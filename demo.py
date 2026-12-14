"""Offline replay of two fixed VRRP priorities. No network I/O or device control."""
from pathlib import Path
import json
import html
import argparse
from dataclasses import dataclass

@dataclass(frozen=True)
class Route:
    owner: str
    target: str
    result: str


def route(port, primary, backup, target_up=True, penalty=60):
    """Evaluate a converged election with both VRRP peers present."""
    if type(port) is not int or port not in range(2201, 2205):
        raise ValueError("Unknown ingress")
    if not all(type(x) is bool for x in (primary, backup, target_up)):
        raise ValueError("Expected explicit health flags")
    a = 150 if primary else 150 - penalty
    b = 100 if backup else 100 - penalty
    if a == b:
        raise ValueError("Tie outside model")
    owner, listener = ("A", primary) if a > b else ("B", backup)
    result = "refused" if not listener else ("connected" if target_up else "target down")
    return Route(owner, f"node-{port - 2200}:22", result)


def render(config):
    rows = []
    for label, *health in config["events"]:
        r = route(config["port"], *health)
        cells = (label, "Primary" if r.owner == "A" else "Backup", r.target, r.result)
        rows.append("<tr>" + "".join(f"<td>{html.escape(v)}</td>" for v in cells) + "</tr>")
    return """<!doctype html><meta charset="utf-8"><title>Pi-Core | Ingress replay</title>
<style>body{margin:6% auto;width:82%;background:#101e32;color:#edf5ff;font:20px system-ui}
h1{font: bold 48px Georgia}p,th{color:#77e0d1}table{width:100%;border-collapse:collapse}
th,td{padding:18px;text-align:left;border-bottom:1px solid #446076}
td:last-child{color:#ffd378}small{display:block;margin-top:32px}</style>
<p>PI-CORE &nbsp; / &nbsp; SYNTHETIC EXPERIMENT</p><h1>One port, one destination</h1>
<table><thead><tr><th>Event</th><th>Virtual address owner</th><th>Fixed target</th><th>New connection</th>
</tr></thead><tbody>""" + "".join(rows) + """</tbody></table>
<small>After convergence &middot; Primary priority 150, backup priority 100 &middot; failed listener penalty 60</small>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fixture", nargs="?", type=Path, default=Path(__file__).parent/"examples/window.json")
    args = parser.parse_args()
    report = render(json.loads(args.fixture.read_text(encoding="utf8")))
    Path("replay.html").write_text(report, encoding="utf8")
    print("Open replay.html locally")
