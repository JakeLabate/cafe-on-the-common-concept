# Café on the Common: a design concept

An unofficial redesign concept for Café on the Common, 677 Main St, Waltham, MA. The café did not commission it. Every page says so and is set to `noindex`. The café's own site is https://cafeonthecommonwaltham.com/.

Live: https://jakelabate.github.io/cafe-on-the-common-concept/

## Change the menu

Edit `src/menu.json`, then run:

```
python3 src/build.py
```

It writes `index.html`, `menu/index.html`, `404.html`, `robots.txt` and `sitemap.xml`. No packages needed. `src/images.py` only has to run again if the photo changes.

## Where the facts come from

| Fact | Source |
| --- | --- |
| Name, address, phone, hours, open since 2004, independent and locally owned | The café's own site |
| Counter photo | The café's own site. It belongs to the café. |
| Salads, sandwich choices, pulled chicken, avocado toast | The chalkboards in that photo |
| Drink, breakfast, quiche, soup and lunch prices | Photos of the café's chalkboards on a public listing (cafeonthecommon.restaurants-info.com/menu). The photos are undated and the lunch one is older. |
| Allegro Printing, the 2006 expansion | waltham-community.com, restaurant history page |
| The Common, 1830s land gift, 2.4 acres | Wikipedia, Central Square Historic District |
| Bandstand | waymarking.com, Waltham Common |
| Accessibility, Wi-Fi, payments, parking | Public listings. Confirm with the café. |
| Station and buses | Wikipedia, Waltham station |

## Before this could be official

- Current prices, especially lunch and salads
- Prices for the caramel macchiato and iced drinks, which could not be read
- Whether specials, affogato and the flavors are still on
- Holiday hours, and online ordering if there is any
- Photos of the food, the two rooms and the storefront
- The café's permission to use its photo and name

Fonts are Alegreya SC, Alegreya Sans and Patrick Hand, under the SIL Open Font License (`assets/fonts`).
