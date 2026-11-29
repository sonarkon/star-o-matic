![Star-O-Matic – laser-cut paper stars](images/readme-banner.png)

# ✦ Star-O-Matic

A browser tool for **paper stars to laser-cut, fold and glue** – window stars and 25-point advent stars, with cut-out patterns, a 3D preview with a light view, and a dimensioned construction drawing. Everything is metric and runs in a single HTML file – no install, no build step, nothing is uploaded.

**Live:** https://sonarkon.github.io/star-o-matic/

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/S7Z228X1UL)

Sister of [Kerf-O-Matic](https://github.com/sonarkon/Kerf-O-Matic), the generator for laser-cut living hinges and lampshades.

## Star types

- **Window star** – two halves that bulge out from the centre (front and back), glued at the edges. Set the number of points (4–16), the diameter, the inner diameter (how slim the points are) and the depth; *Every other point shorter* makes the points alternate long and short (the top one stays long). A half bulges, so its triangles need more than 360° when unfolded: it is cut in pieces of at most about 320°, split along valley folds where a seam hardly shows, and joined with a side tab. The hanger hole goes through both halves, either at a point (the star hangs from its top tip) or between two points (the star is turned so an inner corner is on top, never on a seam), at a set distance from the edge; the back can get a hole for a light cable.
- **Advent star** – a pyramid point on every face of a base polyhedron: 13 points (cuboctahedron), 25 (rhombicuboctahedron), 31 (icosidodecahedron) or 61 (rhombicosidodecahedron). The faces are found from the base's corners, so every base works the same way. The largest points' tips lie on one sphere; *Smaller points shorter* shortens the other kinds (e.g. the triangular ones). A face of the largest kind on top stays open for the hanger and the light. Each point is a fan of 4 or 3 triangles with a side tab and base tabs. The points are joined base tab to base tab: **glued** back to back inside, or with **paper fasteners** through matching holes – no glue, so the star can be taken apart and stored flat (one or two per joint – 44 for the 25-point star). With fasteners the points either get **bands** around their base, the classic way: each point stands on its face shrunk by half the band width, its band lies flat around it and goes on over the neighbour's band, and one fastener (two on long edges) goes through both bands on the middle line, head outside – every joint reachable from outside. Flat, a point lacks paper in the corners of its bands, so **corner caps** close them: one per corner of the base, a kite on every face around it, cut open along one edge so it lies flat, glued over the bands. Or the base tabs fold inward and the fasteners sit hidden inside the star. *Spare points* adds extra points of the largest kind to the sheets, in case one tears. The holes of both tabs of every joint line up within 0.25 mm and sit at least 2.5 mm inside both tabs, and tabs of different joints never touch – checked for all four bases.

The flat pieces are exact: every edge of an unfolded piece has the length it has on the folded star. Tabs keep 1.5 mm clear of the next fold, measured across it – at sharp corners too – and where two tabs would meet in one corner (the window star's side tab and the front's edge tab at an inner corner) the side tab gives way by a whole tab width, so nothing stacks up with thick card.

![Window star in 3D: the folded halves with sparkle cut-outs](images/star-o-matic-3d.jpg)

## Cut-out patterns

Sparkles (little four-point stars and dots), dots, dots growing towards the edge, little five-point stars, or one window per face – with size, spacing and a solid border along every fold and edge. The border is kept at least the tab width (+ 0.5 mm) wherever a tab is glued under a face, so no cut-out lies over a glue area; when the border is set narrower than the tabs, its field gets a dashed outline and a note explains this. The window star's pattern can go on both halves or the front only.

## Paper

Paper 120 g/m², vellum, card 160 / 220 / 300 g/m² and polypropylene 0.3 / 0.5 mm, each with its thickness, the largest star it keeps its shape for, the smallest bridges and borders, a tab width, how it lets light through and how to fold it. Warnings show when the star is too large for the paper or bridges and tabs get too narrow. All values are guide values – cut a test strip first. Light only with LEDs.

## Views

- **3D** – the folded star with its cut-outs; drag to rotate, wheel to zoom, the turn button stops the slow rotation.
- **Explode** – the pieces move apart, each in its own shade, with all tabs shown where they are glued.
- **Light** – a dark room, the star lit from inside: the cut-outs glow – and with perforated folds the perforations too – the paper itself more or less depending on the material.
- **Pieces** – the cut sheets: red cut, blue fold.
- **Plan** – the construction drawing (A3): front view with Ø and side view with the depth (advent star: top view), both to scale with a scale bar, an exploded view, every different piece with its edge lengths and how many, the title block and the assembly steps.

![Advent star exploded: 25 points with their base tabs, joined with paper fasteners](images/star-o-matic-explode.jpg)

![Plan view: the construction drawing with views, pieces and assembly](images/star-o-matic-plan.jpg)

## Sheets and fitting

The pieces are nested on sheets of the set size: each one is tried in up to 24 rotations and placed where it uses the least height, so fan-shaped pieces interlock; several orders are tried and the most compact layout wins (fewest sheets, then the least height on the last one). While you change settings a quick layout is shown, the full one follows a moment later and is always used for saving. **Fit to paper** finds the largest star whose pieces fit on the number of sheets you have – or shrinks a star that is too big.

![The pieces nested on the sheet: red cut, blue fold](images/star-o-matic-pieces.jpg)

## Export

The save button has a menu, like Kerf-O-Matic – choosing a format there only selects it, the button saves:

| Format | Content |
|---|---|
| Cut sheets – SVG | one file per sheet for the laser: every piece is one named group (e.g. *Square point 3*, *Front · piece 1 of 2*) with its scoring (blue) first, then the cut-outs and the outline last (red) – the colours set the layers in LightBurn |
| Cut sheets – PDF | the sheets at actual size, black cuts and dashed folds – to print as a template |
| Image – PNG | the 3D view as shown |
| Construction drawing – PDF / PNG | the plan on A3, with a QR code that opens this star in the web app |

Fold lines are either a score layer (engrave at low power) or perforated (2 mm cut, 1.5 mm bridge).

**Load** reads the settings back from a cut-sheet SVG saved with Star-O-Matic – they travel with the file as metadata. Files from before that keep their star type, size and pattern in the file name, which Load reads as well.

## Assembly

**Window star:** fold the lines to the tips as mountains and the lines to the inner corners as valleys, join the pieces of each half with their side tabs, glue the front's edge tabs onto the back, thread the hanger through the hole at the top tip of both halves.

**Advent star:** fold every line the same way and close each point with its side tab, fold the base tabs inward and glue them back to back with the tabs of the neighbouring points. With bands, fold each band outward flat around its point and bend its outer half along the middle line, lay it over the neighbour's band and push a paper fastener through, head outside. The open square on top takes the hanger and the light.

## Credits

Made by sonarkon, as a sister of [Kerf-O-Matic](https://github.com/sonarkon/Kerf-O-Matic). 3D preview with [three.js](https://threejs.org), PDF export with [jsPDF](https://github.com/parallax/jsPDF) and [svg2pdf.js](https://github.com/yWorks/svg2pdf.js) – loaded from a CDN on first use.

## Support

If Star-O-Matic is useful to you, you can buy me a coffee:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/S7Z228X1UL)

## License

MIT – see [LICENSE](LICENSE).
