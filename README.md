# Rainbow Route

LGBTQ-safe travel, compared. A free static travel-guide and affiliate site: 10 destination guides, a "Compare ways to travel" page, and affiliate slots driven by one config file.

- Live site: https://rainbow-route.netlify.app
- Stack: plain HTML, CSS, and a little JavaScript. No build step is needed to *serve* it, and there are no paid services.
- Hosting: Netlify free tier (*.netlify.app address, no domain purchase needed).

## Structure

```
index.html                     home page
guides/<slug>/index.html       10 destination guides
compare/index.html             flight vs bus vs train vs cruise
about/ affiliate-disclosure/ privacy/
assets/style.css site.js affiliates.js favicon.svg og.png
sitemap.xml robots.txt 404.html netlify.toml
tools/                         authoring helpers (guide content + generator)
```

The guide pages are generated from `tools/data_us.py` and `tools/data_intl.py` by `tools/build.py` (Python 3, standard library only). To change guide text, edit the data files, then run:

```
python3 tools/build.py
```

The generated HTML is committed, so the site itself needs no build.

## Add your affiliate IDs (one place)

Open **`assets/affiliates.js`**. Every affiliate link and widget on the site reads from it.

1. Paste your IDs into the `ids` block (all are labeled placeholders that start with `YOUR_`).
2. For each provider you join, paste the deep-link format your network dashboard gives you into that provider's `template`. Use `{url}` where the destination goes and `{id:cj_publisher_id}` style tokens for your IDs.
3. Commit and push. Until a template and its IDs are filled in, links stay as normal public search links.

Status at launch: **no affiliate program has been joined**, so nothing earns commission yet.

## Affiliate programs to join (easiest approval first)

Verified as real and current on Dec 14, 2026 from each program's own page or help center unless noted. Commission numbers marked "third party" come from summary sites and can change, so confirm them in each dashboard.

1. **Travelpayouts** (https://www.travelpayouts.com). Free, instant sign-up. A platform that bundles many travel brands (flights, hotels, buses and trains, tours, and more). Since April 27, 2026 it auto-connects your site ("project") to relevant programs. Some are instant and some need a review that usually takes a couple of days. Pays per brand, with rates that vary.
2. **Viator Partner Program** (https://partnerresources.viator.com/). Pays commission on tours and activities booked through your links. Third party: about 8%, 30-day cookie, quick approval. Confirm in the dashboard.
3. **Booking.com Affiliate Partner Programme** (https://www.booking.com/affiliate-program/v2/index.en-gb.html). Free. You register through CJ (Commission Junction). Pays on stays after the guest completes the stay. Third party: up to about 4% with a 30-day cookie. Booking.com does not publish a review time, and a live site with original content helps.
4. **Expedia Group Affiliate Program** (https://affiliates.expediagroup.com). Free. Covers Expedia, Hotels.com, and Vrbo: hotels, flights, car rentals, packages, and activities. Expedia Group says up to 4%. Commission is paid on completed trips with a 7-day booking window.
5. **Busbud** (https://www.busbud.com/en/affiliate). Sign up through CJ. Pays on bus and rail tickets. Third party: about 2% via CJ, or about 5% via Travelpayouts.
6. **Omio** (https://www.omio.com/affiliate). Pays on train, bus, and flight bookings. Third party: 2% to 8%, 30-day cookie. We could not verify which network runs the sign-up, so use the link above.
7. **Skyscanner Affiliate Programme** (https://www.partners.skyscanner.net/product/affiliates). Applications run through impact.com. Skyscanner's published criteria require more than 5,000 unique visitors per month (or more than 1,000 social followers for influencers). **A brand-new site will not qualify yet.** Apply later.
8. **Cruises: unverified.** One third-party review lists CruiseDirect at 3% with a 45-day window, but we could not confirm the program from an official source. After you join Travelpayouts or CJ, search their advertiser lists for cruise programs.

Not available or not found:

- **Wanderu**: the only partner page we found is for bus and train *operators*. We found no public affiliate program.
- **Amtrak**: we found no verified affiliate program. Links to Amtrak are plain and earn nothing.

## Accuracy policy

Every legal or safety statement on a guide page cites a source in that page's Sources list, with the date the facts were last checked (December 14, 2026). Safety ratings are the site's own editorial opinion, with the reasoning shown. No prices, statistics, or quotes are invented. Where we could not find a good source (for example, trans-specific legal recognition abroad), the guide says so instead of guessing.

## Placeholders still to fill

- Contact email (About and Privacy pages say a contact address is not set up yet).
- Email signup form (disabled placeholder, not wired up).
- Affiliate IDs and link templates (`assets/affiliates.js`).
- Optional: a custom domain later (about $10 to $15 a year). Not needed to launch.
