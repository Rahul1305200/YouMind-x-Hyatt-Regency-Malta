# YouMind × Hyatt Regency Malta pages (TeamHub tasks 161 + 162)

**Deadline:** Friday 18 Dec. The Hyatt prints the QR cards this weekend.

## Pages

| Task | Live page (WordPress) | Preview |
|---|---|---|
| 161 | youmind.org/protocol/deepsleephyatt/ | `161-deepsleephyatt.html` |
| 162 | youmind.org/hyattregencymaltaoutdoor/ | `162-hyattregencymaltaoutdoor.html` |
| 162 | youmind.org/protocol/deepresethyatt/ | `162-deepresethyatt.html` |
| 162 | youmind.org/protocol/calmhorizonhyatt/ | `162-calmhorizonhyatt.html` |

**Do not touch** hyattregencymaltainroom or elevatedmoodhyatt. Those are the TV-screen codes.

## How to put a page live (Elementor)

1. Set the page template to **Elementor Canvas**, so the YouMind site menu and footer disappear.
2. Delete the old widgets (beach header, protocol hero, The Brief, Parameters, listening steps, safety block). **Keep the Shortcode widget that holds the sounds player.**
3. Add an **HTML widget above** the player and paste `elementor/<page>--top.html` into it.
4. Add an **HTML widget below** the player and paste `elementor/<page>--bottom.html` into it.
5. The spa landing page (hyattregencymaltaoutdoor) has no player, so it only needs its `--top.html`.

**Why tracking is safe:** the old sounds player stays on the page, hidden. The new Bespoke 2.0 player presses its buttons, so QR scans and plays still count exactly as they do today.

## Also needed

- **Sounds admin, track descriptions (playlists 47, 48, 49):**
  - Change "earplugs" to "earbuds".
  - Remove "brainwaves", "nervous system", "reduce mental noise" and "emotional balance".
- **Share text:** on all 4 pages, update the page excerpt or SEO description. It still has the old words.
- **youmind.org/privacy:** it returns 404. Add a redirect to /terms-of-use-and-privacy-policy/.
- **Tracking check after going live:**
  - Scan each card's QR on a phone and press play.
  - Check the scan and the play show under partner Hyatt in the sounds dashboard.
  - Keith asks whether playing Deep Reset after a spa scan counts as scan-to-play.

## Notes

- The look follows the Bespoke 2.0 protocol page:
  - Poppins
  - full-width pill header with the YouMind and official Hyatt Regency logos
  - centred title with the 2.0 wave
  - 2.0 player and cards
  - dark footer
- The room page uses the in-room card's navy colours. The spa pages use the spa card's light colours.
- The previews play dummy music, and the preview code swallows all tracking calls. That preview code is **not** in the `elementor/` pieces.
- `build.py` rebuilds everything. `test.js` checks wording, banned words, contrast, the player and the layout on phone and desktop.
