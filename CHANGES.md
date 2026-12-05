# Changes

## 2026-12-05 · My position in the place picker

Then (owner: "I meant the button with text should be the map needle. Make it a bulls eye/cross"): the button shows a small red needle before "My position" (NO key now "My position" → "Min posisjon"), and the position on the map is a red bull's-eye with a cross (white halo, centred on the fix) over the accuracy circle.

Before that (owner: "Make the current position a red map needle"): the position is a red map needle (SVG divIcon, tip on the fix, above the pick marker) over a red accuracy circle, instead of the blue dot.

Owner: "In 3d viewer, in 2d map selector let there be a current position selector". A **◎ My position** button beside *Build 3-D view* in the 📍 picker: the same fix logic as ◎ in the view (watchPosition, best within 20 s, ≤ 30 m ends it, 4 s after the first fix), a blue dot with the accuracy circle, the map centred (zoom ≥ 14) and the point picked. Refused / no fix / no geolocation are said in the picker's status line. Help (EN + NO) and NO strings. Also: the point line no longer leaves an English "a" in Norwegian ("a 2 km kvadrat"). Tested headless with an emulated fix (1200×800, 390×640) and a denied permission.

## 2026-11-29 · Render beside the flag

Also (owner: "Rename 'nullstill visning' to 'nullstill'"): the Norwegian of *Reset view* is now *Nullstill*, in the button and the help.

Owner: "Move the Render button on left pane next to flag on top". The button left the 3-D objects row under Map for the top button row, after the language flag, with a tooltip (Build the view again with the settings in the panel). It also stays usable in 2D, where that row is greyed out.

## 2026-11-29 · The 2D map covers Norway with the map services' layers

Owner: "Make a toggle for 2d and 3d view. In 2d view the whole of norway is viewable with the standard (non-self derived) overlay showing. Side panes similar to 3d view should be visible, but grayed out for the dom/dtm derived overlays which belong in 3d views" (chosen: derived layers greyed out, the 📍 picker stays separate). The 2D button keeps its place; paint2d no longer warps the built square's painted texture: every ticked NIBIO / Miljødirektoratet / NGU layer and CORINE is an `L.tileLayer.wms` in EPSG:3857 (tested on every service) at its 3-D blend, and seNorge (NVE answers nothing in 3857) one 25833 image of Norway at 1 km per pixel, warped by warpMerc (now for any UTM square; overlayRGBA removed). The 3-D-only rows get `.d3` and are greyed in 2D with a note; the built area is outlined; a tap outside it opens a popup with the services' answers. Also: SR16's no-data values (−9999, −999.9) no longer show as values, and the short group names used in the tap popups have Norwegian. Headless at 1200×800 and 390×640: Norway with SR16 + access bans + snow depth, a tap at Tromsø, back to 3-D with the ticks kept.

## 2026-11-29 · Climbing spots: Norway only

Owner: "The climbing spot dots should only be on norway. Currently there are dots in a rectangle covering eg sweden too". The query (climb_spots.py and the viewer's Overpass fallback) now asks inside OpenStreetMap's boundary of Norway (`area["ISO3166-1"="NO"][admin_level=2]`) instead of a box: 1114 → 702 spots (635 crags, 53 areas, 14 boulders). The device copy has a new key (`t3d_climb_no`), and the old one, which held the box, is removed, so no device keeps showing Swedish and Finnish dots. Headless: 702 spots, none outside the border.

## 2026-11-29 · Restriction areas, nature conservation (Miljødirektoratet)

Owner: "Let restriksjonsområder naturvern be a normal overlay as well". A new Miljødirektoratet group under Terrain features, between Selected nature types and CORINE: `vern_restriksjonsomrader` (ArcGIS WMS, CORS open) with its five layers (access ban, no flying below 300 m, no landing, and the Armed Forces' two), one class each in the service's colour; a tap gives the area's name, kind of protection and the rules with their dates (the WMS names its fields differently from the REST service: `Navnverneområder`, `Verneform`, `Restriksjonerbeskrivelse`). Help entry and Norwegian. Headless at Eggøya: drawn, tap answers both of its restriction records.

## 2026-11-29 · Climbing spots from the site's own copy

Owner: "Klatresteder må caches lokalt". The list is now a file on the site, `site/climb_no.json` (1114 spots, 133 kB, 28 kB gzipped; made by the new `climb_spots.py`, which runs the same Overpass query and trimming). The picker reads the device's copy while it is under 30 days old, then the site's file (relative, then the Pages URL for views opened from elsewhere), and asks Overpass only when neither answers. Headless: the first tick 57 s → 0.9 s.

## 2026-11-29 · Climbing spots in the place picker

Owner: "Is there a list available of climbing spots in Norway. If so let the 2d map have a toggle showing those mappoints", then "I ment the 2d flutter map for picking areas in 3d terrain". OpenStreetMap is the open list (27crags and theCrag have more but no open data). A *Climbing spots (OpenStreetMap)* tick in the 📍 picker: `climbing=crag|area|boulder`, or `sport=climbing` with no climbing tag (indoor walls, buildings and single routes left out), in a box round Norway: ~1100 spots, one Overpass query (~1 min) on the first tick, kept in localStorage for 30 days (~130 kB, the tags trimmed), the tick remembered. Orange dots; a popup with name, kind, routes, grades, style, rock, website, the OpenStreetMap link and *Use this spot* (picks it). A first version (485c55d) put the toggle on the 3-D view's 2D map by mistake; it is gone. Headless: 1114 spots in 57 s, the popup and Use this spot, a reload reads the stored list at once, off removes the layer.

## 2026-11-29 · Bookmarks; coordinates in the place search

Owner: "Add two new features: bookmark places (with rendering options). 2) allow user to write gps coordinates in fuzzy formats", then "Bookmarks should be stored in localstorage. Also user should be allowed to edit bookmarks".
- **Bookmarks:** a ☆ button in the title bar opens a popup: a name (the view's title to begin with), *Add this view*, and the list. A bookmark is the link ⧉ copies (place, radius, model, layers, legend choices, sun, map, camera), so opening one rebuilds the view just so. ✎ renames it or puts the view open now in its place; × removes it. localStorage `t3d_bookmarks`, this device only.
- **Coordinates:** the place search parses decimal degrees (dot or comma decimals), degrees-minutes and degrees-minutes-seconds with or without ° ' ", N/S/E/W and Norwegian Ø/V / nord/øst before or after, lon-lat order by the letters (or when only that order lands in Norway), Google Maps links and UTM (zone 33 by default). 30 test inputs pass in node; headless: the popup at 1200×800 and 390×640, add / rename / reopen with the raptor layer kept, a DM entry in the picker placing the point.

## 2026-11-28 · Raptor nesting sites: only a forest well below the site counts

Owner: "the raptor layer is shown, but at the end of rendering it seems to be overwritten". At forested inland cliffs the layer showed until the surface model came in, then the tree term took every site: the ledges are 45–60° steps inside 20 m forest, and the trees beside them on the same slope (ground 2–5 m lower) top them by 18–22 m. Two changes:
- **Only a forest well below:** chosen by the owner, a forest counts only when its ground is at least 20 m below the cell (was 1 m).
- **No trees on the cliff face:** the owner's view at 61.578 N, 10.228 E still lost almost everything; the trees that took its sites stood on 47–81° ground (median 67°, 13–24 m "tall") — surface-model readings on the wall, let through because NIBIO's SR16 / AR5 forest covers the cliff too. A counted tree cell must now stand on ground under 40°, inside NIBIO's forest as well. (The 3-D trees keep their NIBIO rule.)

Cells ≥ 50 % (no trees / before / now), headless: the owner's view 1.53 / 0.00 / 0.85 %, another inland cliff 1.32 / 0.00 / 0.60 %, Preikestolen 12.5 / 5.4 / 12.3 %.

## 2026-11-27 · Raptor nesting sites: on top of the other layers, never missing during a redraw

Owner: "make sure the overlay is not overwritten by other map overlays. It seems like that now, using "Kartverket topo" the raptor overlay dissapears as one of the last steps of the rendering process". Two causes:
- **Painted over:** the graded layers were blended early, so NIBIO / CORINE / snow overlays, the 3-D mode's fields, the slope and facing classes, the terrain features and — solid — the cliff drops were painted on top. The raptor colour sits on cliffs, so the cliff drops hid most of it. It is now painted last, over everything but the red level curves and the user's areas (the other graded layers keep their place).
- **A gap while recomputing:** when the trees came in (or a setting changed) the layer was deleted and then recomputed for a few seconds; a repaint in that window (a base map's tiles arriving — the topo map is slow to drape) painted the map without it. The old layer now stays until the new one is ready.

Headless, Preikestolen 1 km, Kartverket topo + cliff drops + slope classes, the layer ticked while the surface model was still being fetched: cells scoring ≥ 80 % that show the raptor colour, before 13 097 / 32 841 (40 %), now 32 224 / 32 841 (98 %), at every 2 s sample from 6 s to 66 s; no errors.

## 2026-11-27 · Trees checked against NIBIO's maps, none on cliff walls (raptor layer and 3-D trees)

Owner: "the "Raptor nesting sites" does not work double check", then "Map data overlays should be used to verify that there are trees. Also when rendering trees the map overlays should be used to detect trees. Currently on steep cliffs trees are shown, this is wrong and should be filtered by eg NIBIO overlays".

What was wrong: the surface model less the terrain reads metres to tens of metres on a cliff wall and at its foot, with no tree there. At Preikestolen (1 km, 1 m) half the cells on 75–90° faces read as trees ≥ 3 m, so the raptor layer's tree term zeroed the walls (mean score 0.014 there; 1 % of the view ≥ 50 %), and the 3-D view drew 6 128 of its 24 390 trees on ground of 60° or more.

Now, for both:
- a crown is measured above the **highest ground within 2 m**, not its own cell (a real tree stands well above the ground beside it, a wall's smear does not);
- trees only where **NIBIO's SR16** has a tree species or **AR5** shows forest; elsewhere (open firm ground, pasture, gardens, bogs) only on ground under 40°; never on water. If neither map answers, the slope and 2 m checks alone apply and the maps are asked again next time.
- The raptor layer's background fetch fetches the two NIBIO maps too before it redraws; its log line says when the trees are in.
- A local variable named `ok` in the tree finder shadowed the new parameter (caught in the headless test).

Preikestolen, same view: 3-D trees 24 390 → 15 900; on 75°+ ground 2 585 → 142, 60–75° 3 543 → 854, under 40° 13 039 → 11 956. Raptor layer: mean score on 75–90° faces 0.014 → 0.40; cells ≥ 50 % 1 % → 7.7 %. A nested 5 km view (1 m centre) works too (the coarse surround without trees). No errors.

## 2026-11-27 · Raptor nesting sites: shown even when the surface model fails

Owner: "The raptor nesting overlay is not shown while it was showing in prior renders. When DOM data is unavalable show warning, but exclude filtering on tree heights" and "any DOM error should trigger a retry later, which should trigger a rerender". The tree term awaited the surface-model (DOM) fetch inside the layer; when Kartverket's height servers stopped answering (seen 10:53 UTC today: both the Geonorge WCS and hoydedata.no timed out), the fetch went through its retry ladder and then threw, and the whole layer was lost. Now:
- the layer is drawn at once without the trees, the legend carrying an orange ⚠ line with the reason (being fetched · could not be fetched, trying again in … · no surface model here · cells over 2 m · outside zone 33);
- the surface model is fetched in the background; when it is in, the layer is computed again with the trees;
- a failed fetch is retried after 30 s, doubling up to 10 min, as long as the view is the same; each attempt redraws the layer (or just its legend reason).

Checked headless with a stubbed fetch that fails once: the layer showed at once (12.7 % ≥ 50 %) with the warning, then "trying again in 30 s", then after the retry the trees were in (9.2 %) and the warning gone; no errors.

## 2026-11-27 · Minimised panel is narrow

Owner: "when left control pane is minimized also minimize the horisontal width … location does not need to be shown when minimized". Minimised, the left column shrinks to the title's 📍 and the ⧉ ? + buttons (310 → 143 px); the place name and coordinates are hidden until it is restored. CSS only (`#side:has(#info.min)`). Checked headless at 1400 × 900 and 390 × 640.

## 2026-11-27 · Raptor nesting sites: new defaults for the two height terms

Owner: "Nye Defaults: Høyde over flat mark 5m (2m feil), høyde over tett skog 3m (1m)". Height above flat ground 50 % at 5 m, softness 2 (was 20 m, 5); height above dense trees 50 % at 3 m, softness 1 (was 5 m, 2). Hover text, help (en + no) and README follow. Preikestolen 1 m: cells ≥ 50 % 0.7 % → 0.8 % (the tree term still dominates).

## 2026-11-27 · Raptor nesting sites: height above flat ground and above the trees

Owner: "a forth filter: number of meters above neighbouring ground that slopes less than 20 degrees. Also a fift filter number of meters above dense trees (dsm dtm?)". Two more S-curves in the product, each with its row in the panel (direction, 50 % point, softness; Defaults and view links as before):
- **Height above flat ground:** the cell's height less the lowest ground under 20° within 250 m (the lowest ground there if none is flat), 50 % at 20 m, softness 5. A square-window minimum (monotone queue), 0.7 s on 2000².
- **Height above dense trees:** canopy = surface model (DOM) − terrain, as for the 3-D trees (reused when they are loaded, else fetched once). In 5 m blocks, dense = at least half the cells 3 m or taller; the clearance is the cell's height less the highest crown within 50 m of a dense block whose ground is lower than the cell, so a forest on the plateau above a cliff does not count; none → full score. 50 % at 5 m, softness 2. Only on the fine grid of 1–2 m views in zone 33; elsewhere left out (the log says so). Skipped where the other four terms are already under 0.5 %.

Preikestolen 2 km 1 m view: the layer takes 2.3 s; ≥ 50 % fell from 12.8 % to 0.7 % of cells. Of the cells that scored ≥ 50 % before, 96.5 % pass the flat-ground term but only 6 % stand 5 m above the trees — a third of them lie under their own canopy (steep forested slopes).

## 2026-11-27 · Ground view: eyes at 2 m, look anywhere

Owner: "the groundlevel view does not allow to look upwards: eyes (viewpoint) should be 2m above ground and tilt of view not restricted". The ground view orbited a point 60 m ahead with the map's tilt limit, so the camera could not go below that point and the view could not turn upward. Now, while standing:
- the eye is 2 m above the ground (was 1.75 m);
- the orbit point sits 5 cm ahead at eye height, so rotating and tilting (drag, ⟲ ⟳ ▲ ▼) turn the head about the eyes, from straight down to straight up;
- dragging still walks as far as before (pan speed scaled), and the eyes are kept 2 m over the ground as you walk;
- the wheel does nothing (the distance is fixed);
- Reset view, Top view, fly, 2D or a link's camera end it, with the orbit point put back 60 m along the gaze. A view link records that point too, since the real one would round onto the eye.

Checked headless (Preikestolen): pitch −85° to +89° by dragging, eye height 2.00 m after looking round and walking, and Reset restores the map limits. Tooltips, help, Norwegian and README updated.

## 2026-11-26 · Raptor nesting sites: the sun per day again

Owner: "sol strålingen skal være snitt per dag". The sun term is the direct sun averaged per day over January–April (kWh/m² per day, day-weighted by month), not the January–April total. The 50 % point of 2 now falls inside the range seen (at Preikestolen the 5th–95th percentile is 0.23–3.44 kWh/m² per day, median 1.94). The panel's unit is kWh/m²/d, in steps of 0.1; the help, the Norwegian text and README are updated. Checked headless: 12.8 % of Preikestolen scores ≥ 50 % with the defaults, 10.3 % with the sun at 2.5.

## 2026-11-26 · Raptor nesting sites: settings panel

Owner: "For those 3 params: add a control setting the limits etc in a subpanel". While the layer is ticked, a panel under its row holds, for each term (Slope, Sun Jan–Apr, Wind exposure), its direction (> scores high above the value, < below), the 50 % point and the softness (10 → 90 % over the point ± 2.2 × softness), plus a *Defaults* button (45° · 2 kWh/m² · 20°; ±4°, ±0.25, ±4°). A change recomputes the layer after 0.3 s, and so does a new wind under Wind exposure. A view link carries the settings that were changed and the wind choice. Help and Norwegian updated. Checked headless: sun at 200 kWh/m² → 14 % of Preikestolen scores ≥ 50 % (21 % at 2); Defaults brings 21 % back; the link includes the change; at phone width each term fits on two lines.

## 2026-11-26 · Raptor nesting sites

Owner: "Make a new terrain feature: indicating S(slope,>45%) * S(sun exposure(Jan-April),>2kwh/m²) * S(wind exposure, <20) where S is an S-function … Call this raptor nesting site (Golden Eagle, Gyr falcon, Eagle Owl in help text)", then "Sun exposure should be energy flux from sun during January->April". A graded layer under Terrain features, 0–100 %: the product of three logistic S-curves, 50 % at each threshold:
- **slope:** 50 % at 45° (degrees, as confirmed), 10–90 % between about 36° and 54°;
- **sun:** the direct sun's energy received over January–April in all, from the sun model, 50 % at 2 kWh/m²;
- **wind exposure:** the Wind exposure layer's shelter angle turned round (how far the ground falls away within 300 m upwind), from the wind chosen there, as confirmed; 100 % below 20°, 50 % at 20°. Changing the wind recomputes the layer.

The colour runs from pale to deep red and grows more opaque with the score, so low values leave the map clear. Help entry (Norwegian too) names golden eagle, gyrfalcon and eagle-owl and the limits: terrain shape only; sun and wind on the coarse grid. `windWeights` / `windMean` were split out of the wind layer so both use the same code. Checked headless at Preikestolen (1000 m): it computes with no errors, 21 % of the cells score ≥ 50 %, and switching the wind from all directions to west recomputes it. As specified, the sun and wind terms barely limit there: January–April sums run 28–413 kWh/m² (5th–95th percentile), so the score is mostly the slope term.

## 2026-11-26 · Speed, stage 2: drawing what is in sight

- **3-D trees in chunks:** the forest is built as a 4 × 4 grid of chunks, each with a bounding sphere of its own trees, and frustum culling is on again (r128's `InstancedMesh` turns it off in its constructor, and culls by one tree's shape alone, which is why it was off). At most 16 × 7 draw calls. Checked headless with 150 000 synthetic trees on Preikestolen (1000 m): from the overview everything is drawn as before (screenshot identical but for 38 anti-aliased pixels); in the ground view 30 of 48 chunks are in sight, 22.8 → 15.1 M triangles a frame, 9.1 → 6.3 s a camera-only frame in software rendering.
- **Shadow-map size from the view:** a shadow pixel as fine as the terrain mesh's vertex spacing (the mesh is what casts; the normal map's detail casts none), 1024² … 4096²; still 4096² over the 3-D trees (recomputed when they come or go). The usual 1 m views now use 2048² instead of 4096² — a quarter of the GPU memory (4096² was 128 MB with its depth buffer) and of the fill cost when shadows are redrawn. Screenshot with the sun on: 0.27 % of pixels differ slightly along shadow edges, not visible side by side.
- *Not done:* chunks far from the camera dropping their shadows — that would tie the shadow maps to the camera and undo the shadow caching (they are drawn only when the scene changes).

## 2026-11-26 · Speed, stage 1: same output, less waiting

From the second review and the plan (owner: "make a plan to improve the code, focusing on efficient clean implementation and speed" → "execute stages in order"). Every change gives identical results, checked headless (Preikestolen at 500 / 1000 / 1500 m and a fetched 1 m + 10 m view at 5 km): the height grids, the cliff classes and the percentiles have the same checksums before and after, the screenshots are identical, also after the cliff layers are painted.
- **Cliff drops:** each cell's steepest step up and down is found once (two byte arrays), and the walks along a face follow those instead of searching the eight neighbours at every step from every cell — 1.9 → 0.16 s, 5.3 → 0.59 s (2000²).
- **Percentiles** (colour ranges, sun thresholds, wind legend): quickselect on a typed copy instead of sorting every cell — 3 percentiles of 9 M cells 9.7 → 0.22 s. NaN cells are left out (before, a NaN in the sort gave an undefined order; only the wave-exposure layer has them).
- **Fetching from Kartverket:** three tiles at a time instead of one by one, kept in the plan's order; one shared wait when both servers ask for a pause. 13 tiles (5 km mixed view, nothing in the cache): 32 → 17 s. The surface model for the 3-D objects is fetched the same way.
- **Reading the grid:** each tile's columns are looked up once and the rows loop only over the columns the tile covers. Measured: no real change — the time is in decoding the GeoTIFF, filling and smoothing, not in this loop.
- **Repainting the map:** the terrain's texture is kept and only its picture swapped, no new texture and no shader rebuild (68 → 50 ms at 1000², otherwise within noise).

## 2026-11-26 · Performance review: shadows drawn only when the scene changes

Owner asked to check four common terrain-rendering costs against the viewer:
- *Per-frame grid rebuilds* — not the case: each grid's mesh (indexed `BufferGeometry`, ≤ 1000² vertices, a normal map carries the finer detail) is built once per view; exaggeration is the world's `scale.y`; nothing rebuilds geometry per frame.
- *Procedural noise on the main thread* — only at build time (the water ripple map, 512², once per session and cached; the colour patches and tree lumps once per build), never per frame; the terrain itself is measured data, not noise.
- *One dense mesh / LOD* — already two levels: a fine centre and a coarse surround, each capped at ~1000² vertices, a handful of draw calls (trees are instanced). Chunking with frustum culling would help a little in the ground and fly views only; not worth the rewrite.
- *Garbage in the render loop* — rendering is on demand (a frame only when something changed); the orbit and fly steps allocate nothing worth mentioning.

The real per-frame waste found: three.js redrew the sun's shadow maps (4096², the whole terrain, a second light for the fine centre) on **every** frame of an orbit or a fly-through, though they depend only on the scene. `renderer.shadowMap.autoUpdate` is now off: camera-only frames (`draw(true)`: the orbit controls, the fly step) reuse the maps, every other `draw()` marks them stale, and both passes redraw them when stale. Checked headless (Preikestolen): screenshots identical before and after orbiting with reused maps; software rendering is fill-bound, so the saving barely shows there (1780 → 1758 ms a frame) — on a graphics card it removes one or two whole-terrain passes (and the trees') per frame.

## 2026-11-26 · Log: the ⚠ count filters

Owner: "on the log-bar: make the \"!\" errors clickable thus showing only the messages that produced them". The ⚠ count in the log bar is a button: a tap opens the log showing only the amber and red lines (skips, failures, errors), lit while it filters; a second tap shows every line again; Clear resets it. The no-graphics-acceleration warning now counts as one of them. Checked headless: 4 lines → 1 shown → 4 again.

## 2026-11-25 · Warning without graphics acceleration

Owner: "if no GPU accelerated web browser render is not available show a warning message when page opens". At open the viewer tries a WebGL context: none → *No 3-D in this browser* (WebGL off or missing); a software renderer (SwiftShader, llvmpipe, Microsoft Basic Render, or a context refused with `failIfMajorPerformanceCaveat`) → *No graphics acceleration* — the view will be slow, with how to turn hardware acceleration on (Chrome/Edge: Settings → System) and the renderer's name. An amber box at the top with ×, also written to the log; Norwegian in i18n-no; the test contexts are released at once (iOS caps them). Checked headless (SwiftShader): the box shows, in Norwegian, within a phone-width screen.

## 2026-11-24 · Height server: automatic fallback

Owner: "3d viewer: fall back automatically to other tile server, høydeserver". A terrain or surface-model tile that the chosen **Map → Height server** does not deliver (no answer, an HTTP error, an incomplete or unexpected reply) is asked from the other server at once — Geonorge WCS ⇄ hoydedata.no — and the server that delivered becomes the Height server for the rest of the session (logged; the saved choice `t3d_srv` stays for the next visit). Only when both fail does the 1 … 60 s backoff wait and try the pair again; the final error says both servers fail. "No data here" from one server is checked with the other (Geonorge answered its 2026-11-12 outage with HTTP 404), and a tile cached from either server is reused. Plan and surface-model tiles now carry their box (`q`) and the URL is built per server (`tileUrl`). Tested headless with each host blocked in turn: the tile arrived from the other server and the selector followed.

## 2026-11-22 · Quieter defaults

Owner: "Let smooth terrain, centre & circles, Bold markers and 3d trees.. be off by default." *Smooth terrain* and *Centre & circles* start unticked (a view built from the map no longer sets σ 1.5 m for 1 m data; a scene folder's own `sigma` still does). *Bold markers* and *3-D trees, buildings, fields and water* were off already and stay so. Links record only what differs from the defaults, so an older link made with these on by default now opens with them off. README.

## 2026-11-20 · iPhone (Safari)

Owner: "3d viewer does not work well on iPhone (safari) please fix it so it behaves like on chrome in android" (iOS 15/16: controls beyond the screen, building a view not quite working). Layout: the page is pinned to the visible area (`body` fixed to the viewport, so iOS neither scrolls it nor lets it slide under the toolbar), `vh` heights use the real visible height (`--vh` from `innerHeight`, set on resize and after turning the phone — iOS counts `vh` with its toolbar hidden), no text inflation in landscape, and on iOS only the fields get 16 px text so Safari does not zoom the page into them (which left the controls off screen). Building: the map mosaic is kept to 256 tiles (4096² px, iOS Safari's largest canvas; it was up to 300), and throw-away full-size canvases (the NIBIO/CORINE/snow layer reads, the tile mosaic, the overlay passes, the replaced terrain picture and the last view's pictures) are emptied at once — iOS caps all canvases together and frees them only when collected, after which a new canvas silently fails. Chrome unchanged (compared headless at 390 × 664, before/after identical; four base maps repainted in a row). Not tested on a real iPhone.

## 2026-11-20 · Less black at the birch foot

Owner: "There should be less dark at the foot of the birch trees". The black fissured foot of the birch bark covered the lowest 12–34 % of the trunk; now 4–13 % (its ragged edge a gentler random walk), with fewer and smaller grey plates and shorter fissures kept to that band, and the lenticels reaching down to it. README.

## 2026-11-19 · Fly-through

Owner: "in 3d viewer add flythrough mode (w s a d control, +- changes height)". A ✈ button in the control column: the orbit controls rest and the camera flies at a height above the ground, following it (smoothed, never below 1 m). W S forward/back, A D sideways (W A S D by key position, any layout), + − (also = _, PageUp/PageDown, the wheel) climb and sink at 0.9 × the height per second, ← → turn, ↑ ↓ look up/down, a drag looks round, Shift ×4. Speed 0.7 × the height per second, at least 6 m/s. It starts at the camera (above 300 m it drops to 120 m, looking a little down); a HUD on top gives the height. The orbit point is kept 100 m ahead, so the address bar and links carry the flown view; Esc, ✈ again, any other control button, Ground view or a new terrain lands it as an ordinary orbit view. Help (EN/NO), README. Tested headless (W, +, −, ←, D, Esc).

## 2026-11-19 · Log folded by default

Owner: "By default the log area at the bottom of screen should be minimized." The Log bar starts folded on every screen (it opened on a PC before); a hand-made open or fold is remembered under a new key, `t3d_log` — the old `t3d_logopen` was written at every start and so held the old default, it is removed. README.

## 2026-11-19 · Irregular water

Owner: "The rendered water is too regular, make it more irregular but still a bit shiny". The water's normal map was three sine swells repeating every 40 m — a grid of identical glints toward the light. Now (`waterNormals`) a tileable fractal noise: value noise on wrapping lattices, five octaves, each stretched a little across the wind and some turned 90°, its slopes the normals, repeating every 90 m; the finest octave kept faint so it does not shimmer at a distance. The colour wanders in large faint patches (`wNoise`, two octaves ≈ 260 m and 90 m, ±14 %), on lakes, sea and the river ribbons. Shininess 140 → 110 with stronger ripples (0.4 → 0.55): the glint breaks into irregular glitter. Before/after compared headless on the Jæren coast.

## 2026-11-19 · Birch bark

Owner: "birch should have black dots (non-regular) on the stem. look at some images to make this right. just white is no good." After silver birch (Woodland Trust, first-nature: white papery bark with black diamond-shaped marks and horizontal lenticels, black and rugged at the base) the broadleaf trunks get a bark texture painted once on a 256 × 1024 canvas (`birchBark`, fixed seed, wrapped round the trunk without a seam): off-white with faint peeling bands, 260 short dark horizontal lenticels, irregular black diamonds and patches, branch-scar chevrons over a dark eye, and a black fissured foot (its upper edge a random walk, grey plates between the furrows). Birch trunks are their own instanced mesh (8 sides), the spruce and pine trunks keep their colours. Help (EN/NO), README.

## 2026-11-19 · More realistic trees

Owner: "in the 3d view make the trees more realistic". The crowns were a 7-sided cone, a 20-face blob and an 80-face ball in one flat colour each. Now (`treeGeos`, made once): spruce a narrow cone of four drooping tiers, flat-shaded, dark under each tier; pine a long orange-barked trunk under a flat crown of two or three bumped, squashed lumps (the umbrella of an old pine); broadleaf — in Norway mostly birch — a white trunk under a lumpy ovoid (a noise-bumped sphere and two side lumps). Pine and broadleaf come in two variants; every tree varies in width (±15 %), hue, saturation and lightness, and leans up to 2° (pine 4°); a vertex shade darkens each crown low and inside. Every tree has a trunk now, coloured by species. About 120 triangles a spruce or birch, 60 a pine (was 14 / 20 / 80). Help (EN/NO), README.

## 2026-11-19 · 1 m means 1 m cells; adaptive cells optional

Owner: "10m tiles should be treated the same way as 1m tiles … maybe make an adaptive tiling mode as well. But when user selects 1m in center that part should be 1m tiles not eg 2 or 3m tiles." The 2, 3 … m tiles were never separate data: the WCS resamples the one 1 m model to any size, and the viewer asked coarser cells so a grid stayed ≤ 3000² (a 3.6 km Lofoten centre came as 3 m tiles), while the 10 m surround of a view past 7.5 km was drawn at 20 m. Now, by default, the 1 m centre / view is fetched and drawn at 1 m, its radius capped at 1.5 km (3000²), and the surround keeps its 10 m out to 15 km (≤ 3000²). **Map → Adaptive cells** (`t3d_resad`, `1=resAd` in a link; a link decides it for the receiver) restores the old reach: 1 m to 5 km on ⌈2R / 3000⌉ m cells, surround ⌈2R / 1500⌉ m. The Data line names the grids when they are coarser than the model. Saved folders keep their own radius. Tested headless: Lofoten link r=3600 r1=3600 → 16 × 1 m tiles, 1 m grid of 3000² at 1.5 km, surround 10 m; with `1=resAd` → 64 × 3 m tiles, 3.6 km; 15 km view → surround 10 m (strict) / 20 m and a 4 m centre at 5 km (adaptive). Help (EN/NO), README.

## 2026-11-19 · A photo's own sea is left to the photo

Owner: "Do not fill ocean cells when areal/satelite cells are available". Two things still covered a photo base map's real pixels over water: the 3-D objects' water surface (lakes and sea from AR5, coloured shallow → deep) and the grey hatch of cells without DTM. `drapeTiles` now keeps which cells the photo really shows (`known`, before `photoFill`); `waterMesh` leaves those cells out and `waterSync` rebuilds the water when the base map changes (back to the full surface on a map); the hatch skips them. The OSM river ribbons stay. Tested on a Jæren beach with 3-D objects: water 692,540 triangles on the topo map, 0 on Esri aerial (the photo covers the whole view), the sea shows the photo.

## 2026-11-19 · Photo gaps filled smoothly, the sea included

Owner: "when using satelige imagery as overlay do so for ocean as well. Missing tiles should be 2d bezzier interpolated from the known ones outward". Sentinel-2 / Landsat (HLS) leave the open sea and what lies outside the pass empty — no tile or a transparent one — and the mosaic's grey fill showed through (45 % of a Jæren coast view). For a photo base map (satellite, Esri aerial, Wayback) the mosaic now starts transparent, the drape keeps the alpha, and `photoFill` fills every uncovered pixel by pull-push: a pyramid of weighted 2 × 2 averages, then back down, each level's missing share sampled from the coarser one with a cubic B-spline — colour flows smoothly outward from the coast and the pass's edge, known pixels untouched. The log reports the share filled. Synthetic check: known pixels unchanged, no gap left, largest step 1–4 levels; 35 ms at 400², 1.1 s at 3000². In-app help (EN/NO) and README.

## 2026-11-19 · The camera always in the link

Owner: "Also the viewpoint and zoom level should be params". `c=` (camera position and target, metres from the centre — viewpoint, direction and zoom in one) was written only once the camera had left its start position, and that start is framed to the screen's shape, so a phone opened a PC's link at another view; now it is always written. A link that ticks the 3-D objects on a view coarser than 2 m kept its camera only until the rebuild: the link's camera is now put back before the layers start, and objOn carries it into the rebuild. Tested: wheel zoom + rotate → address bar → a fresh browser at the same camera; `?…r1=3500&v=1=lyObj;c=900,2500,1800,0,20,0` → rebuilt at 2 m with the same camera.

## 2026-11-19 · One link for the whole view

Owner: "Make sure the full selection of settings, params in the 3d viewer are coded in the URL params so that sharing links generate the same view at the receiving end". ⧉ already carried `v=` (ticks, base map, height ×, smoothing, wind / snow / sun choices, hidden classes, viewshed, flat map, camera); **Share…** carried only the terrain and the time. Now both use one `viewLink()`, and `v=` also holds the Wayback photo (`wbSel`, shown at once on the receiving side instead of after its ~3 min search for older photos), the satellite photo (`satSel`), the weather-map date (`wxDay`), the red levels (`levels`, `/`-separated) and overlay files switched from their default (`f=name~0|1`). My points in view go into `#pts` when that layer is shown (Share… and ⧉ only; the link's own points only if shown). The address bar follows the view (`urlSync`, 1 s after a change, after the busy overlay). Tested headless: sender → link → a fresh browser profile gives the same `viewState()`, camera, photo and points; a link with `1=lyObj` builds the 3-D objects.

## 2026-11-19 · All-sea tiles read; the 3-D objects tick rebuilds a too-coarse centre

Owner, a Lofoten view (`?lat=68.34046&lon=16.11694&r=3600&res=n&r1=3600`): "When turning on rendering of 3-d trees etc, it fails", the log full of "Offset is outside the bounds of the DataView" on the 3 m centre tiles. A tile that is all sea comes from the WCS with every block left out (1,207 bytes, all byte counts 0); `sparseFix` sized its zero block by the largest stored block — 0 — so it padded nothing and every read ran off the end (mixed tiles worked). The block is now the full raw size (tile width × length × bytes per sample). And the tick refused: a 3.6 km 1 m centre is 3 m cells, the objects need ≤ 2 m. A view built from the map (`WCSV.src === SRC`) is now rebuilt with its 1 m centre at 3 km (2 m cells) and the objects follow; a view from a folder keeps the message. Tested on that link: no unreadable tile, the rebuild, 32,053 trees and the water (all three Overpass servers failed that minute — 502, 504, no answer in 90 s — and the log says so).

## 2026-11-19 · The log docked at the bottom; trees etc. off by default

Owner: "At bottom of screen show a detailed log with all timings, skipped downloads etc w reasons. Make the log collapsible and scrollable...". The scrolling log in the busy box (PC only, cleared per job) becomes a **Log** bar docked at the bottom on every screen, kept for the session (newest 2000 lines): ▸/▾ folds it (folded = the newest line; open at first on a PC, folded on a phone, remembered as `t3d_logopen`), it scrolls (follows the end only while at the bottom), Copy and Clear. Each line: clock · `+s` since its job began (a job = one stretch of the busy overlay, closed by *Done in* / *Stopped after*) · text · the step's duration once the next one comes. Amber/red and counted (⚠ n): skips and failures by their wording, `wcsFetch`'s no-data / no-coverage answers (now logged with the reason), every `console.warn`/`console.error`, and the status line (`#dsrc`, read in English) when a layer service fails. `wcsGather` logs its plan (to fetch / in hand / known empty) and names each tile before it is fetched, so the time after a line is that tile's. Panels, the right buttons (which now wrap into a second column when the log leaves too little height), the flat map, the pick bar and the busy box keep clear of the bar via `--logh`. Norwegian entries added.

Owner: "Default in 3d viewer should not render trees etc just use dtm w overlay map". The *3-D trees, buildings, fields and water* tick is no longer remembered (`t3d_obj` removed): every visit opens with the terrain and the base map; a tick lasts the session.

## 2026-11-18 · Cut-short tiles: found, fetched again, never fatal

Owner: "im getting 'Stoppet: Offset is outside the bounds of the DataView' not sure why". geotiff.js says exactly that when a tile's block lies past the end of the file — a tile cut short. A download that ends early still begins "II", so `wcsFetch` accepted it and cached it, and every later read of that tile threw (the likely cause of the earlier halt on "Reading the centre…" too). `tiffWhole(blob)` checks that every block the TIFF lists (offset + byte count; empty sparse blocks allowed) lies inside the file: a cached copy that fails is deleted and fetched again ("the stored copy is incomplete — fetching it again"), a fresh one that fails counts as a failed try and is retried ("sent an incomplete tile (n bytes)"). `makeGrid` catches a read that throws anyway and skips that tile with its reason in the log; its ground is filled like any missing tile. Tested headless: a real 1 m tile cut to 60 % and planted in the cache gave this exact error when read, was refetched whole (4 195 951 bytes) and replaced in the cache; fed to `makeGrid` it was skipped, not fatal.

## 2026-11-18 · Stops say so; OpenStreetMap step by step

Owner: "The fetching is stopping on 'Leser sentrum', also Fetching buildings from open streetmap seems slow, make sure to show more detailed progress...". Not reproduced here (a 12 km view with a 5 km 1 m centre read all 133 tiles in 68 s), but the overlay had no way to say it had stopped: anything that threw left its last line standing. Now an unhandled error or rejection while the overlay is up turns it into a red **Stopped: <why>** with the log above it and a × (`busyFail`); `busy(false)` leaves it, the × or the next job clears it. `makeGrid` names each tile in its line (tiles carry `name`) and skips a tile whose decoding has not settled in 60 s, saying so ("not read in 60 s — skipped"); its ground is filled like any missing tile. OpenStreetMap (`osmFetch`): which server is asked, the seconds while it searches (Overpass sends nothing until its query is done — 34 s for a 1.2 km Oslo centre), the MB as they stream in, an HTTP error or 90 s timeout and the next server tried, then "N buildings, M waterways"; `buildingMesh` is stepwise with "Raising the buildings… n / N". The log updates a line in place while only its percentage, seconds or MB move. The bar gives the OpenStreetMap step 22 % (was 12) — the surface model 0–45 %, reading 45–50. Norwegian for the new phrases.

## 2026-11-18 · Water without the moiré

Owner: "The rendering of water on 10m tiles seems to be off, creating moire patterns". Reproduced on a 1 m centre (1.5 km) in a 10 m surround (5 km): the lakes were drawn as runs along each row, each run with its own corner colours and widened 0.3 cell into its neighbours — on a wide view's coarse steps (5 m) the overlapping strips showed as bands, and the ripple map's finer swells shimmered into fine stripes. Now `waterMesh` draws lakes and sea as one indexed grid of step-sized squares with shared corners (no overlap, no seams, the shore-distance colour continuous across rows) and returns a group: that grid plus the OSM ribbons, one material. The ripple map keeps its three long swells (the two finest went), at full anisotropy and a gentler normal scale (0.4). Checked headless on the mixed view and the 600 m 1 m view at Sognsvann.

## 2026-11-18 · A scrolling log under the progress bar on a PC

Owner: "On pc browser, show more of the log when reading tiles and map overlays, make it a scrolling window so user can read log". On a wide screen without a touch-only pointer (`LOGPC`: ≥ 700 px, not `pointer: coarse`) `busy()` also writes every step into `#busylog` under the bar: the time, then the step; a new line per step and per tile, a line updated in place when only its percentage moves (`busyLog`), at most 400 lines, started afresh with each job. It is scrollable (the overlay is otherwise click-through) and follows the newest line only while it is scrolled to the bottom. The box widens to 620 px and sits above the side panel while the log shows. The terrain and surface-model fetch lines name their tile (`E255_N6655_1m.tif`, "(no data)" where the server has none; Norwegian "(ingen data)"). Phones unchanged. Checked headless at 1100 × 750 on a 16-tile 1 m view.

## 2026-11-16 · Water in a water colour

Owner: "3d terrain view should when 3-D trees, buildings and fields is ticked on show lakes and rivers in a nice water color". The water was there but one flat slate blue, the sun's glint lost on a mirror-flat surface. Now `waterMesh` colours per vertex by the distance from the shore (`shoreDist`, a two-pass chamfer over AR5's water cells): turquoise at the edge deepening to blue 40 m out (runs cut every 8 steps so the colour can change along them); rivers and canals from OpenStreetMap a mid tone, streams and ditches the shallow one. A generated, tileable ripple normal map (`waterNormals`, five sine swells, 256 px, repeating every 40 m) breaks up the highlights. Help and Norwegian follow. Checked headless at Sognsvann and on Mesnaelva in Lillehammer.

## 2026-11-13 · One progress bar through the 3-D build

Owner: "When building the 3d features, include a progress bar". The 3-D objects' build had a bar only between surface tiles (a 1 m tile takes 12–20 s, so it sat still) and none for the later steps. Now one bar runs 0–100 % through it all: `busy()` maps each step's 0–1 onto its slice when `bSpan` is set (surface tiles 0–55 %, reading them 55–60, OpenStreetMap 60–72, SR16 72–80, AR5 80–88, tree tops 88–96, meshes 96–100; a step without its own fraction holds the bar where it is, so a retry line never sends it back). `wcsFetch(it, onBytes)` streams the reply and reports the bytes in; the servers send no Content-Length, so `domGrid` measures against the tile's known size (4 × cells², float32). The slice belongs to its run (a cancelled build never leaves it set). Tested headless on a fresh 600 m view (4 tiles): 38 steps, never backwards, cleared after.

## 2026-11-13 · Water in the 3-D mode; Render beside it; narrower side panel

Owner: "Move the render button next to 3-D trees, buildings and fields. Also make the side panel more narrow and wrap text to avoid horizontal scroll bar. Also shorten the map: satellite text", then "Add water rendering for rivers, lakes etc." **Render** moved from the Data section to the 3-D toggle's row under Map. The side panel is 310 px wide (was 380); rows in it wrap and labels and selects shrink, so nothing scrolls sideways (checked headless with every section open: no element past the panel's edge). The map choice reads *Satellite, recent (NASA)*. **Water** (`waterMesh`): AR5's *Fresh water* and *Sea* cells as a flat glossy surface 0.15 m above the DTM's water level (the sea at 0 m where the DTM has none), merged into runs per row and overlapped 0.3 cell so no seams show; OpenStreetMap waterways (river 8 m, canal 6, stream 2.5, brook 2, ditch / drain 1.2 wide) as ribbons 0.3 m over the ground, fetched in the buildings' Overpass request; no tree tops on water (a power line over a lake stood as a row of trees). The toggle reads *3-D trees, buildings, fields and water*; hover says *Water (AR5)*; help and Norwegian follow. Tested headless at Sognsvann (600 m): 13 644 trees, 5 buildings, the lake, 37 streams.

## 2026-11-13 · 3-D trees, buildings and fields

Owner: "In the 3d terrain viewer introduce a true 3d rendering mode of the terrain: from the selected overlays for trees, their height and types, if possible other types of nature and buildings etc as well, fields etc generate 3d renditions." Plan approved with the surface model. **Map → 3-D trees, buildings and fields** (`lyObj`, `t3d_obj`): the fine grid's DOM tiles (`NHM_DOM_25833` from the chosen height server, `dom_E…_N…_<c>m.tif`, same cache and retries; `makeGrid(…, raw)` reads them) less the raw DTM = heights above the ground (0–60 m). Tree tops = local maxima ≥ 2.5 m of the 3 × 3-smoothed heights within 1 + 0.08 h m, off building cells and not flat around (a roof); species from SR16 `SRRTRESLAG` (fetched whether ticked or not); four instanced meshes (spruce cone, pine and broadleaf crowns, trunks), ≤ 250 000 nearest the centre, colour jittered, casting shadows. Buildings: Overpass outlines (ways and multipolygon outers), walls and a flat roof at the median measured height (OSM height / levels otherwise), cached per area. AR5 `Arealtype` shades the ground (`fieldPaint`). Hover line, attribution, status line, help entry and Norwegian strings. Only for cells ≤ 2 m in UTM 33. Tested headless on a 600 m farm-and-woodland view north of Oslo: 2810 trees (895 spruce, 356 pine, 1559 broadleaf), 14 buildings.

## 2026-11-12 · Height server: Geonorge WCS or hoydedata.no; clearer fetch errors

Owner: "the 3d_terrain generator viewer seems to get errors now: 'Terrain tile E263_N6657_1m.tif: Failed to fetch — retry in 32 s'" — Geonorge's height WCS was down (GetCoverage 404, GetCapabilities a Tomcat 500 on every `wcs.hoyde-*` service), and its error replies carry no CORS header, so the browser reported only "Failed to fetch". Then: "do 2 and 3, give user choice to use the hoydedata.no server". **Map → Height server** (`srvSel`, remembered as `t3d_srv`) picks Geonorge WCS (default) or hoydedata.no's ArcGIS ImageServer `NHM_DTM_25833` (`exportImage`, same bbox and size, Float32 TIFF, `noData=0`). The retry line and the final error name the server ("Geonorge WCS is not responding", "hoydedata.no answers HTTP 500") and point at the switch; a 4xx from hoydedata.no is a failure, not "no data here" as it is from the WCS. The view's source line names the server used. Help entry and Norwegian strings follow. hoydedata.no was down too at the time (ArcGIS "Could not access any server machines"), so its tiles are untested against a live reply.

## 2026-11-02 · README: the Python scripts at a glance

Owner: "Make a readme overview of all the python scripts in the repo, explain what they do and where results are used and when they were last modified in a table." A table of the six Python files (`viz3d.py`, `rewrap.py`, `lib/config.py`, `lib/dtm.py`, `lib/habitat.py`, `lib/__init__.py`) with what each does, where its output goes and its last commit date, before *Layout*.

## 2026-11-02 · Picker bar slimmed; the model chosen under Map

Owner: "In the 3d viewer, the search pane in 2d map is too large. Put help text behind a '?' Also keep resolution default to 1m + 10m (1m up to 5 km) and remove selector. Instead include a selector in settings(map) for the various resolutions." The picker bar keeps the search box, the view radius and Build; its instructions sit behind a **?** beside the × (the `?` popup, now above the picker). The *Terrain model* select moved to the **Map** section (`resSel`, remembered on this device as `t3d_res`): *1 m centre + 10 m around* to begin with — the 1 m detail reaches 5 km, so it is the whole view up to that radius; the inner frame's white handle still narrows it — then *1 m* and *10 m* alone. A 1 m radius dragged past 5 km still flips the setting to the mixed model. The terrain popup's model select is preset to the Map choice. Help entry, dictionary and README follow.

## 2026-10-31 · My location: a watch with its own deadline

Owner: "In 3d viewer it seems gps location is not working". The ◎ called `getCurrentPosition` with a 20 s timeout; on a device without a position source (and when the permission prompt is dismissed) Chrome never calls back — not even the timeout — so the button stayed lit and nothing was said. Now `watchPosition`: the first (network) fix is taken after 4 s, or at once when within 30 m, and the viewer's own 20 s timer ends the wait with *No location fix — is location switched on for the browser?*; a second ◎ while in flight is ignored; the note shows the accuracy while GPS refines. Norwegian string added; README.

## 2026-10-29 · Sun section closed at first

Owner: "Note that 'Sun' should be collapsed by default". The *Sun* section no longer carries `open`; every section starts closed (Data opens itself when it has something to say).

## 2026-10-29 · Fixed light from the south, the default

Owner: "Default for 'Sun' should be 'Fixed light'. When fixed light: do not show controls for data, and time. Also the fixed light should be from south, not North-west". The light-mode select lists *Fixed light (S)* first (the default, so links encode only the sun mode); `updateSun` lights from azimuth 180° at 40° and hides the Date, Time and Now / ▶ Day rows while fixed. Help, dictionary and README follow.

## 2026-10-29 · One flag, a toggle

Owner: "Make the flags a toggle: when norwegian text is showing show the British flag and vice versa. Do not use space by showing both flags." One button (`langBtn`) holds both SVG flags and shows the one of the language a click switches to (`.langs.no` shows the British flag, `.langs.en` the Norwegian); `setLang` sets the class and the tooltip. Help and README reworded.

## 2026-10-29 · DTM derived: one large help popup

Owner: "For 'Avledet fra DTM' question mark include all the overlays in a large popup, with sections describing each. (and remove the question marks on the individual question marks for the DTM fields)". `qOpen("dtm")` now fills a centred, larger `#qpop.big` with the DTM note followed by one section per DTM-derived overlay in the subpane's own row order (`FEAT_HELP` entries whose toggle sits inside `#dtmSec`, cliff drops included); `helpUI` adds no ? to those rows any more. README.

## 2026-10-29 · NGU lime content of the bedrock

Owner: "There are NGU mineral maps showing calcium rich minerals etc, those are preferred." A third NGU group, **Lime content of the bedrock** (`ngu_k`, `BerggrunnOkologiWMS`): *Kalkinnhold_N250* — the lime gradient of the main rock types in five classes (very lime-poor … very lime-rich, NiN's KA) — and *Ultramafisk_N250* (ultramafic rocks); placed first of the NGU groups. Classes from the service's style sheet (`NB_EN` gives them English), feature info by GML (`kalkinnhold_tekst`, `hovedbergart_tekst`, `tegnforklaring`). Help entry, dictionary entries, README. (NGU's industrial-mineral deposit layers — limestone, dolomite — are point symbols without fills in the style sheet and were left out.)

## 2026-10-29 · ? popups, Norwegian default, flags

Owner: "All questionmarks should show show a separate window popup. Default Language should be norwegian (statefull between loads), instead of Norsk/English show Norwegian and British flag." Every **?** (the feature rows, the data groups, the DTM derived heading) now opens `#qpop`, a small panel beside the button with that entry alone (title, text, assumptions; × to close) — `qOpen`; the DTM note's hover tip is gone. `LANG` starts as "no" unless `t3d_lang` says otherwise. The language select is two flag buttons (inline SVG, the active one lit). Help entry and README updated.

## 2026-10-29 · English / Norwegian

Owner: "add a locale choice English or Norwegian where all menue texts explanations and buttons etc are translated." A *English / Norsk* select in the first button row (`setLang`, localStorage `t3d_lang`, the browser language at first). The code and markup stay English; the JSON block `i18n-no` in the template holds the English → Norwegian dictionary (~1,200 UI strings and the whole help entries). `T(s)` translates whole strings (the help, the feature explanations, the DTM note — `helpRender` re-renders on a switch); everything else is translated in the DOM as it is written: a MutationObserver on the body runs `trTree` over added nodes, changed text and `title` / `placeholder` attributes — the trimmed text as a key, else one regex over every plain key (longest first) replaces the phrases inside composed lines ("844 m a.s.l. · slope 11° …"). The English of every node is kept in a WeakMap so switching back works. Help entry *Language*; README.

## 2026-10-29 · My points → KMZ

Owner: "add a function for creating kmz files: adding points by clicking on 3d view. Notes include overlay values, in addition to user entered note. A button on the side-pane allows saving a named file. Make sure the point list is kept in local storage, and available on each loading of the webpage. Entered points should be shown in both 3d view and 2d view(map). Remember that a button should be available for clearing the stored points. (after saving ask user if entered points should be cleared)". The point popup gets **Add point** (name + note form; `myAdd` writes the hover text at the point — `tipText`, the plain-text twin of the new `tipHtml` — into the note) and, on one of these pins, **Delete point**. `myPts` lives in localStorage `t3d_mypoints` as lat/lon; in `build` the ones inside the view join `S.pts` (src `__mine`, magenta), so the pins, the flat map's marks, the Map-section row ("My points") and the pin hover all come from the existing file-point paths; the pin block of `build` is now `pins()` so a change redraws the pins alone. A new side-pane section **My points** shows the count, takes a file name and saves a KMZ (`myKml` → `zipOf` → `saveFile`; description = note + values + time, `color` in ExtendedData, an IconStyle colour), then `confirm`s clearing; **Clear** confirms too. Help entry, README.

## 2026-10-29 · CORINE below Selected nature types

Owner: "Move the 'CORINE' overlay in 3d viewer below 'Selected nature types'". The CORINE rows (`clcRow`, `lgClc`) are moved under the *Selected nature types* group once the data groups are built, so the order is DTM derived · NIBIO · Environment Agency · CORINE · NGU · Weather. README updated.

## 2026-10-29 · Every overlay in the hover text

Owner: "make sure all overlays at a point are showed in the hover window". `tipXY` now also writes the *Slope* overlay's NVE class (or "below 27°, not painted") and the *Facing* overlay's direction class (or "slope below 15°, not painted"), with "(hidden)" when the class is switched off in the legend; `nbAt` says "here" for any data layer whose class table could not be read (before only MIS did, so such a layer was silent). The other overlays (CORINE, NIBIO, Environment Agency, NGU, weather, masks, graded layers, wind, sun) were already listed.

## 2026-10-29 · DTM derived subpane closed at first, state remembered

Owner: "Let 'DTM derived' features subpane be collapsed by default … make the open/closed stateful (default=closed)". The *DTM derived* group no longer starts open; its open/closed state is kept in the browser (`t3d_dtmopen`) and restored on the next visit. README updated.

## 2026-10-29 · Weather subpane

Owner: "Move snow, temperature and percipation toggles under a subpane 'weather'". The four seNorge layers (snow depth, snow days, precipitation and temperature over 7 days) sit in a collapsible *Weather (seNorge)* group like the NIBIO and Environment Agency groups, closed at first, with a help entry.

## 2026-10-29 · NGU bedrock and superficial deposits

Owner: "Also a mineral type overlay would be nice, ngu has those". Two map-filling groups from the Geological Survey's MapServer WMS (`geo.ngu.no`, the same conventions as NIBIO's: style sheet → classes, GML feature info, EPSG:25833, CORS): **Bedrock (NGU)** — main rock types from the compiled map (it draws nothing finer than 10 m per pixel, so it is asked for at 10 m/px like MIS and scaled up; a tap asks the local 1:50 000 and regional 1:250 000 maps instead, since the compiled layer is not queryable), the local map where it exists, the 1:250 000 map, age of formation and tectonic division; **Superficial deposits (NGU)** — deposit types, and the detailed map where one exists. Class names come from NGU's rules with the "123 - " code dropped; the common rock and deposit names are shown in English (`NB_EN`), the rest as served. One filling layer at a time, 55 %, legend / pointer / tap as before; "© NGU" in the attribution. Two generalisations for it: a layer's 4th member marks it coarse, its 5th names the layers a tap should ask; `nbClasses` asks the group's own URL for its style sheet (it had asked NIBIO's host for every group). NGU's metal, natural-stone and gravel services answered with MapServer errors and were left out.

## 2026-10-29 · seNorge weather: precipitation and temperature over the last 7 days

Owner: "add also the seNorge overlays: nedbør siste 7 døgn, temperatur siste 7 døgn" / "If no 7 day is found (i see it as an option in map) then go for 3". NVE's grid service (the snow layers' source) has no 7-day precipitation or temperature layer — senorge.no's own code maps its "Nedbør siste 7 døgn" and "Temperatur siste 7 døgn" to `rr_seNorge7daysRr` and `tg_seNorge7daysTg` on **MET Norway's WMS** (sla-victoria.met.no; EPSG:25833, CORS, a daily time dimension since 1957 ending yesterday). Two layers in the seNorge section: *Precipitation, last 7 days* (classes from under 0.1 mm to over 300 mm) and *Temperature, last 7 days* (under −20 °C to over 20 °C), sharing one date box (the last of the seven days, yesterday at first); the same snow machinery (`SNOWL`: one image per grid, blended at 55 %, the class under the pointer and with a tap, the legend from the layer's own palette — the palettes and labels transcribed from MET's legend graphics). Attribution "Weather: seNorge © MET Norway" beside the NVE snow line. The 3-day fallback was not needed.

## 2026-10-29 · Nature types from the Environment Agency: NiN, DN handbook 13, selected types

Owner: "are there any other norwegian overlays related to biotopes, or nesting sites etc." → "add: Naturtyper NiN, Naturtyper DN-håndbok 13 and Utvalgte naturtyper as new legent sets in 3d viewer." Three groups from Miljødirektoratet's Naturbase WMS (`kart.miljodirektoratet.no`, EPSG:25833, CORS open) next to the NIBIO ones, with the same machinery: one GetMap per grid, blended at 60 % and stacking over whatever else is on; the legend lists the classes in view with their shares, a click hides a class, the pointer names the class, a tap asks the service. ArcGIS differs from NIBIO's MapServer in two places, both handled in `nbClasses` / `nbInfo`: the classes come from the REST legend (`MapServer/legend?f=json`: label + symbol image per class; the class colour is the symbol's commonest opaque colour, and a class keeps its outline colour too since the map paints a locality's fill lighter than its outline), and feature info is `text/xml` (`<FIELDS>` attributes). Groups: **Nature types NiN** (all localities, one per quality class, surveyed area), **Nature types DN handbook 13** (all localities by value; one main type at a time — forest, bog and spring, fresh water and wetland, scree and cliff, mountain, cultural landscape, coast, other — each in its colour, the A / B / C value classes differ only by hatching so the value comes with the tap), **Selected nature types** (hay meadow, hay fen, hollow oaks, calcareous lime forest, calcareous lakes, coastal heath, open calcareous ground, olivine forest). A one-colour layer wears its colour on its checkbox like the MIS layers. Norwegian class names are shown in English where the table knows them (quality classes, the selected types), the NiN type under a tap as served. Attribution per source: "© NIBIO" and "© Miljødirektoratet" each list their layers. Help entries for the three groups.

## 2026-10-28 · MIS habitat checkboxes carry their symbol colours

Owner: "extract the color from the MIS forest habitats legend images (left hand side of image) and indicate with filled boxes next to check boxes with corresponding color like for other overlays." The MIS layers are symbols without a style sheet, so the viewer reads each layer's legend image from NIBIO the first time the group is opened: the left 24 px (the symbol), the commonest opaque colour that is neither the white ground nor the black outline and text, ties to the darker (the clay-ravine hatch is grey on grey). That colour fills a swatch before the layer's name. No image → no swatch. Owner, then: "when selecting a checkbox in MIS, do not show the old image-legend. the color of the checkbox is sufficient" — the MIS group has no legend row any more.

## 2026-10-26 · Slope / Facing legend classes are remembered

Owner: "the sub toggle options for Facing (the way slopes ≥ 15° face) should be remembered. eg when user selects S this should be remembered even if main toggle is turned on and off." The hidden classes (`clsOff`) are kept in the browser (`t3d_clsoff`), applied to the legend at start, and the view link carries them whether or not the layer is on at the time (before, a link made with the layer off dropped them, so the choice was lost on the way back). Same for the NIBIO class toggles in the link.

## 2026-10-26 · Red level curves at elevations of your choice

Owner: "allow user to set a list of height levels which are drawn by clear red level curves in the map (let the input be a space or comma separated list of elevations in meters)". A *Red levels (m)* box under the Contours toggle; the list (spaces, commas or semicolons) is painted into the terrain's picture as two-cell-wide red curves after every other layer, so they show in 3-D and on the flat map alike; the box is remembered in the browser (`t3d_levels`). A flat lake exactly at a level gets its shoreline, not a red fill.

## 2026-10-26 · My location: a ◎ button, Ground view 2 m up from where you stand

Owner: "add button for current location. If user is within view. Also allow viewing from 2m above ground from current location." A **◎** button in the control column takes one GPS fix (`navigator.geolocation`, high accuracy, 20 s). Inside the view's square (`inView`): a blue ball with a white halo and a ring of the fix's accuracy radius on the ground (`markMe`, rebuilt with the terrain; on the flat map a circle and a marker from `vec2d`), the view moves there (orbit target and camera together, or `panTo` on the map) and the point popup opens at the spot (`screenOf` projects it) with "You are here · GPS, ± n m" — its *Ground view* uses `ME_H` = 2 m (`groundView(x, y, h)`; every other ground view keeps 1.75 m). Outside the square a note (`#note`, a small banner) says how far beyond the edge you are; refused or failed fixes say so. Help (Moving around) and README.

## 2026-10-20 · Coastal wave exposure; the DTM-derived note behind a ?

Owner: "implement coastal wave exposure, also move the explanatory text to a ? showing on hovering/clicking the ?". A fifth graded layer, **Coastal wave exposure** (`waveFetch`): on a coarse grid of ≤ 250 × 250 cells, a cell is water when at least half of it is the model's sea (0 m) or no data; from every water cell the open-water distance is marched in 16 directions up to 3 km (a ray leaving the view counts as open), the exposure is the mean of the 16; a land cell beside water takes the most exposed water next to it; back onto the fine cells by bilinear interpolation where all four corners have a value, else the nearest coarse cell — NaN away from the water. Fixed 0–3 km colours (blue → beige → red), the graded paint loop and the hover skip NaN cells, the legend adds "no sea in this view" when nothing has a value (`none`). Help entry `ft_wave` with its assumptions. The group's explanatory `.sub` paragraph is gone; a **?** button on the *DTM derived* heading shows it as the hover tip (a click keeps it until the next click or a move over the terrain), without folding the group. README updated.
## 2026-10-20 · a closed section's triangle turns blue when a toggle is set inside

Owner: "the blue triangles should be implemented in the 3d viewer as well" (after BirdsWhere v2141). `markSecs()` gives a section's summary `.set` when any checkbox under it is away from its default (`defaultChecked`) — a layer switched on, contours or markers off, a NIBIO layer in a nested group — on every change in the panel and in `repaint` / `applyVis` (choices applied from a link or a file); the CSS paints the `::marker` of a closed `.set` summary blue (#64b5f6). The nested NIBIO / DTM-derived groups get it too. The scene's own smoothing (`csmooth` from the scene's sigma) sets `defaultChecked` as well, so a 10 m view does not start with a blue Map section. Help (Moving around) and README updated.
## 2026-10-20 · the title line without the "Terrain 3D — pick a place on the map" text

Owner: "Remove the text 'Terrain 3D — pick a place on the map...' from the top of the left pane". The panel's title now carries only the scene name and coordinates once a terrain is loaded, and the 📍 (which opens the map picker); before a view it is just the 📍. The page title and the share title still say Terrain 3D.

## 2026-10-20 · Height × and Smooth terrain in the Map section

Owner: "move Height x and smooth terrain into the collapsible Map sub pane". The two rows moved from the panel head to the Map section, under the base-map rows; the head keeps the view buttons. Help ("Moving around") and README name the section.

## 2026-10-20 · Sun average: a high-pass handle on the legend; the flat map carries the layers only

Owner: "for the average direct radiation give a slider (high pass) along the spectrum at the bottom, cutting away overlay values below this level (default 1kwH/m^2 per day). Also: remove text (clear sky, direct)" — the legend gradient is now the track of a slider (`#sunCut`, `sunCut` in kWh/m² per day, 1 to begin with); `paintBase` leaves cells below it unpainted, the cut part of the bar is dimmed, the text reads "lo – hi kWh/m² per day · below x hidden"; a view link carries it as `scut:`. The phrase "(clear sky, direct)" is gone from the legend and the hover text (the Help still explains the model). Owner: "when switching 3d <-> 2d only transfer the overlays, not the base-map as an overlay" and "do not transfer contours" — `paint2d` uses `overlayRGBA` on every map and `paintBase` takes a `noCont` flag: the 2-D image is the layers alone, the map supplies base and contours; *Plain* is a bare light background (`#map2d` tint); `hillshade()` and the sun-slider repaint hook are removed. Help "Sun" and "2-D map", README.

## 2026-10-20 · A 2-D map view carrying the terrain's layers

Owner: "a feature switching between 2d and 3d views. The main point being transferring the overlay computed and visualised in 3d using dtm tiles to the 2d map. Also the user should be allowed to choose between various background maps including plain (but not any requiring api keys)." A *2D* button in the control column opens a full-screen Leaflet map (the library already loaded for the picker) centred and zoomed like the 3-D view. The picture is the terrain's own `paintBase` output: `overlayRGBA()` paints a grid on a white and a black base and recovers alpha per pixel (every blend is affine in the base), `hillshade()` makes the *Plain* base from the gradients and the light in use, `warpMerc()` projects the UTM square onto Web Mercator (a lattice every 8 px through `UTM.fwd`, bilinear between, nearest cell; the fine square cut out of the surround) into a canvas-fed `L.ImageOverlay`. The *Map* dropdown serves both views — all key-free: Plain, Kartverket topo/greyscale, OpenTopoMap, CyclOSM, Esri streets/aerial, Wayback, NASA GIBS — as `L.tileLayer` under the layers. Hover (`tipXY`, split out of `hoverAt`), the pinned tap, the long press / right-click popup (`pointMenu` with x, y from `UTM.fwd`), areas and points as Leaflet vectors; *Ground view* from the map switches back first; *3D* moves the orbit centre to the map's centre. `repaint()`, `build()`, `applyVis()` and `updateSun()` (Plain, debounced) refresh the map; view links carry `v2:zoom/lat/lon`. Help section "2-D map", README.

## 2026-10-20 · Viewshed from 1 m above the ground

Owner: "The viewshed should be calculated from 1m above ground at the given point." `VS_H = 1` replaces the 1.75 m eye height in `viewshed()` (Ground view keeps its 1.75 m). The feature note, the popup button's tooltip, the help and the README say 1 m.

## 2026-10-20 · Point popup: long press or right-click; coordinates copy on a tap; Ground view beside Viewshed

Owner: "In the 3d viewer point popup let user copy lon/lat by clicking text. Move ground view on same line as viewshed." The lat, lon text is a tap target (dotted underline) that writes "lat, lon" to the clipboard and reads "copied ✓" for a second. The buttons are rearranged into two lines: the model dropdown (narrowed) with *Fetch+* and *Fetch*, then *Ground view* and *Viewshed* (the latter used to wrap alone in a narrow popup).

Owner: "The point popup menu should show when long click on touch screen or right-click on mouse." The terrain's popup now opens on a 500 ms press with one finger (cancelled by movement over 6 px or a second finger) or a right-click without a drag (`contextmenu`, which OrbitControls' right-drag pan also ends with); a plain tap closes the popup, still opens a pin's and still places measuring points. Android's own long-press `contextmenu` is ignored for a second after the press fires. Help and README updated.

Owner: "Short clicks should show point overlay values (hover), with the hover window sticky." The pointermove handler's body is `hoverAt(cx, cy)`; a short tap on the terrain calls it and pins the tip (`tipPinned`, a thin border): pointermove and pointerleave leave it alone until the next tap, long press or right-click. A tap on the sky unpins it.

Owner: "let the drop down menu for tile size be 1m, 10m, 1+10m and make dropdown more narrow, as well as the popup window." The model options read `1m`, `10m`, `1+10m` (the long form in the dropdown's tooltip); the dropdown is 70 px (was 120), the popup at most 250 px (was 320) — measured 245 px with the two button lines intact.

## 2026-10-20 · Cliff drops under one toggle

Owner: "The various cliff drop intervals should be hidden toggled with one "cliff drops" and when toggled on show each of the ranges 5-10, 10-15,15-25,25-50, 50+ toggleable individually. When "cliff drops" is toggled off the options ranges should hide." A *Cliff drops* row (`ft_cliffs`, a five-colour swatch) now stands where the five rows were; switching it on shows the five class rows indented under it, all ticked, each still its own toggle; switching it off unticks and hides them. View links carry the group like any checkbox; an older link naming only the classes still opens them. The five help entries are folded into one. Then "do not repeat cliff drops inside the ranges": the class rows read 5–10 m, 10–15 m … 50 m and more; the pointer and the tap popup keep the full names.

## 2026-10-19 · Openness within 500 m, edge distance coloured to 250 m

Owner: "Topographic openness: let that be 500m, Distance to ridge : 250m." The openness rays run to 500 m (sampled every cell out to 50 m, then every 10 m, so a near wall still counts without a five-fold cost) and the edge-distance colours run 0–250 m.

## 2026-10-19 · Terrain features: streams, mires, alpine plateaus, viewshed; openness, edge distance, ruggedness

Owner: "implement the terrain feature: streams and mires (flow accumulation), alpine plateaus, viewsheds (area seen /total area in 3d view)", then "and Topographic Openness", "and Distance to Ridge / Cliff Edges", "and Ruggedness (TRI/VRM)". Four new masks (`stream`, `mire`, `plateau`, `viewshed`) on the usual machinery — `flowAcc()` (priority flood + ε with a binary heap, D8, accumulation in the flood's order), a TWI rule for mires, a latitude-only tree line for plateaus, `viewshed()` (a ray to every edge cell from 1.75 m over the centre or a tapped point: the point popup gets a *Viewshed* button, the row writes the share of the view seen, the point travels in the view link as `vs:x/y`) — and a small graded-layer mechanism (`GRADED`, `gradedOn()`): a Float32 field per grid, colours over the fine grid's 1st–99th percentiles or a fixed range, a legend bar, the value under the pointer. Fields: `openness()` (Yokoyama, 100 m, on a ≤ 400² grid), `edgeDist()` (Felzenszwalb EDT to ridge crests and cliff brinks, 0–200 m), `triOf()`, `vrmOf()`. Eight help entries; README and the subpane's note updated (only coastal wave exposure is still "not yet").

## 2026-10-19 · Height ×1 by default

Owner: "default height should be 1x." The height slider starts at ×1 (was ×1.5). View links record the slider only when it is moved off this default, so links carrying `ex:1.5` still open at ×1.5.

## 2026-10-19 · The steepest-point pin removed

Owner: "remove red pin for steepest point." The red needle and ring are gone, with the search for the steepest cell within 500 m (and the edge-band helper it used); a `role` = `steepest` overlay point is no longer drawn. The compass is placed 250 m south of the centre instead. The Map toggle reads "Centre & circles".

## 2026-10-19 · Sun: Norway time only

Owner: "make norway time the only time option, and remove dropdown." The time-zone selector (Norway time / UTC) is gone; the sliders, the readout, Now and the first-view noon are all Norway time (CET/CEST by the EU rule). Old view links carrying a `tz` value are ignored.

## 2026-10-19 · Cliff drops painted solid

Owner: "the coloring of cliff faces should not be transparent." The five cliff classes now replace the base colour outright and are painted after the contour lines, which on a vertical face fall in nearly every cell and were darkening the colour; the other masks keep their 70 % blend under the contours.

## 2026-10-19 · Cliff drops: coloured on the face, the brink and the foot

Owner: "the vertical coloring should be on the side of the face and the first non-cliff 1m tile on top of cliff and bottom of cliff." The 2 m band around marked cells is gone: a passing face colours its own cells and, for each run, the highest neighbour of its top cell and the lowest neighbour of its bottom cell — one tile each. The bigger class wins where runs meet.

## 2026-10-19 · Cliff drops: two cells of smear allowed, the band widened

Owner: "I still do not see cliff faces detected and colored." Measured at Preikestolen (1 m, r = 800 m): 388 000 face cells drop ≥ 5 m, but after the one-cell allowance only 2.6 % measured 85°, the angles peaking at 75–80° — the 1 m DTM smears a vertical wall over two to three cells. Now two cells are taken off the run on 1 m grids (one on coarser), 12 % pass, and the marked cells are widened by 2 m so a face shows as a band rather than a one-cell hairline. Help and README say so.

## 2026-10-19 · Cliff drops in five height classes

Owner: "add the following terrain features: vertical cliff drops, 5-10m,10-15m, 15-25m,25-50m, 50m+ (85 -90 degrees)". Five DTM-derived masks (`cliff5` … `cliff50`), one toggle and colour each, from a shared class map (`cliffClasses`): from every cell whose steepest step to a neighbour is ≥ 60° (unsmoothed heights), the face is followed up and down its steepest line while the steps stay that steep; drop H over run L less one cell (the DTM smears a vertical wall over a cell) must be ≥ tan 85°; the class is H. Help per class, named under the pointer.

## 2026-10-19 · A place-name search in the map picker

Owner: "in the 2d map point picker, add a good location name search." A search box above the picker's map: Kartverket's stedsnavn API for Norway (fuzzy prefix search; each hit with its kind and municipality), Photon (OpenStreetMap) for what Kartverket does not know; searched as you type, an exact name first; a hit moves the map to it at zoom 13 or closer and places the point, Enter takes the first hit.

## 2026-10-19 · The view link carries only departures from the defaults

Owner: "the sharing link should only represent overrides from defaults, keep link as short as possible." The `v=` parameter is now a short text: `1=` boxes switched on, `0=` boxes switched off (relative to the defaults), `s=` settings that differ (plus the wind, snow and month choices of layers that are on), `h=` hidden legend classes of layers that are on, `c=` the camera only when it has left the home position; the separators stay unencoded. A view with nothing changed adds nothing. The first day's JSON links still open.

## 2026-10-19 · A pin in the title

Owner: "on top line, next to coordinates show a pin icon, for selecting new pont. if on mobile do not show lon,lat". A 📍 after the coordinates opens the map picker (the coordinates still do too); on screens up to 640 px wide the coordinates are hidden once a terrain is loaded and the pin stands alone.

## 2026-10-19 · ⧉ copies a link to the exact view

Owner: "on top line of the left pane add a copy icon, allowing user to share a link (must respect active selections, location, view etc)". A ⧉ button in the title row copies the terrain's link (as Share… builds it) with a `v=` parameter carrying every checkbox in the panel (on and off), the selects and sliders (wind, snow day and year, sun months, light mode, time zone, date, time, base map, height exaggeration, smoothing σ), the hidden slope / facing / NIBIO legend classes and the camera (position and target). On load the choices are applied before the terrain is built so the normal switch-on paths run, and the camera is put back once the terrain stands. The button shows ✓ for a moment; where the clipboard is not allowed the link is shown in the Data section to copy by hand.

## 2026-10-19 · "DTM derived" subpane

Owner: "the DTM derived features should be under a collapsible subpan \"DTM derived\"." Slope, Facing, Wind exposure and the masks worked out from the model (ridges … sheltered ground) now sit in a collapsible *DTM derived* subpane at the top of Terrain features, open by default; CORINE, the NIBIO groups and the snow layers follow it.

## 2026-10-19 · No "nothing in view" entries

Owner: "I dont want \"Nothing in view\" in legend, those entries should not show!" A layer with nothing in the view gets no legend entry at all; a group whose layers all have nothing shows no legend row.

## 2026-10-19 · Forestry plans group removed

Owner: "remove the subpane \"Forestry plans\"." The skogbruksplan group (development class, age of the oldest forest) is gone from the viewer; four NIBIO groups remain.

## 2026-10-19 · MIS habitats visible on 1 m views

Owner: "The MIS NBIO habitat overlays do not show in the 3d view when turned on." NIBIO draws the MIS features as outlines and symbols a few pixels wide at any scale; a 1 m view asked for 3000 px, so a key biotope came back as a 1 m hairline (0.09 % of the box against 0.84 % at 10 m per pixel). The MIS layers are now fetched at 10 m per pixel and scaled up onto the grid, so they look as they do on NIBIO's map; a MIS legend entry says "nothing in view" when its layer has no feature in the view.

## 2026-10-19 · NIBIO legends list only the classes in view, and toggle them

Owner, same request: "user should be able to turn specific overlays on/off by clicking legend." A click on a class in a NIBIO legend hides or shows that class (dimmed and struck through while hidden, as the slope and facing legends do; the pointer still names it, marked hidden); a click on a MIS entry switches that layer off. Each overlay image gets a per-pixel class map once (`nbClsMap`, memoised by colour), which the legend shares, the pointer and the paint all read.

Owner: "Only show legend for types in the selectd area (eg vegetation types have very many, keep it to those present in image)." `nbShares` counts the classes over both grids (every 5th pixel, as the CORINE legend does) and the legend lists those with at least 0.3 % of the painted area, largest first, with the share; "nothing in view" when none.

## 2026-10-19 · NIBIO classes in English

Owner: "in the hover text, and legend for NBIO overlays only show english names." `NB_EN` translates every class name the style sheets return (AR5, forestry plans, the 54 vegetation types and 13 main types) and the tap readouts' values; the legend and the pointer show the English only, a name without a translation is shown as served. SR16 species are spruce / pine / broadleaf.

## 2026-10-19 · NIBIO classes under the pointer

Owner: "the NBIO legends need to be showing in hover text. need some ocr and color detection for this maybe?" No OCR: the vector layers (AR5, forestry plans, vegetation types) answer WMS GetStyles with each class's name and fill colour, fetched once per layer; the SR16 rasters have no style sheet, so their eleven class tables were transcribed from NIBIO's legend images (`SR16_CL`, colours read by script, labels by eye; heights dm → m, LAI ÷ 100). The pointer samples the overlay's own pixel and names the nearest class (`nbAt`); the MIS layers, being symbols, are named by which of them have a pixel under the pointer. The legends are now built from the same tables (swatch + label), so legend and pointer always agree; a layer without a table (MIS) keeps the service's legend image.

## 2026-10-19 · The MIT licence named in the viewer

Owner: "Make sure all apps exposed on pages make it clear that they carry a mit licence." The attribution line under the view ends with "Viewer: MIT licence, github.com/pcmoan70/3d_terrain", and the help's last section says the same with the link.

## 2026-10-19 · NIBIO overlays: SR16, AR5, forestry plans, vegetation types, MIS habitats

Owner: "add nibo sr16 overlays, where user is allowed to toggle each type on and off" and "Any other nibio overlays that might be of interest, relevant to breeding and forage behaviours should be added as overlay options too." Five collapsible groups under Terrain features, one checkbox per layer (33 in all), served by NIBIO's WMS like CORINE (EPSG:25833, CORS open, one GetMap per grid, up to 3000 px because AR5 draws nothing coarser than 1:50 000): **SR16** (11 rasters), **AR5** (4), **Forestry plans** (2), **Vegetation types** (2), **MIS forest habitats** (14). The map-filling layers paint the whole ground, so one of them is on at a time (switching one on switches the others off); the MIS features stack. Legends are the services' own legend images; the help translates the Norwegian labels and says what each group means for nesting and foraging. A tap asks each service with a layer on for its values at the point: SR16's HTML answer carries every layer's cell value (heights dm → m, LAI ÷ 100), the others answer GML (AR5's four classes; the stand's class, age, site index and species; each MIS feature with its note). Attribution lists the groups on. One `blendImg` loop now serves CORINE, snow and these. Plan: `tasks/terrain3d-sr16_20261019.md` in the workspace.

## 2026-10-19 · Sun average: Jan – Apr to begin with, the range remembered

Owner: "The 'Sun: average direct radiations' should be default 'Jan-Apr', but remember state when user changes it." The two-handle month slider starts at Jan – Apr instead of the whole year; every move of a handle (and *Whole year*) stores the range in localStorage (`terrain3d-sunMonths`, device-wide, not per view), and the viewer restores it on load. Help, README updated.

## 2026-10-19 · Ground view

Later the same day (owner: "the buttons in the point popup should be Fetch+,Fetch,Ground view on one line under the 1m,10m ... dropdown"): the tap popup shows the model dropdown on its own line and one row of buttons under it — **Fetch+** (was *Fetch more*), **Fetch**, **Ground view** (was *Ground view here*); without a fetch context the row holds Ground view alone.

Owner: "in the 3d view, there should be a mode where view is from 175m above ground viewing the horizon supporting all overlays etc. 'Ground view'". A **Ground view** button beside Reset view / Top view (`groundView`): the camera is put 1.75 m (in the model's vertical scale, so it matches the exaggeration) above the ground at the point the view turns about and looks level in the current heading; the orbit target sits 60 m ahead and 1 m down, so ⟲ ⟳ and a rotate-drag turn the head, ▲ ▼ tilt, a drag walks, and the near-horizontal polar limit still holds. The tap popup gets **Ground view here** for the tapped point. First built at 175 m from the request's "175m"; the owner meant eye height ("I ment 1.75m"). Overlays are the terrain's paint, so all show.

## 2026-10-19 · Help: a ? behind every terrain feature, a sectioned help in the title

Owner: "Make a descriptive help text for each of the Terrain features (question marks behind toggle description) also the assumptions made. Also the windexposure seems to be written in degrees, this needs explanation. Other general functions need explanation in a sectioned helptext." A **?** button in the title opens one help panel (`#help`, centred, scrolls inside, × top-right) in sections — getting a terrain, moving around, map, terrain features, sun, pointing / tapping / measuring, data / saving / sharing — built from `HELP`; each terrain feature row (slope, facing, wind, CORINE, snow depth, snow days and the nine masks) gets a **?** that opens the panel at its entry (`FEAT_HELP`: what it shows, then *Assumptions*). The wind entry explains the degrees (the elevation angle of the steepest line to ground within 300 m upwind; +30° a wall, 0° level, −20° the ground falling away); the legend now says "the angle up to the highest ground within 300 m upwind, below level when the ground falls away" and the hover reads "upwind ground rises at 22° — sheltered" / "falls away at 16° — exposed". Checked in Chrome: 15 ? buttons, seven sections, the wind ? scrolls its heading to the panel's top, the panel fits the window.

## 2026-10-19 · Wind exposure; slope and facing classes toggle from their legends

Owner: "in the 3d viewer I would like a wind-exposure overlay, it should also have an option based on the dominating wind-direction." Terrain features gets **Wind exposure** with a wind choice: Winstral's shelter index Sx (`windSx`) on the sun model's coarse cells (`coarseH`, shared with `sunMonthly` now) — in 32 directions the steepest line of sight to the terrain upwind within 300 m — Winstral's range; 1 km was tried first and reached the far fjord wall at Preikestolen, so nearly everything read as sheltered — (through the coarse surround from the fine grid), each direction with its two neighbours (a 34° sector), as an angle: positive = higher ground upwind (sheltered), negative = the ground falls away (exposed). The overlay is a weighted mean over the directions (`windOn`): *all directions*, one compass point (grid convergence applied), or *the winds here* — the view centre's wind rose from Open-Meteo's ERA5 archive (`windRose`: daily dominant direction × peak speed over the last three years, CORS open, ~25 kB; the three main directions and their shares under the legend, "Winds: Open-Meteo (ERA5)" in the attribution; if it does not answer the overlay falls back to all directions and says so). Painted at 68 % on a red – pale – blue ramp with red at the view's 1st percentile, pale at its median and blue at its 99th (one range for both grids; a fixed ±20° made a mountain view all blue, pale pinned at 0 left the red end unused when every direction counts — the sector maximum is rarely negative away from summits — and a plain linear spread left most of the view reddish under the long sheltered tail) (`ramp` generalised from `sunRamp`, `atCoarse` from `sunAt`); the value and its reading under the pointer; recomputed for a new view when on.

Owner: "for the slope legend 27-30, 30-35,35-40 etc should be toggleable by color: user clicks on color/square to toggle overlay on/off for that particular slope. same for the facing legend." Each entry of the Slope and Facing legends is a toggle (`clsOff`): a click hides that class alone (dimmed, struck through), another shows it; where a hidden slope class sat, the facing colour shows through.

## 2026-10-18 · Snow depth, snow days and recent satellite imagery

Owner: "go for snow depth and recent satelite imagery" + "make sure to include the daygt50sdyr". Terrain features gets **Snow depth (seNorge, NVE)** with a day (any since 1957, nine days of forecast) and **Snow days > 5 cm (seNorge, NVE)** with a year: NVE's 1 km grids from gridwms.nve.no (CORS open; `sd` with `time=YYYY-MM-DD`, `daygt50sdyr` with `time=YYYY`), one GetMap per grid, kept per day, blended at 55 % like CORINE (`SNOWL`, `snowImage`, `snowAt`); the legend is seNorge's palette read off its legend graphic, the class under the pointer and in the tap popup comes from the colour; an all-transparent answer says "seNorge has nothing for … here"; the attribution line credits seNorge © NVE; a new view refetches the layers that are on. Map gets **Satellite, recent (NASA)**: NASA GIBS WMTS (CORS open) — the *Photo* list is the days of the last 30 with an HLS pass (Sentinel-2 S30 / Landsat L30, 30 m) over the view's centre, found by fetching one z12 tile per day and layer in parallel (an empty tile is a few hundred bytes), newest first, then the last three days of MODIS Terra true colour (250 m); the chosen day is draped like any tile map (`SAT`, `satStart`, `satUI`). NVE's own Sentinel-2 image services (gis4.nve.no NVE_Copernicus) were tried first and dropped: `time`, a `where` and LockRaster are all ignored and the default mosaic is cloud; NVE's pre-rendered S2 RGB service stops at November 2025. Tested in Chrome at Preikestolen (10 m, 1.5 km): snow depth 2026-03-01 → classes 25–50 / under 25 / bare ground, centre "bare ground"; snow days 2025 → 100–200 / 50–100 / 25–50, centre "10 – 25 days"; hover tip carries both lines; 2031-01-01 → the "nothing" message; the photo list found 14 HLS days (newest 2026-10-11) + 3 MODIS days, the Sentinel-2 and MODIS drapes both real imagery (0.2 % grey fill).

## 2026-10-18 · 1 m centre up to 5 km; a too-big 1 m square flips to the mixed model

Owner: "When user makes download square larger than 1m induced limit app automatically flips to 1m center and 10m surrounding, frames should indicate that. Also when user fetches more areas center 5k should be fetched at 1m even if 10m tiles exist." The 1 m centre of a mixed view may now reach the 1 m model's limit (5 km radius; it coarsens beyond 1.5 km like a 1 m view) instead of 1.5 km — picker, Data section, `buildAt` and the Fetch more union alike. In the picker, a 1 m radius dragged, wheeled or typed past 5 km sets the model to *1 m centre + 10 m around* with the centre at 5 km; the inner frame appears, and both corner handles carry a permanent label (*1 m* / *10 m*, or the single model's). A `?r=` link beyond 5 km at 1 m flips the same way. For a view built at 1 m or 10 m the 1 m radius used by the popup's mixed fetch is min(R, 5 km), so Fetch more at the mixed model fetches the centre 5 km at 1 m even where 10 m tiles are in hand (a mixed build keeps its own 1 m radius). Tested in Chrome: 7 km at 1 m → model n, centre 5 km, 4-corner inner frame, labels 10 m / 1 m; links 7 km/1 m → n + 5 km, 15 km/10 m → R1 5 km, 2 km/1 m → R1 2 km, 6 km/n/0.8 km kept; a 10 m 500 m build + Fetch more at n 500 m north → 4 new 1 m tiles, nested view R 750 / R1 750, "4 tiles new this time, 1 reused".

## 2026-10-18 — progress for the slow steps

Owner: "when 'Reading the terrain…' et things go slow, also show progress". The busy overlay has a progress bar (`busy(text, fraction)`); every long step feeds it: fetching tiles (k / n), reading files, **reading the terrain** (tile k / n, and inside a big tile every 400 rows — "Reading the surround…" / "…the centre…" on a nested view), **filling missing DTM** (`fillHoles` is async now, a yield every few relaxation sweeps, the fraction weighted by cells × sweeps so the finest level dominates), the map tiles, the sun's horizons and months, and the features (k / n). Short synchronous steps are named without a bar (Smoothing, Slopes, Shading, Painting). Tested in Chrome with a MutationObserver on the overlay: 140 distinct states on a 1 m 1.5 km build, the reading bar 0 → 100 % over 16 tiles, the filler's progress monotone to 1 on a synthetic grid.

## 2026-10-18 — Fetch more: nothing in hand is asked for again, and the status says so

Owner: "when fetching more tiles in a direction make sure the previously fetched tiles are not refetched." Already the rule (`wcsGather` skips every tile name in hand or known to have no data; the Cache API is the second guard) — now visible: the status line after a second fetch reads "… in N fetches (k tiles new this time, m reused)". Two things fixed on the way: a wide 1 m view asks 2 m tiles (`E…_2m.tif`), which `wcsShow` took for coarse ones (wrong model in scene.json, mixed-view detection off) — the cell is now read from the name (`tileCell`, fine = < 5 m); and a WCS tile is decoded (`sparseFix`) once and kept on its item, so a Fetch more re-renders without re-reading every tile.

## 2026-10-18 — CORINE under Terrain features

Owner: "Move the corrine option to 'Terrain features' subpane". The *CORINE land cover 2018 (NIBIO)* row and its legend sit at the end of the Terrain features section's fixed rows (after Facing, before the feature masks); nothing else changes — same ids, same behaviour. README.

## 2026-10-18 — Fetch more / Fetch from the tap popup

Owner: "user can add tiles at edges of the scene by clicking on a locations on the map getting a popup with 'fetch more': when clicked app fetches more tiles centered on that point (not re-fetching those existing) and expanding scene as the union of all fetches done, rerendering the scene at completion. User can then save the whole scene. There should also be a 'fetch' option that only re-renders the tiles around the last point." + "the fetching should have an option for 10m or 1m dtm tiles." A map-built view keeps its state in `WCSV`: every tile in hand, the no-data tiles (never asked again), and every square asked for `{X, Y, res}`. `wcsGather` fetches only the plan's tiles not in hand; `wcsShow` builds scene.json (+ the link's points) and renders; `wcsAt(lat, lon, res, more)` is **Fetch** (that square alone, the build's radius, the chosen model) or **Fetch more** (the bounding square of the union of all squares: centre = the bbox centre, R = half the longer side rounded to 50 m, capped at the model's largest radius — a note when capped). Mixed 1 m + 10 m tiles take the nested renderer with `radius_1m` = the 1 m squares' reach from the union centre (≤ 1.5 km). The popup (`pointMenu`, terrain taps on a map-built view only) carries the model `<select>` (default: the last fetch's) and the two buttons; a folder, file or Drive load clears `WCSV`. `buildAt` is now `WCSV` + one `wcsAt`. Save is unchanged — `SRC.items` holds every tile shown. Tested locally: 10 m build → Fetch more 1.6 km east (R 1800, centre moved, "in 2 fetches", no refetch) → Fetch at 1 m there (9 tiles, 1 m view, 1000 m) → Fetch more at 10 m at the start (mixed: `res n`, R 1800, 1 m centre 1500 m, 10 tiles, "in 4 fetches"). README.

## 2026-10-18 — points in the link

Owner: "The 3d viewer must support rich params allowing in addition to lat, lon to specify dots with descriptive text from BirdsWhere app to be drawn in 3d view". `#pts=<URL-encoded JSON>` — `[[lat, lon, name, text, colour] …]` — on a `?lat=&lon=&r=` link is read at build time (`linkPoints`) and fed into the folder as `points.geojson` with a `scene.layers` title, so it takes the ordinary overlay path: a pin per point, the file row *Points from the link* under Map, name and text in the tap popup. Points outside the block and malformed entries are dropped; colour is any CSS colour (BirdsWhere sends `hsl(…)` species colours). The hash is used because the server never sees it and the viewer's `history.replaceState` keeps it; **Share…** copies it along for a map-built view. README.

## 2026-10-17 — no cliff layer in the viewer

Owner: "remove 'Cliffs, quarries and islets' and the whole Birds sub section". The viewer no longer runs the cliff rules on a map-built view (the browser copy of the rules, `viewer/habitat.js`, its Overpass lookup of buildings, roads and quarries, and `tests/parity.py` are gone), and the Preikestolen demo lost its `habitat.geojson`. A map-built view is terrain, sun and the Terrain features only. The packager `viz3d.py` still writes a `habitat.geojson` (`lib/habitat.py`, `rules.json`), which the viewer shows as an ordinary overlay file under Map, starting switched off. README.

## 2026-10-17 — the Birds section is gone

Owner: "remove the 'Birds' dropdown subpane in 3d viewer". Every overlay file now lists under Map, after CORINE. `group: "birds"` in scene.json keeps one meaning: that layer starts switched off (the cliff layer of a built view too). Sections: Map, Terrain features, Sun, Data. README.

## 2026-10-17 — Slope and Facing under Terrain features

Owner: "move options inside subpane birds (slope, facing) into subpane 'terrain features'". The *Slope* (NVE steepness classes) and *Facing* rows, with their legends, now open the Terrain features section, above the feature masks. The Birds section holds only the bird overlay files (`group: "birds"` in scene.json, and the cliff rules of a map-built view) and is left out when a view has none. README.

## 2026-10-17 — terrain-feature layers; Shift + wheel for the radius; the square's turn explained

Owner: "why is the select square not aligned w edge of map. also square size should be controlled by shift-wheel. Add the various features listed as a possible selections in the menu." (1) The picker's square is the 3-D block, cut along the UTM zone 33 grid, which is turned by the grid convergence (about 8° at Preikestolen) against the north-up map; the status line now says the turn. (2) Shift + wheel changes the radius; the plain wheel zooms the map again. (3) A **Terrain features** section with nine layers: ridges and crests, gullies and ravines (terrain position index over 25 m, cliff faces excluded), ledges on cliffs, scree and boulder fields (1 m grids), lakes and ponds (level patches ≥ 400 m²), updraft slopes, and — from the sun model's monthly maps and horizons, computed on first use — sun-warmed slopes in spring, shade hollows (late snow), sheltered ground (low sky view). Masks are cached per grid, painted at 70 %, listed under the pointer. On the Preikestolen demo the six terrain-only layers compute in about 2 s. Not yet: streams and mires (flow accumulation), alpine plateaus, viewsheds, coastal wave exposure.

## 2026-10-17 — CORINE land cover overlay

Owner: "add support for the CORINE land cover as a map overlay in the 3d terrain view". Map section → *CORINE land cover 2018 (NIBIO)*: NIBIO's CLC WMS (`wms.nibio.no/cgi-bin/clc`, EPSG:25833, CORS open) is asked for the view's square per grid (≤ 1500 px) and blended at 55 % over the base map; the legend lists the classes in view by share (nearest standard CLC colour per pixel), hovering shows the class under the pointer, a tap adds the exact class from GetFeatureInfo (English + Norwegian, code) to the popup; the attribution line credits NIBIO / Copernicus. The EEA's own tile service was tried first but answers 404 for tiles. Checked at Preikestolen: colour lookup and the WMS agree (333 Sparsely vegetated areas); legend 57 % sparsely vegetated, 31 % sea, 12 % broad-leaved forest.

## 2026-10-17 — no "nesting habitat" wording

Owner: "Terrain 3d should not mention nesting habitat anywhere." The layer is "Cliffs, quarries and islets" (rules.json TITLE, the demo scene too), the point is "steepest point on a cliff", islets read "islet 1.1 ha — Small island, 1.1 ha, no building on it.", the status texts say "cliff rules" / "cliff areas". Python and JS texts changed alike (the parity test compares them).

## 2026-10-17 — Save as one file or as a folder

Owner: "user should be given option to save full, standalone html file (like now), or a folder containing dtm tiles and point-lists etc that should annotate the 3d view." "Save as" chooses: one offline file (as before) or a folder `<name>/` with the DTM tiles, habitat.geojson, points.geojson, scene.json and index.json — written into a folder the user picks (File System Access in Chrome / Edge), elsewhere downloaded as a stored zip (a tiny zip writer in the page). Load with an empty path opens the folder again; more .geojson / .kml / .kmz files dropped into it annotate the view.

## 2026-10-17 — the map opens from the coordinates in the title

Owner: "The pick place on map, should be removed and be executed when user clicks on coordinates in title on top of pane." The 🗺 button is gone; the panel's title reads "Terrain 3D — <scene title ·> 58.98634, 6.19051" and tapping the coordinates opens the map picker (before any view: "pick a place on the map").

## 2026-10-17 — the picker by touch

Owner: "Make sure mobile phone touch makes for good natural navigation too". The centre is a draggable red dot; the view's square has an orange handle on its south-east corner and the 1 m detail square a white one on its north-east corner — drag them (finger or mouse) to set the radii, which snap to 100 m (50 m under 1 km); one-finger drag pans, pinch zooms, a tap places the centre (a tap that ends a drag does not). On touch screens the bar's controls are finger-sized (38 px) and the number fields open the decimal keypad.

## 2026-10-17 — the picker: the wheel sets the radius, the square is drawn; radii as text in the Data section

Owner: "In the map picture user gives center and radius. Radius in km, in settings pane the given radius and dtm resolution is show as text. When user selects in map he rolling mouse wheel changes radius. Also a indicative square is shown." On the map, once a point is tapped, the mouse wheel changes the view radius (100 m to 1 km steps by size; + / − and pinch still zoom the map) and the view's square — the block exactly, in the UTM grid — is drawn in yellow, the 1 m detail square dashed white in the nested model, instead of the circle. The Data section shows "Terrain model: … · view radius … · 1 m detail within …" as text; the inputs behind it feed Render.

## 2026-10-17 — the picker's radii in km

Owner: "In map selection, write radius in km not m". The map picker's "View radius" and "1 m detail within" are typed in km (0.1 km steps; 5 / 15 and 1.5 km limits); the Data section still shows metres.

## 2026-10-17 — the nesting-habitat rules run in the browser on map-built views

`viewer/habitat.js` (a JavaScript copy of `lib/habitat.py`, both reading `rules.json`; `tests/parity.py` holds them together: 99.8 % area overlap, identical names and texts on the Preikestolen demo) is inlined into the viewer like the libraries. After a map-built 1 m view renders, the rules run on its fine grid (1–2 m cells); OpenStreetMap buildings, roads (a point every 25 m) and quarries from Overpass (three mirrors, 20 s each) stand in for N250; the areas, the steepest point and the layer's legend are added to the view and its files, so Save keeps them. The Birds group starts switched off as before.

## 2026-10-17 — one path box: Load and Save

Owner: "the opening of premade files and saving of built files should be simplified. Make the functionality dependent on path user writes into a single textbox and single buttons save/load." The Data section's Open folder / Open files / Folder on this site / URL / Google Drive rows are one **Path** box with **Load** and **Save**. Load reads a web folder, the URL of a built `…_3dterrain.html` (new: its embedded folder is read), a Drive link, a scene name on this site (suggested as you type), or with an empty box a folder from the device (a built `.html` among the files is read too). Save writes the current view — also one built from the map — as one offline `<name>_3dterrain.html`: the page keeps its own source as served and swaps the embed slot; the name comes from the box, else the title; Chrome / Edge ask where (File System Access), others download. The picker's and the Data section's radius fields now say what they are: "View radius … m from the point" and "1 m detail within … m" (owner: "The 1000 is unclear in the map functionality, spell out what it is").

## 2026-10-17 — 10 m model, and a 1 m centre inside a 10 m surround, shaded as one terrain

Owner (plan of 2026-10-16): "support both 1m and 10m dtm as well as 1m dtm in a smaller central area and 10m dtm around in a larger area … The 1m in middle + 10m surrounding should affect the shading algo." The viewer renders two grids when fine and coarse tiles are opened together (or the picker's "1 m centre + 10 m around"): a fine grid over ±R1 (≤ 1.5 km, ≤ 3000² cells) and a coarse grid over ±R (≤ 15 km, ≤ 1500² cells). The surround's mesh has the centre cut out, its vertices there snapped to the fine surface and its material pushed back in depth; the centre carries a skirt. Two render passes on three.js layers (the surround, its walls and its light; then the centre, its light and every marker, sharing the depth buffer; the colour background is dropped for the second pass, which three.js would otherwise clear). Two shadow maps: 2048² over the block, 4096² over the centre, each fed by an uncut shadow-only copy of the surround so the far ridges shade the centre. The sun-average horizons of the centre's cells are marched through the fine grid and on through the coarse grid to the block's edge; every march (and the popup's "Sun now") takes the Earth's curvature less refraction off distant heights; both grids share one colour range. `sample()` prefers the fine grid everywhere. `viz3d.py --res 10` packages `dtm_10m.tif` (the WCS's 10 km tiles, cached in `tiles10/`, or a local DTM10 via `config.toml` `dtm10`); `--radius-1m R1` adds the 1 m model and habitat over ±R1 and `scene.json` `radius_1m`. Checked in Chrome at Preikestolen (1 km centre in 6 km): no crack or light step at the seam, the surround's shadow falls across the centre, the sun layer is continuous across the seam.

## 2026-10-17 — pick a place on a flat map, the terrain fetched from Kartverket

Owner: "Add the dtm builder to the web app, user is given a flat map and selects a point where upon to build and view the 3d view." The viewer opens on a flat map (Leaflet 1.9.4 from cdnjs, loaded on demand; Kartverket topo); a tap sets the centre, the circle shows the radius, the bar gives the download size; **Build 3-D view** fetches the tiles from the Geonorge WCS (1 km at 1 m or 10 km at 10 m; coarser cells for a wide 1 m view) with exponential backoff, keeps them in the Cache API (120 tiles), and renders. `?lat=&lon=&r=&res=` opens a view by link; Share… makes that link; 🗺 in the Data section reopens the map. WCS tiles are sparse GeoTIFFs (sea blocks left out), which geotiff.js cannot read — the missing blocks are pointed at one zero block (the model's sea is 0 m). The 10 m model allows a 15 km radius (3000² grid); its contours are 20 m / 100 m. Checked in Chrome: Preikestolen at 1 m (9 tiles, 36 MB, ~8 s) and Jotunheimen at 10 m, 8 km.

## 2026-10-17 — own repository

The 3-D terrain viewer, its two scripts and the demo site moved here from the BirdsWhere workspace (where the viewer was served as `thebirding.site/terrain3d/`, versions v2081–v2119 of its CHANGES) and from a private owl-project folder. No change in what they do:

- `viewer/viewer3d_template.html` — the viewer as deployed on 2026-10-16; `vendor/` holds the three libraries it inlines (three.js r128, OrbitControls r128, geotiff.js 2.1.3), recovered byte-for-byte from the deployed page.
- `viz3d.py`, `rewrap.py` — the hard-coded paths (tile stores, N250, a scratch directory for the libraries) are read from `config.toml` (`lib/config.py`); the private point source became `--points FILE.geojson` (with the layer's title and legend inside the file); the standalone file goes to `--out` (default the current directory); `--public` is gone (there is no private data without `--points`).
- `lib/dtm.py` (WCS tiles with backoff), `lib/habitat.py` (the nesting-habitat rules) — the modules the scripts used from two other places. N250 is optional now: without it, distances to buildings and roads are "unknown", no quarries are told apart, every small island counts.
- `site/` — the viewer and the Preikestolen demo, published by GitHub Actions to https://pcmoan70.github.io/3d_terrain/.

Checked: Vinstradalen (3 km) and Preikestolen rebuilt by the new scripts give the same `dtm_1m.tif`, base map, `habitat.geojson` and `points.geojson` as the old ones; the regenerated empty viewer is identical to the page deployed at thebirding.site/terrain3d/; a build from an empty cache without N250 works.
