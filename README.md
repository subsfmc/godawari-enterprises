# Godawari Enterprises website (test version)

A full working test build of the redesigned website for Godawari Enterprises (portable cabins and containers, Kamptee, Nagpur). It is for checking the look and feel on desktop and phone before launch.

**Test version rules**
- Every page shows a "Test version" bar and carries `noindex, nofollow`; `robots.txt` blocks search engines.
- Forms send nothing. WhatsApp and call buttons open a preview of the message or number.
- Orange "to confirm" tags mark facts Godawari still has to confirm. The full list is in the "Facts to confirm" button on every page and in `build/data.py` (`FACTS`).
- The logo is a draft concept; Godawari's own logo replaces it.
- Pictures are drawn illustrations; real photos replace them later. No prices, clients, reviews or certifications are invented.

## Pages
Services: an index and one page for each of Godawari's 8 services (PEB structures, industrial buildings and sheds, portable office cabins and site offices, modular structures, industrial fabrication and structural steel, security cabins and utility structures, labour accommodation, container-based structures). Also buyer guides with an area calculator, a Why Godawari section, client logo slots, a WhatsApp quick-reply panel, share buttons and a night mode.

Home (featured carousel, benefits strip), Products (filters, search, sort, grid or list view, compare, quick view), 12 product pages (size, material, add-on and quantity picker), Industries, Projects, About and factory, Tenders, Questions, Contact, Get a quote (5 steps with checks and WhatsApp hand-off), 404. Enquiry list (add cabins from any page, change quantities, one quote or WhatsApp for all), recently viewed, light animations that switch off when the device asks for reduced motion. English, Hindi and Marathi switch on every page.

## Edit and build
Content lives in `build/data.py` (products, families, industries, FAQs, facts to confirm). Page layout is in `build/build.py`, styles in `build/base.css` + `build/extra.css`, behaviour in `build/site.js`.

```
cd build
python3 build.py        # writes the site into docs/
```

`docs/` is the published site (GitHub Pages: branch `main`, folder `/docs`). Plain HTML, CSS and JavaScript, no framework.

## Live test link
After GitHub Pages is switched on (Settings > Pages > Deploy from a branch > main > /docs), the site is at https://subsfmc.github.io/godawari-enterprises/
