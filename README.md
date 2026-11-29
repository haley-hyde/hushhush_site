# hushhush.ltd

Static site for Hush Hush Ltd. No build step. Hosted on Cloudflare (Workers static assets) from this repo.

The site lives in `public/`. `wrangler.jsonc` tells Cloudflare to serve that folder.

- `public/index.html`: the page
- `public/styles.css`: brand tokens (black, white and greys) and layout
- `public/main.js`: hero typing, mobile menu, photo color reveal on scroll
- `public/assets/work/`: drop client photos here, then swap the placeholders in the "the work" section of index.html

Edit, commit, push: Cloudflare redeploys in about a minute.
