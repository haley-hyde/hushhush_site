# hushhush.ltd

Static site for Hush Hush Ltd. No build step. Hosted on Cloudflare (Workers static assets) from this repo.

The site lives in `public/`. `wrangler.jsonc` tells Cloudflare to serve that folder.

- `public/index.html`: the page
- `public/styles.css`: brand tokens (black and white) and layout
- `public/main.js`: hero typing, mobile menu, photo color reveal on scroll
- `clients.json`: every client shown on the site (name, type, description, what we do, optional instagram and quote)
- `scripts/build.py`: run `python3 scripts/build.py` after editing clients.json. It rebuilds the clients page, one page per client at `/work/<slug>/`, and the 3 featured clients on the homepage
- `public/assets/work/`: client photos. `<slug>.jpg` is the main photo; `<slug>-1.jpg` to `-3.jpg` fill the gallery on that client's page

Edit, commit, push: Cloudflare redeploys in about a minute.
