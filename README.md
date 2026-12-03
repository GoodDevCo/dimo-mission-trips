# DIMO Mission Trips

A simple website, two QR codes and a phone share graphic for DIMO, Dom Fiocco's men's group that does service trips to Central America. Built by Sean Bailey's shop computer on December 3, 2026.

**Status (Dec 3, 2026):** Site is live. Waiting on Dom for: QuickBooks deposit and balance links, meeting times, contact info, his 10 support-letter templates, and any photos or logo.

## Live links

- Trip info page: [gooddevco.github.io/dimo-mission-trips](https://gooddevco.github.io/dimo-mission-trips/)
- Register page: [gooddevco.github.io/dimo-mission-trips/register.html](https://gooddevco.github.io/dimo-mission-trips/register.html)
- Support letters page: [gooddevco.github.io/dimo-mission-trips/support-letters.html](https://gooddevco.github.io/dimo-mission-trips/support-letters.html)
- Registration form (Google Form): [open the form](https://docs.google.com/forms/d/1gwrAa3HDVdQKKZLs0OlVX2qbaGGQE_LdhT7EYZz15mo/edit)
- Drive folder: [DIMO Mission Trips (Dom)](https://drive.google.com/drive/folders/1i3l7geN16d3xYxnuszaD0WXtTn8bdi6w)
- Site code: [github.com/GoodDevCo/dimo-mission-trips](https://github.com/GoodDevCo/dimo-mission-trips)

Privacy note: the site is public but unlisted. Anyone with the link or QR code can open it, and it isn't advertised anywhere. Don't put anything private on it.

## Drop-in box (Dom, fill these in)

Paste your answers here (or text them to Sean) and they'll go on the site.

- [ ] QuickBooks **deposit** link ($100): ______________________
- [ ] QuickBooks **balance** link ($1,550, due Feb 15, 2027): ______________________
- [ ] Meeting times: Dec 15 ______ / Jan 15 ______ / Feb 15 ______
- [ ] Contact for questions (name, email, phone): ______________________
- [ ] Your 10 support-letter templates (drop them in the Drive folder as Word docs or Google Docs, any format is fine)
- [ ] Photos and logo: drop them in the **Photos and Logo** folder inside the Drive folder

## The QR codes

| File | Opens | Use it for |
|---|---|---|
| `qr/dimo-qr-trip-info.png` / `.svg` | Trip info page | Flyers, slides, church bulletins |
| `qr/dimo-qr-register.png` / `.svg` | Register page | Handing to men who are ready to sign up |
| `share/dimo-share.png` | Phone wallpaper with both codes | Show your phone screen so someone can scan |

Both codes were tested and open the right pages. Use the PNG for printing or texting; the SVG stays sharp at any size (good for a printer or designer).

The QR codes point at the web addresses above. If the site ever moves to a new address, the codes need to be made again.

## Save the share graphic to your phone

1. Open the Drive folder on your iPhone (Google Drive app).
2. Tap `dimo-share.png`, then the three dots, then **Send a copy** (or **Open in**), then **Save Image**.
3. It's now in Photos. Optional: set it as your lock screen so it's one tap away. When someone asks, show them the screen and they scan with their camera.

## Where registrations show up

The Register page holds a Google Form. Every sign-up goes to that form's **Responses** tab ([open the form](https://docs.google.com/forms/d/1gwrAa3HDVdQKKZLs0OlVX2qbaGGQE_LdhT7EYZz15mo/edit), click Responses). Click the green Sheets icon there to get a spreadsheet that fills in on its own. To get an email for each sign-up: Responses tab > three dots > **Get email notifications for new responses**.

The form is in Sean's Google account for now; once the Drive folder is shared with you, you can open it too. After a man submits, the page scrolls him down to "Pay $100 deposit" and the meeting dates.

Note: a sign-up does not mean he paid. Check QuickBooks for payments and match them to the form list.

## How to make your QuickBooks payment links

This is for QuickBooks Online with QuickBooks Payments turned on.

1. Sign in at [qbo.intuit.com](https://qbo.intuit.com).
2. Click **+ New** (or go to **Sales** or **Get paid & pay** in the left menu) and choose **Payment links**.
3. Click **Create payment link**.
4. Name it **DIMO Honduras March 2027 – Deposit**.
5. Set a **fixed amount** of **$100**.
6. Turn on asking the customer for **name, email and phone**.
7. Accept **card** and **bank transfer (ACH)**.
8. Click **Create** (or **Save**), then **Copy link**.
9. Do it again for **DIMO Honduras March 2027 – Balance**, fixed amount **$1,550** (due Feb 15, 2027).
10. Text or email both links to Sean, and he'll paste them in.

Tip: if you can't find Payment links, type "payment link" in the QuickBooks search bar, or use the QuickBooks phone app. Intuit moves menus around, so if your screens look different, search "payment links" on [Intuit's QuickBooks help site](https://quickbooks.intuit.com/learn-support/) and go with what it says.

### Adding the links to the site (Sean or whoever edits the site)

Open `docs/config.js` and paste each link between the quotes:

```js
depositLink: "https://...your deposit link...",
balanceLink: "https://...your balance link...",
```

Save, then publish (see "Updating the site" below). Until a link is pasted, its button shows "payment link coming soon".

## Adding your 10 support-letter templates

The letters live in one file: `docs/letters.js`. Each letter is a block like this:

```js
{
  title: "Short and personal",
  subject: "I'm going to Honduras - would you help?",
  body: `Hi [Name],
...letter text...
[Your Name]`
},
```

To add one, copy a block, change the title, subject and body, and keep the comma between blocks. You can delete the three starter letters if you like. Each letter automatically gets buttons for: the phone's email app, Gmail, Outlook, and a download (.txt).

Easiest: put your 10 letters in the Drive folder and ask Sean (or Claude) to drop them in.

## Updating the site

The site files are in the `docs` folder. Change a file, then push it to GitHub:

```
git add -A && git commit -m "what changed" && git push
```

GitHub Pages republishes in about a minute. Or, on github.com, open the file, click the pencil, edit, and click **Commit changes**.

## Where to host the site

**For now: keep GitHub Pages.** It's free, it's live, and nothing needs to change.

**When you want your own domain** (for example dimotrips.org), the easiest free hosts are **Cloudflare Pages** or **Netlify** (drag and drop):

1. Buy the domain (Cloudflare, Namecheap, or Google/Squarespace Domains).
2. Make a free account at [Netlify](https://app.netlify.com/drop) or [Cloudflare Pages](https://pages.cloudflare.com).
3. Drag the `docs` folder (from the site zip in Drive) onto the upload page. The site is live in seconds.
4. In the host's **Domains** settings, add your domain and follow its steps to point the domain at it.

Or keep GitHub Pages and add the domain there: repo **Settings > Pages > Custom domain**.

Important: a new address means new QR codes. Ask Sean (or Claude) to remake them and the share graphic.

## Working with Claude

`CLAUDE-INSTRUCTIONS.md` (also a Google Doc in the Drive folder) explains this whole project so a fresh Claude can pick it up. If you connect Claude to the Drive folder, tell it: "Read CLAUDE-INSTRUCTIONS first."

## Files

- `docs/` - the website (`index.html`, `register.html`, `support-letters.html`, `config.js` for links, `letters.js` for templates, `style.css`)
- `qr/` - QR codes (PNG + SVG)
- `share/dimo-share.png` - phone share graphic (1170x2532)
- `make-share-graphic.py` - rebuilds the share graphic from the QR PNGs (needs Python with Pillow)
- No build folders are used.
