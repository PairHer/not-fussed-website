# Not Fussed website

The public website for the Not Fussed app: home page, Terms & Conditions and Privacy Policy.
Hosted with GitHub Pages. The source lives in the app repo's `website/` folder and is copied here.

## Recipe pages (`/recipes/`)

"What to make with X and Y" pages that bring people in from Google and point them to the app.
**The recipes section lives only in this repo.** The app repo's `website/` copy doesn't include
`recipes/` or `_templates/`, so never delete them when copying the website across.

How a new page is added:

1. Pick the next combination from the list below that has no page yet (or, later, from Search Console).
2. Copy `_templates/recipe-page.html` (same as `recipes/chicken-and-spinach.html`) to
   `recipes/<a>-and-<b>.html`, lower case with hyphens.
3. Write one realistic, everyday recipe for 2 using common UK supermarket ingredients, under 45 minutes.
   Fill the title, meta description, canonical URL, JSON-LD (keep it matching the page), facts chips,
   lede (answer in the first sentence), You'll need, Method, swaps section, Leftovers, Food safety box
   and the app box.
4. Voice: see the app repo's TONE.md. Cheeky, warm and British in the intro and swaps. **Amounts, steps,
   allergy and food-safety text stay plain: no jokes.** Metric amounts. Say how to tell meat or fish is
   cooked. List the main allergens. Nothing medical.
5. Add the page to the top of the list in `recipes/index.html` and to `recipes/sitemap.xml`.
6. Link to it from 1–2 related existing recipe pages (e.g. in the swaps section) where it fits naturally.
   **Images:** the template shows the chicken page's image. A new page has no image yet, so remove
   the `<figure class="hero-img">`, the JSON-LD `"image"` line, and set `og:image` back to
   `https://getnotfussed.com/img/share.jpg`. Images (David's photo, or a labelled AI illustration
   he downloads from Canva) go in `recipes/img/<page-name>.jpg`, 1200px wide, added later.
7. Open a pull request. David checks it and merges to publish. When he's cooked it, his photos and
   own tips get added later.

Combinations to do (tick off as pages go live):

- [x] Chicken and spinach
- [x] Prawns and cauliflower (from a real Not Fussed pick, David's photo)
- [ ] Eggs and potatoes
- [x] Mince and tinned tomatoes
- [x] Leftover rice and eggs
- [ ] Sausages and peppers
- [ ] Chicken and leftover rice
- [ ] Bacon and mushrooms
- [ ] Tuna and pasta
- [ ] Halloumi and peppers
- [ ] Chickpeas and spinach
- [ ] Leftover roast chicken
- [ ] Cheese and potatoes
- [ ] Salmon and broccoli
- [ ] Bread and eggs
- [ ] Mince and potatoes
- [ ] Courgette and feta
- [ ] Cauliflower and cheese
- [ ] Chorizo and chickpeas
- [ ] Lentils and carrots
- [ ] Bananas going brown
