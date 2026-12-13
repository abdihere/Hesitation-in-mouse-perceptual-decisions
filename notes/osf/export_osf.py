"""Write the study pages as OSF wiki pages.

    python notes/osf/export_osf.py [--repo OWNER/NAME] [--branch main] [--out osf_export]

The pages in notes/osf/ link figures and other pages by relative paths, which GitHub renders but an
OSF wiki cannot follow. This script writes a copy of every page in which
  - figures point to the file on GitHub (raw.githubusercontent.com), and
  - links to pages and other files point to the file's page on GitHub,
so the copies can be pasted into the OSF wiki as they are. The repository must be public for the
figures to load. Every relative link is checked; the script stops if one points to a missing file.

Output:
  osf_export/project/Home.md            -> wiki of the OSF project
  osf_export/phase1/Home.md             -> wiki home of the OSF component "Phase 1 · Behaviour"
  osf_export/phase1/<NN> <title>.md     -> other wiki pages of that component (one per page)
"""
import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir, os.pardir))
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")


def page_name(path):
    """OSF page name: 'Home' for the overview, else '<NN> <first heading>'."""
    stem = os.path.splitext(os.path.basename(path))[0]
    if stem in ("00_home", "00_overview"):
        return "Home"
    with open(path, encoding="utf-8") as f:
        title = next((line[2:].strip() for line in f if line.startswith("# ")), stem)
    title = title.replace(":", " -").replace("/", "-")
    return f"{stem.split('_')[0]} {title}"


def convert(path, repo, branch, missing):
    base = os.path.dirname(path)
    with open(path, encoding="utf-8") as f:
        text = f.read()

    def repl(m):
        bang, label, target = m.groups()
        if re.match(r"^[a-z]+://|^mailto:|^#", target):
            return m.group(0)
        target, _, anchor = target.partition("#")
        rel = os.path.relpath(os.path.normpath(os.path.join(base, target)), ROOT).replace(os.sep, "/")
        if not os.path.exists(os.path.join(ROOT, rel)):
            missing.append(f"{os.path.relpath(path, ROOT)}: {target}")
        if bang:
            url = f"https://raw.githubusercontent.com/{repo}/{branch}/{rel}"
        else:
            url = f"https://github.com/{repo}/blob/{branch}/{rel}" + (f"#{anchor}" if anchor else "")
        return f"{bang}[{label}]({url})"

    return LINK.sub(repl, text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default="abdihere/Hesitation-in-mouse-perceptual-decisions")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--out", default=os.path.join(ROOT, "osf_export"))
    args = ap.parse_args()

    notes = os.path.join(ROOT, "notes", "osf")
    groups = {"project": [os.path.join(notes, "00_home.md")]}
    for d in sorted(os.listdir(notes)):
        if os.path.isdir(os.path.join(notes, d)) and d.startswith("phase"):
            groups[d] = sorted(os.path.join(notes, d, f) for f in os.listdir(os.path.join(notes, d))
                               if f.endswith(".md"))

    missing, written = [], []
    for group, pages in groups.items():
        out_dir = os.path.join(args.out, group)
        os.makedirs(out_dir, exist_ok=True)
        for p in pages:
            name = page_name(p)
            with open(os.path.join(out_dir, f"{name}.md"), "w", encoding="utf-8") as f:
                f.write(convert(p, args.repo, args.branch, missing))
            written.append((group, name, os.path.relpath(p, ROOT)))
    if missing:
        sys.exit("links to missing files:\n  " + "\n  ".join(missing))
    with open(os.path.join(args.out, "pages.txt"), "w", encoding="utf-8") as f:
        for group, name, src in written:
            f.write(f"{group}\t{name}\t{src}\n")
    for group, name, src in written:
        print(f"{group:8s} {name:55s} <- {src}")
    print(f"\nwrote {len(written)} pages to {os.path.relpath(args.out, os.getcwd())}/")


if __name__ == "__main__":
    main()
