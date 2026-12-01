# tuannguyen.de

Personal speaker page of Tuan Nguyen. Plain static HTML/CSS, no build step, no external requests.

- `build.py` generates `index.html` (English) and `de/index.html` (German) from one template: edit texts there, run `python3 build.py`, commit both outputs
- `impressum.html`, `datenschutz.html` are hand-written
- `assets/logos/` client logos from Wikimedia Commons (used as references in testimonials)
- `assets/press/` high-resolution photos for organisers
- Hosted on GitHub Pages (`CNAME` = tuannguyen.de), DNS at Hostinger

Preview locally: `python3 -m http.server 8765` → http://localhost:8765
