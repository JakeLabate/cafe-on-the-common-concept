# Café on the Common: a design concept

An unofficial redesign concept for Café on the Common, 677 Main St, Waltham, MA. The café did not commission it. Every page says so and is set to `noindex`. The café's own site is https://cafeonthecommonwaltham.com/.

Live: https://jakelabate.github.io/cafe-on-the-common-concept/

## Change the menu

Edit `src/menu.json`, then run:

```
python3 src/build.py
```

It writes `index.html`, `menu/index.html`, `404.html`, `robots.txt` and `sitemap.xml`. No packages needed.

Reviews and scores are in `src/reviews.json`. Photos, crops, alt text and credits are in `src/photos.json`. `src/photos.py` makes the image files from the raw captures, which are not in this repo. It only crops and resizes.

## Photos: who owns them

None of these belong to this project. They are shown with credit to make the idea clear. **Before this could be official, the café would need its own photos or written permission from each person below.**

| Photo | By | Source | Date shown | Licence |
| --- | --- | --- | --- | --- |
| `window` | Erin Elizabeth Wells | [The Working Cafe](https://theworkingcafe.wordpress.com/2010/09/27/cafe-on-the-common-in-waltham-ma/) | Sep 2010 | None stated. Permission needed. |
| `croissant` | John O | [Google](https://www.google.com/maps?cid=13822672471613822906) | Dec 2026 | None stated. Permission needed. |
| `sandwich` | Caity Enroth | [Google](https://www.google.com/maps?cid=13822672471613822906) | Mar 2023 | None stated. Permission needed. |
| `pastry` | ELIZABETH C.ABREU | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jun 2023 | None stated. Permission needed. |
| `latte` | Lucas | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jun 2017 | None stated. Permission needed. |
| `takeaway` | Claudia Benson | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jan 2026 | None stated. Permission needed. |
| `affogato` | Mona Jalal | [Google](https://www.google.com/maps?cid=13822672471613822906) | Nov 2022 | None stated. Permission needed. |
| `cappuccino` | Traveler, name not shown | [Tripadvisor](https://www.tripadvisor.com/Restaurant_Review-g41880-d4158163-Reviews-Cafe_on_the_Common-Waltham_Massachusetts.html) | Undated | None stated. Permission needed. |
| `tea` | Traveler, name not shown | [Tripadvisor](https://www.tripadvisor.com/Restaurant_Review-g41880-d4158163-Reviews-Cafe_on_the_Common-Waltham_Massachusetts.html) | Undated | None stated. Permission needed. |
| `room` | Ric Wheeler | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jul 2026 | None stated. Permission needed. |
| `machine` | Ric Wheeler | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jul 2026 | None stated. Permission needed. |
| `boards` | Ric Wheeler | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jul 2026 | None stated. Permission needed. |
| `backroom` | Angel Trata | [Google](https://www.google.com/maps?cid=13822672471613822906) | Aug 2021 | None stated. Permission needed. |
| `counter-2021` | Caroline | [The Overgrown Footpath](https://overgrownfootpath.wordpress.com/2021/07/04/thoughts-from-my-local-coffee-shop/) | Jul 2021 | None stated. Permission needed. |
| `bistro` | Erin Elizabeth Wells | [The Working Cafe](https://theworkingcafe.wordpress.com/2010/09/27/cafe-on-the-common-in-waltham-ma/) | Sep 2010 | None stated. Permission needed. |
| `building` | Erin Elizabeth Wells | [The Working Cafe](https://theworkingcafe.wordpress.com/2010/09/27/cafe-on-the-common-in-waltham-ma/) | Sep 2010 | None stated. Permission needed. |
| `pillar` | Paul Angiolillo | [Waltham Patch](https://patch.com/massachusetts/waltham/bites-nearby-cafe-on-the-common) | Feb 2012 | None stated. Permission needed. |
| `door` | Albert K | [Google](https://www.google.com/maps?cid=13822672471613822906) | Jul 2024 | None stated. Permission needed. |
| `common` | Tim Pierce | [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Waltham_MA_Central_Square.jpg) | Jun 2010 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Resized. |
| `postcard` | Tichnor Bros. | [Boston Public Library](https://commons.wikimedia.org/wiki/File:View_of_city_hall_and_common,_Waltham,_Mass_(70547).jpg) | Undated | Public domain |
| `counter` | Café on the Common | [The café's own site](https://cafeonthecommonwaltham.com/) | Undated | None stated. Permission needed. |

Google dates are the "image capture" month on the listing. The chalkboard sign in the July 2026 room photo has a snow scene, so that photo may have been taken in an earlier month.

## Reviews

Quotes are exact, some shortened, each with the name shown, the source and a link. Scores were read on the [Google](https://www.google.com/maps?cid=13822672471613822906) and [Tripadvisor](https://www.tripadvisor.com/Restaurant_Review-g41880-d4158163-Reviews-Cafe_on_the_Common-Waltham_Massachusetts.html) listings on December 31, 2026: 4.2 of 5 from 564 reviews, and 3.9 of 5 from 30. There is no review or rating markup on the site, because these are third-party reviews. Google showed only part of its reviews and photos without a sign-in, and Yelp could not be read.

## Where the facts come from

| Fact | Source |
| --- | --- |
| Name, address, phone, hours, open since 2004, independent and locally owned | The café's own site |
| Counter photo | The café's own site. It belongs to the café. |
| Lunch and salad prices, build a sandwich, syrups, milks, tea price | The chalkboards in Ric Wheeler's Google photo, July 2026 |
| Breakfast, espresso, latte, cappuccino, mocha and fog prices | Older undated board photos (cafeonthecommon.restaurants-info.com/menu). The dollars match the July 2026 board where it lists the drink; the cents there could not be read. |
| Affogato price | Mona Jalal's Google photo, November 2022 |
| Sandwich and salad descriptions | Older board photos |
| Allegro Printing, the 2006 expansion | waltham-community.com, restaurant history page |
| The Common, 1830s land gift, 2.4 acres | Wikipedia, Central Square Historic District |
| Bandstand | waymarking.com, Waltham Common |
| Accessibility, Wi-Fi, payments, parking | Public listings. Confirm with the café. |
| Station and buses | Wikipedia, Waltham station |

## Before this could be official

- Prices left blank because the July 2026 board shows a new figure but the cents could not be read: drip coffee, au lait, iced coffee, cold brew, americano, macchiato, chai latte, matcha latte
- Prices never readable: caramel macchiato, honey cinnamon latte, flat white, cortado, dirty chai, London Fog, hot chocolate
- Current prices for soup and avocado toast, which were not on the July 2026 boards
- Breakfast prices, which come from an older photo
- Whether burritos, the vegan sandwich and The Aussie are still sold. They were not on the July 2026 boards, so they came off the menu here.
- Holiday hours, and online ordering if there is any
- Permission for every photo above, and for the café's name

Fonts are Alegreya SC, Alegreya Sans and Patrick Hand, under the SIL Open Font License (`assets/fonts`).
