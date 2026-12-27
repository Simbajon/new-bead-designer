# Beadly Studio 💎

A design studio for bead bracelets, necklaces, rings and keychains, made from our own beads. Pick beads, line them up on a strand, and the studio tells you whether the piece will fit and how many beads to add or remove.

**Open it here:** https://simbajon.github.io/new-bead-designer/

There's nothing to install. It runs in any modern browser (Chrome, Edge, Safari, Firefox) and needs an internet connection the first time it loads.

---

## Contents

1. [Designing a piece](#1-designing-a-piece)
2. [Getting the size right](#2-getting-the-size-right)
3. [Letting the studio suggest a design](#3-letting-the-studio-suggest-a-design)
4. [Adding new beads](#4-adding-new-beads)
5. [Fixing a bead's name, size or how it hangs](#5-fixing-a-beads-name-size-or-how-it-hangs)
6. [Publishing changes to the website](#6-publishing-changes-to-the-website)
7. [Troubleshooting](#7-troubleshooting)
8. [What's in this repo](#8-whats-in-this-repo)

---

## 1. Designing a piece

The screen has three parts: **beads on the left**, **your design in the middle**, and **size and details on the right**.

### Adding beads
- **Click** a bead on the left to add it. It goes right after the bead you've selected, or at the end if nothing is selected.
- **Drag** a bead from the left onto the design to drop it exactly where you want it.
- Use the **type buttons** (Gems, Pearls, Spacers, Charms…) to show just one kind of bead without scrolling, the **colour buttons** (Pink, Blue, Gold…) to narrow it down further, or the **search box**. The colour buttons only list colours that exist in the chosen type.
- **Bead size** at the top-left is normally on **Actual**, which uses each bead's real size. Pick 4–12 mm only if you want to try a bead at a different size.

### Changing the design
- **Move a bead:** drag it along the strand. The other beads slide over to make room.
- **Remove a bead:** drag it onto **Drop to remove** (bottom-right of the design), or click it and press **Delete**.
- **Edit a bead:** click it. On the right you can change its size, swap it for a different bead, move it earlier or later, duplicate it or delete it.
- **Undo / Redo** are at the top (or **Ctrl+Z** / **Ctrl+Shift+Z**). **Clear** removes everything, and Undo brings it back.

### Views
- **Snap to strand (on):** beads sit tightly on the cord the way the finished piece will look.
  - **Circle** shows the piece as a closed loop. The clasp sits at the top, and charms hang outward.
  - **Line** shows it laid out straight with a ruler in cm. Long necklaces wrap onto more than one row.
- **Snap to strand (off):** freeform mode. Place beads anywhere to play with ideas. Turn on **Snap to grid** to line them up neatly. When you switch snapping back on, the beads go onto the strand in clockwise order, starting from the top.

### Saving and sharing
- Your design **saves automatically** in the browser you're using. It isn't shared between devices or browsers.
- Click the design name at the top-left to rename it.
- **Export** downloads the design as a picture (an SVG file).

### Keyboard shortcuts
| Keys | What it does |
|---|---|
| Delete / Backspace | Remove the selected bead |
| ← / → | Select the previous / next bead |
| Alt + ← / → | Move the selected bead earlier / later |
| Ctrl + D | Duplicate the selected bead |
| Ctrl + Z / Ctrl + Shift + Z | Undo / Redo |
| Esc | Deselect |

---

## 2. Getting the size right

Use the **Size & fit** panel on the right. The **Size chart ↗** button at the top of the panel opens [our size charts on Google Drive](https://drive.google.com/drive/folders/1k7GzinsIIMmA55CzdzUNQu6xBWj1EDvs), which have the bracelet, necklace, ring and anklet guides. It's hidden for keychains, which don't need one.

1. Choose **Bracelet**, **Necklace**, **Ring** or **Keychain**.
2. **Bracelet:** enter the **wrist measurement** in cm. Measure snugly around the wrist bone, or tap a preset (XS 14 – XXL 19). Then choose how loose it should feel:
   - **Exact** = no extra room
   - **Snug** = +1 cm
   - **Comfort** = +1.5 cm (the default)
   - **Loose** = +2 cm
   - **Auto** = adds more room for chunkier beads, which take up space on the inside of the bracelet

   **Necklace:** enter the finished length in cm, or tap one of the lengths from our necklace chart: 14″, 16″, 18″, 20″, 24″, 30″ or 33″.

   **Ring:** pick the ring size (US / UK, from our ring chart). Or wrap a paper strip around the finger and type its length in mm. Because the beads sit *outside* the finger, the cord running through them has to be longer than the finger by π × the bead thickness. The studio adds that for you. It also shows the **inner opening**, which should come out close to the finger size.

   **Keychain:** there's no size to hit. Keychains are custom, so the studio just shows the length. The "rough length" box is only used to size the suggested designs. Keychains open in the **Line** view.
3. **Bracelets and necklaces only:** choose the **closure**. A stretch cord adds nothing. A clasp adds its own length: magnetic 12 mm, lobster 15 mm, toggle 22 mm, or type your own.

The studio then shows:
- **Exact fit** (green): within ±3 mm of the target. You can change that tolerance.
- **Too short** (orange) or **Too long** (red), with the difference in mm.
- A tip like **"Add ≈ 2 × 8 mm Pink Gem"**, with a one-click button that does it for you.
- A small table showing the same fix with other bead sizes.
- **Inner opening** (bracelets): roughly how big the hole inside the bracelet is. It shows orange when that's smaller than the wrist, which usually means you should add a bead.
- **Bead list:** how many of each bead you need, like a shopping list.

How the length is worked out: every bead adds its width along the cord, and the closure adds its length on top. Charms and bails only add their small loop (about 3 mm), because they hang off the cord instead of sitting on it.

---

## 3. Letting the studio suggest a design

Click **✨ Suggest design** (top-right) or the **Suggest** tab.

1. Pick a **palette**: Blush, Ocean, Sunset, Earth, Mono, Pastel, Jewel, or Surprise.
2. Browse the six layouts: **Symmetrical, Alternating, Gradient/Ombré, Centerpiece Focal, Graduated, Boho Mix**.
3. Click **Apply** on the one you like, then change anything you want.

Suggestions use our gems and pearls as the main beads and our gold or silver spacers between them. The Centerpiece design puts one of our charms in the middle. Each one is already sized to fit your target length. **Shuffle** gives you new combinations.

---

## 4. Adding new beads

### The easy way: the ＋ Add bead button

1. In the **Beads** tab, click **＋ Add bead**.
2. **First time only:** the studio asks for a GitHub access token, so it's allowed to save beads to the repository. The token is remembered in that browser. Which kind you need depends on whose account you're using:
   - **Your own GitHub account (collaborator):** accept the collaborator invitation first. Then create a **classic** token with only **public_repo** ticked; the setup screen has a link that ticks it for you. GitHub's fine-grained tokens can't edit a repository owned by someone else's personal account.
   - **The Simbajon account (owner):** create a **fine-grained** token for **new-bead-designer** only, with **Contents: Read and write**.

   Pick the matching option on the setup screen and follow its steps.
3. **Choose a photo** of one bead, or drag it in. A photo on white paper or plain cloth is fine: leave **Remove plain background** ticked and use the slider until only the bead is left. A PNG that's already cut out is used as it is.
4. Fill in:
   - the **name**, for example *Sky Blue Crystal*
   - the **type**: Gems, Pearls, Spacers, Charms, Bails, or a new type
   - the **colour**: this decides which palettes use the bead (see the colour table below)
   - the **real size in mm** of the longest side, measured with a ruler
   - **how it goes on the cord**: *through it* like a bead, or *hangs from a loop* like a charm. Charms and bails switch to "hangs" automatically.
5. Check the **real-size check**, which shows the new bead next to one of your gems at true scale. Then click **Save bead**.

The bead can be used straight away. It's on the website for everyone a minute or two later, once GitHub rebuilds the site. Photos added this way don't have to match the scale of the old photos, because the size you type is used.

**To fix or remove a bead:** click it on the canvas, then **Edit this bead's details** (right-hand panel). You can change its name, size or how it hangs, or **Delete bead**. To change a bead's type or colour, delete it and add it again.

> If you add beads with the button and *also* work with the files on your computer, run `git pull` before changing anything locally. The button saves straight to GitHub.

### The manual way: folders and naming rules

All the bead photos live in **`assets/beads/`**. The folders a photo is in, and the words in its file name, tell the studio what the bead is. **Following these rules is how a new bead shows up correctly.**

### The pattern

```
assets/beads/<type>/<colour>/<name>.png
```

Examples:

```
assets/beads/gems/blue/cornflower gem.png
assets/beads/pearls/warm/small warm pearl.png
assets/beads/spacers/gold/gold cube spacer.png
assets/beads/charms/silver/silver cherry charm.png
assets/beads/bails/silver/silver spacer bail.png
```

### 1st folder: the type

| Folder | Shows under | How it's used |
|---|---|---|
| `gems` | Gems | Main beads in suggestions |
| `pearls` | Pearls | Main beads in suggestions |
| `spacers` | Spacers | Small beads between the main ones |
| `charms` | Charms | Hang from the cord; used as the centerpiece |
| `bails` | Bails | Hang from the cord |
| `roundglass` | Round Glass | Shows in the list (not used in suggestions yet) |

You can make a new type folder, for example `wood`. It shows up as its own section, but suggestions won't use it.

### 2nd folder: the colour

Always write the colour folder in lowercase. These colours connect a bead to the suggestion palettes:

| Colour folder | Palettes it joins |
|---|---|
| `pink` | Blush, Pastel |
| `red` | Sunset, Jewel |
| `orange` | Sunset, Earth |
| `warm` | Sunset, Earth, Blush |
| `green` | Earth, Ocean |
| `blue` | Ocean |
| `cool` | Ocean, Pastel |
| `violet` | Jewel |
| `white` / `clear` | Mono, Pastel |
| `black` | Mono |
| `gold` | Gold spacers and charms (Blush, Sunset, Earth palettes) |
| `silver` | Silver spacers and charms (Ocean, Mono, Pastel, Jewel palettes) |

A new colour folder, like `brown`, still works and gets its own colour button. It just won't be picked by a palette, only by **Surprise**.

### The file name

- **Write it the way you want it displayed, in lowercase with spaces.** `cornflower gem.png` shows as **Cornflower Gem**.
- **Start with the colour or metal**, like the existing files (`gold bee charm`, `silver flat circle spacer`). It keeps the list easy to read.
- **Use size words if it helps** (`small`, `big`, `super small`), like the pearls. The real size is measured from the photo, not read from the name.
- **These words in the name change how the bead sits:**
  - **`charm`**: hangs from its loop at the top (bee, cherry, dolphin…).
  - **`bail`**: hangs from the tube at its top.
  - **`spacer` + `charm`** together (like `silver apple spacer charm`): the cord goes *through* it like a normal bead.
  - **Anything else**: the cord goes through the middle.
- **Two beads can share a name** in different colour folders. The studio adds the colour to tell them apart, for example *Maroon Gem (red)* and *Maroon Gem (violet)*.
- **The same picture saved twice** is only listed once.

### How to take and prepare the photo

The studio measures each bead's real size from its photo. That only works if **every photo is made the same way as the existing ones**:

1. **PNG with a transparent background.** Photos with a background, like `roundglass/red/15mm.png`, are skipped.
2. **Same camera scale as the others.** Our photos use a 300 × 300 px canvas, where an 8 mm gem is about 60 px wide (7.5 px per mm). Shoot and crop new beads the same way.
3. **Bead in the middle of the canvas.**
4. **Cord running left to right.** For spacers and other beads, the hole should be horizontal in the photo. For charms, the loop should be at the top.

### After adding photos: rebuild the bead list

The website reads its bead list from **`assets/beads/catalog.js`**. After adding, removing or renaming photos, rebuild that file.

First time only, install Python from https://www.python.org/downloads (tick **"Add python.exe to PATH"**), then run:

```
py -m pip install pillow
```

Every time, in the VS Code terminal (**Ctrl + `**) from the `new-bead-designer` folder, run:

```
py tools\build_bead_catalog.py
```

If `py` doesn't work, use `python` instead. It prints how many beads it found and lists any it skipped, with the reason. Then open `index.html` (or [publish](#6-publishing-changes-to-the-website)) to see the new beads.

---

## 5. Fixing a bead's name, size or how it hangs

The easiest way is **Edit this bead's details** in the studio (section 4). You can also open `assets/beads/catalog.js` in VS Code and edit it by hand. Each bead is one line. **Your edits are kept** when you rebuild the list later. You can change these parts of a line:

| Field | What it means | Example |
|---|---|---|
| `"name"` | Name shown in the studio | `"name": "Sky Blue Crystal"` |
| `"mm"` | Real size in mm (the longest side) | `"mm": 8` |
| `"kind"` | `"bead"` = cord goes through it, `"dangle"` = it hangs | `"kind": "dangle"` |
| `"anchor"` | Where it hangs from, as [left→right, top→bottom] from 0 to 1 | `"anchor": [0.5, 0.04]` |
| `"alongMm"` | For hanging pieces: how much cord the loop takes | `"alongMm": 3` |
| `"tags"` | Which palettes it joins | `"tags": ["ocean", "cool"]` |

If **every** bead looks slightly too big or too small, change `"pxPerMm"` near the top of the file instead. Use a higher number to make beads smaller. It's currently `7.5`, which means an 8 mm gem is 60 px.

Keep the punctuation exactly as it is: double quotes, commas between fields, and no comma after the last bead in the list. If the studio stops showing our beads after an edit, a missing or extra comma is the usual cause.

---

## 6. Publishing changes to the website

Changes only reach the website after they're pushed to GitHub.

**With GitHub Desktop**
1. Open GitHub Desktop and choose the **new-bead-designer** repository.
2. Your changed files are listed on the left. Write a short summary (for example *"Add three new pearls"*) and click **Commit to main**.
3. Click **Push origin**.

**Or in the VS Code terminal**
```
git add .
git commit -m "Add three new pearls"
git push
```

The website updates a minute or two later. If you still see the old version, press **Ctrl + Shift + R** to refresh.

> Everything in `assets/beads/` is public once it's pushed. The **`assets/raw and edited/`** folder (original and work-in-progress photos) is never uploaded, because `.gitignore` keeps it private.

---

## 7. Troubleshooting

| Problem | Fix |
|---|---|
| The studio says **"Bead list not found"** | `assets/beads/catalog.js` is missing, or a hand edit broke it (check the commas). Rebuild it (section 4) and push. |
| A new bead doesn't appear | Rebuild the list (section 4). Check the script's "skipped" messages. The photo must be a PNG with a transparent background. |
| A bead looks the wrong size | Set its `"mm"` in `catalog.js` (section 5), or check the photo was taken at the same scale as the others. |
| A charm hangs from the wrong spot | Change its `"anchor"` in `catalog.js` (section 5). |
| Add bead says GitHub didn't accept the token | The token is mistyped or has expired. Click **disconnect** at the bottom of the Add bead window and connect again with a new token. |
| Add bead says the token isn't allowed to change the repository | Collaborator: make sure you accepted the invitation, and that the classic token has **public_repo** ticked. Owner: create the fine-grained token again with **Only select repositories → new-bead-designer** and **Contents: Read and write**. |
| Bits of the bead disappear when removing the background | Move the slider toward **Gentle**, or photograph it on plain white paper with even light. |
| The website didn't update after pushing | Wait two minutes, then press Ctrl + Shift + R. |
| The design disappeared | Designs are saved per browser. Open the studio in the browser you used before. |
| The page is blank | Check your internet connection. The studio loads a few free tools from the internet when it opens. |

---

## 8. What's in this repo

```
index.html                    the whole studio (one file)
assets/beads/                 our bead photos, by type and colour (public)
assets/beads/catalog.js       the bead list the studio reads (built by the script)
assets/raw and edited/        original photos (private: never uploaded)
tools/build_bead_catalog.py   rebuilds catalog.js from the photos
```

The studio is a single HTML file using React, Tailwind CSS and SVG. It loads those from public CDNs, so there's no build step and no server.
