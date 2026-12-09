#!/usr/bin/env python3
"""Puts "The Cold Ischemia Foundation Podcast on Spotify" link on every page of the site.

- Every page: a band just above the site footer (or before </body> on pages with no footer).
- Homepage: a larger band right under the hero, in addition to the footer band.
Each insert sits between <!--CIFPOD--> and <!--/CIFPOD--> markers, so running this again replaces it.
Styles live in cif-podcast.css. To change the link or wording, edit below and run:
    python3 _tools/build-podcast-link.py
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://open.spotify.com/show/4t4P9DzZHL4RcZrm9hnmkS"
SKIP = {"kidney-clock.html", "404.html", "cif-commercial.html", "cif-commercial-source.html", "cif-trailer.html", "cif-intro.html"}
MARK = re.compile(r"<!--CIFPOD-->.*?<!--/CIFPOD-->\n?", re.S)


def band(hero=False):
    sub = '<p class="cifpod-sub">Candid conversations about what really happens behind the scenes, and what you can do about it.</p>' if hero else ""
    return ('<!--CIFPOD--><link rel="stylesheet" href="cif-podcast.css">'
            f'<div class="cifpod-band{" cifpod-band--hero" if hero else ""}"><a class="cifpod" href="{URL}" target="_blank" rel="noopener" '
            'aria-label="The Cold Ischemia Foundation Podcast on Spotify (opens in a new tab)">'
            '<span class="cifpod-k"><i class="cifpod-eq" aria-hidden="true"><b></b><b></b><b></b><b></b><b></b></i>Now streaming</span>'
            '<span class="cifpod-t">The Cold Ischemia Foundation <em>Podcast</em></span>'
            '<span class="cifpod-s">on Spotify <span class="cifpod-ar" aria-hidden="true">&rarr;</span></span></a>'
            f'{sub}</div><!--/CIFPOD-->\n')


def main():
    done = []
    for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        name = os.path.basename(path)
        if name in SKIP:
            continue
        s = MARK.sub("", open(path, encoding="utf-8").read())
        i = s.rfind("<footer")
        if i < 0:
            i = s.rfind("</body>")
        if i < 0:
            continue
        s = s[:i] + band() + s[i:]
        if name == "index.html":
            j = s.find('<section class="platform"')
            if j > 0:
                s = s[:j] + band(hero=True) + s[j:]
        open(path, "w", encoding="utf-8").write(s)
        done.append(name)
    print(f"podcast link on {len(done)} pages")


if __name__ == "__main__":
    main()
