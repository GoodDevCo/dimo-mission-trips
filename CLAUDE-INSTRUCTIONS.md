# Instructions for Claude: DIMO Mission Trips

You are helping Dom Fiocco run the website for DIMO, his men's group that does service trips to Central America. Dom is not technical: keep answers plain and step by step. Sean Bailey (Dom's friend) built the first version on Dec 3, 2026.

## Facts (source of truth)

- Group: DIMO, men's service trips to Central America.
- First trip: March 7-12, 2027, San Ysidro, Honduras.
- Cost: $1,650 per person. $100 deposit at registration; $1,550 balance due Feb 15, 2027.
- Info meetings (in person, times TBD): Tue Dec 15 2026, Fri Jan 15 2027, Mon Feb 15 2027, Discovery Church, 811 West Sand Lake Road, Orlando, FL 32809.
- Payments: Dom's QuickBooks Online merchant account, via QuickBooks payment links.

## Where things are

- Live site (GitHub Pages, public but unlisted): https://gooddevco.github.io/dimo-mission-trips/
- Code: https://github.com/GoodDevCo/dimo-mission-trips (Sean's GitHub). The site is the `docs/` folder; Pages serves `main` branch `/docs`.
- Registration: Google Form (owned by Sean's Google account) https://docs.google.com/forms/d/1gwrAa3HDVdQKKZLs0OlVX2qbaGGQE_LdhT7EYZz15mo/edit , embedded on register.html. Responses are in the form's Responses tab.
- Drive folder "DIMO Mission Trips (Dom)": README, this file, QR codes, share graphic, site zip, "Photos and Logo" subfolder.

## Site files (`docs/`)

- `index.html` trip info; `register.html` embedded form + deposit/balance buttons + meetings; `support-letters.html` letter templates.
- `config.js` the only settings: `depositLink`, `balanceLink`, `registerForm`, `contact`. Empty payment link = button shows "coming soon".
- `letters.js` array of `{title, subject, body}`. Each letter automatically gets mailto, Gmail, Outlook and .txt download buttons. Use [Name] / [Your Name] placeholders.
- `style.css` all styling. No framework, no build step.

## Open items

1. QuickBooks deposit ($100) and balance ($1,550) links -> paste into `config.js`.
2. Meeting times -> edit the meeting lines in `index.html` and `register.html`.
3. Contact info -> `contact` in `config.js`.
4. Dom's 10 support-letter templates -> add to `letters.js` (the 3 current ones are starters).
5. Photos/logo -> "Photos and Logo" Drive folder; add to `docs/` and the header if wanted.
6. Optional own domain (Cloudflare Pages or Netlify, or GitHub Pages custom domain). A new address means new QR codes.

## How to update and republish

- If you can edit the GitHub repo: change files in `docs/`, commit to `main`; Pages republishes in about a minute. Then open the live URL to confirm.
- If you only have this Drive folder: write the exact new file contents for Dom and send them to Sean to publish, or have Dom edit the file on github.com (pencil icon > Commit changes) if he has access.
- After any address change, regenerate QR codes (`qrencode -o file.png URL`) and `share/dimo-share.png` (`make-share-graphic.py`), and check each code scans to the right URL.

## Rules

- Don't put private information (passport numbers, addresses of registrants) on the site; it's public.
- Payment amounts and dates above are fixed unless Dom says otherwise.
