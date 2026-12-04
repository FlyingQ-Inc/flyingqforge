# Flying Q Forge

Public site source for https://flyingqforge.com/. The existing GitHub portfolio
in FlyingQ-Inc/SIP_Project remains independent. Its app-first layout and public
project links informed these pages; the Western identity comes from the approved
winged Q. SiteTrac and Ghost Route keep their own names and open in new tabs.

Edit the page templates in `source/build.py`, run `python3 source/build.py`, and
commit the regenerated `docs/`. GitHub Pages publishes `main` → `/docs`.
For a local preview: `python3 -m http.server 8765 --directory docs`.

For DNS and launch details, see [DEPLOYMENT.md](DEPLOYMENT.md).
