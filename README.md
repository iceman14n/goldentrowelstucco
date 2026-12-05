# goldentrowelstucco.com

Static site for Golden Trowel Stucco Ltd. (Calgary). Built by eXplode Marketing.

- The repository root **is** the deployable site: HTML pages in folders, `css/`, `js/`, `img/`, `video/`, `.htaccess`, `sitemap.xml`, `robots.txt`.
- Hosting: GoDaddy cPanel Web Hosting. cPanel **Git Version Control** pulls this repo and `.cpanel.yml` copies it into `public_html` on every push to `main`.
- Edit any page directly on GitHub (pencil icon -> Commit) and it is live within a minute.
- `_tools/` holds the Python scripts used to build posts and launch changes; it is never served (blocked in `.htaccess`).
- Form backend: Web3Forms -> info@goldentrowelstucco.com (keys in `js/gt.js`).
- Analytics: Google Tag Manager `GTM-NSFRKFX3` on every page.

Adding a blog post: a folder under `about/blog/<slug>/index.html`, a card in `about/blog/index.html`, a `<url>` in `sitemap.xml`. If you add a new top-level folder, add it to `.cpanel.yml` too.

Deploys: a cron job on the server pulls this repo every 5 minutes and mirrors it into public_html with rsync; no manual step needed.
