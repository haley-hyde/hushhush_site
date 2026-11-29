# hushhush.ltd

Static site for Hush Hush Ltd. No build step. Hosted on Cloudflare (Workers static assets) from this repo.

The site lives in `public/`. `wrangler.jsonc` tells Cloudflare to serve that folder.

- `public/index.html`: the page
- `public/styles.css`: brand tokens (black and white) and layout
- `public/main.js`: hero typing, mobile menu, photo color reveal on scroll
- `public/work/index.html`: the clients page
- `public/assets/work/`: client photos. Name each one after the client (e.g. `24-carrot-bistro.jpg`) and it appears on both pages automatically

Edit, commit, push: Cloudflare redeploys in about a minute.
