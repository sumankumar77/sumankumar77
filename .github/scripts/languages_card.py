"""Draw a "Most Used Languages" card from a user's public repositories.

Usage: python languages_card.py USERNAME OUTPUT.svg
Uses only the standard library. GH_TOKEN is optional and raises the API limit.
"""

import json
import os
import sys
import urllib.request
from collections import Counter
from html import escape

# Forks are always left out. Add other repositories that are not your own code.
EXCLUDED_REPOS = {"debian-code"}
MAX_LANGUAGES = 6

# Colours used by GitHub. Any other language is drawn in grey.
COLOURS = {
    "C": "#555555",
    "C++": "#f34b7d",
    "CSS": "#663399",
    "Dockerfile": "#384d54",
    "Go": "#00ADD8",
    "HTML": "#e34c26",
    "Java": "#b07219",
    "JavaScript": "#f1e05a",
    "Jupyter Notebook": "#DA5B0B",
    "Makefile": "#427819",
    "Pug": "#a86454",
    "Python": "#3572A5",
    "R": "#198CE7",
    "Shell": "#89e051",
    "TypeScript": "#3178c6",
}
DEFAULT_COLOUR = "#8b949e"

WIDTH, HEIGHT, MARGIN = 350, 195, 25
FONT = "'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif"


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-cards"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    request = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def count_languages(user):
    """Add up the bytes of each language over the user's own public repositories."""
    totals = Counter()
    page = 1
    while True:
        repos = get(f"/users/{user}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            if repo["private"] or repo["fork"] or repo["name"] in EXCLUDED_REPOS:
                continue
            totals.update(get(f"/repos/{repo['full_name']}/languages"))
        if len(repos) < 100:
            return totals
        page += 1


def draw(totals):
    """Return the card as SVG text. Shares are of the languages shown."""
    top = totals.most_common(MAX_LANGUAGES)
    whole = sum(size for _, size in top)
    if whole == 0:
        raise SystemExit("No languages found, so no card was drawn.")

    bar_width = WIDTH - 2 * MARGIN
    bars, labels = [], []
    x = float(MARGIN)
    for index, (name, size) in enumerate(top):
        colour = COLOURS.get(name, DEFAULT_COLOUR)
        share = size / whole
        bars.append(
            f'<rect x="{x:.2f}" y="65" width="{share * bar_width:.2f}" height="10" fill="{colour}"/>'
        )
        x += share * bar_width
        left = MARGIN + (index % 2) * 155
        top_edge = 108 + (index // 2) * 28
        labels.append(
            f'<circle cx="{left + 5}" cy="{top_edge - 4}" r="5" fill="{colour}"/>'
            f'<text x="{left + 17}" y="{top_edge}" font-size="12" fill="#cbd5e1">'
            f"{escape(name)} {share:.1%}</text>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Most used languages">
<rect width="{WIDTH}" height="{HEIGHT}" rx="4.5" fill="#0d1117"/>
<clipPath id="bar"><rect x="{MARGIN}" y="65" width="{bar_width}" height="10" rx="5"/></clipPath>
<g font-family="{FONT}">
<text x="{MARGIN}" y="42" font-size="18" font-weight="600" fill="#60A5FA">Most Used Languages</text>
<g clip-path="url(#bar)">
{chr(10).join(bars)}
</g>
{chr(10).join(labels)}
</g>
</svg>
"""


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    card = draw(count_languages(sys.argv[1]))
    with open(sys.argv[2], "w", encoding="utf-8") as file:
        file.write(card)
