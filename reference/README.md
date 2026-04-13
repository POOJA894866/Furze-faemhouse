# Furze Farmhouse — assets/ folder

Place all image files in this folder.
File names must match **exactly** as listed — they are referenced
directly in `index.html` and `content.json`.

---

## How images are loaded in the HTML

| Strategy | Where | Why |
|---|---|---|
| `loading="eager"` | Section 1 hero only | Above the fold — must appear immediately on page load |
| `loading="lazy"` | Every other image | Defers loading until near the viewport — improves performance |
| `onerror` fallback | Section 2 feature rows | Shows a coloured placeholder `<div>` if the image file is missing during development |

---

## Section 1 · Hero

| File name | Description | Min. size |
|---|---|---|
| `hero-farmhouse.jpg` | Stone farmhouse exterior with lush garden foreground | 1920 × 1080 px |

> A `<div class="hero__image-fallback">` renders a green gradient placeholder
> behind the photo while it loads — it disappears once the real image is ready.

---

## Section 2 · Feature List  (5 alternating image / text rows)

| File name | Row · Tag | Description | Display size |
|---|---|---|---|
| `feature-dog.jpg` | Row 1 · Essentials | White fluffy dog running through the garden | 340 × 255 px (4:3) |
| `feature-hot-tub.jpg` | Row 2 · Highlights | Outdoor hot tub with countryside in the background | 340 × 255 px (4:3) |
| `feature-garden-view.jpg` | Row 3 · Comfort | Garden path leading to open countryside and River Tay | 340 × 255 px (4:3) |
| `feature-river-sunset.jpg` | Row 4 · Access | Sunset over the River Tay with golden sky reflections | 340 × 255 px (4:3) |
| `feature-lindores-abbey.jpg` | Row 5 · Explore | Ivy-covered stone archway ruins of Lindores Abbey | 340 × 255 px (4:3) |

> Provide 2× resolution (680 × 510 px) for HiDPI / Retina screens.

---

## Section 3 · Retreat

| File name | Description | Display ratio |
|---|---|---|
| `section3-garden-field.jpg` | Countryside field, wooden fence posts, blue sky | 4:3.5 (right column) |

---

## Section 4 · Process  (3 step cards with photo backgrounds)

| File name | Step number | Description |
|---|---|---|
| `step1-booking.jpg` | One | Open diary and phone showing a booking calendar |
| `step2-phone.jpg` | Two | Person holding phone receiving a confirmation message |
| `step3-living-room.jpg` | Three | Warm living room interior with sofa and standing lamp |

> Displayed as **portrait cards (3:3.5 ratio)**.
> Each card has a dark bottom-gradient overlay so the overlaid white text
> (step number · heading · subline · Learn More) stays legible.

---

## Section 6 · Family

| File name | Description | Display ratio |
|---|---|---|
| `section6-living-room.jpg` | Bright living room with French doors opening onto garden | 4:3.5 (left column) |

---

## Section 7 · Activities  (3-col card grid)

| File name | Card heading | Description | Display ratio |
|---|---|---|---|
| `activity-river-morning.jpg` | Quite Mornings by the River Tay | Sunrise or morning view with river in background | 4:3 |
| `activity-golf.jpg` | Golf courses nearby | Golf course with open countryside and water | 4:3 |
| `activity-motorbike.jpg` | Motor racing and skydiving | Motorbike parked in a green landscape | 4:3 |

> Heading + body text sits below each card image (centred text).

---

## Section 8 · Hosting and Gatherings

| File name | Description | Display ratio |
|---|---|---|
| `section8-yoga.jpg` | Group doing yoga outdoors at golden-hour sunset | 4:4 square (left column) |

---

## Section 9 · Escape

| File name | Description | Display ratio |
|---|---|---|
| `section9-window.jpg` | Potted plant on a windowsill overlooking countryside rooftops | 4:3.5 (left column) |

---

## Section 11 · Place / Newburgh

| File name | Description | Display ratio |
|---|---|---|
| `section11-newburgh.jpg` | Newburgh countryside — trees with River Tay visible beyond | 4:3 (right column) |

---

## Section 13 · CTA Escape

| File name | Description | Display ratio |
|---|---|---|
| `section13-bedroom.jpg` | Master bedroom with two bedside lamps and towels on bed | 16:9 wide, max 700 px |

> Displayed centred **below** the Book / Inquire CTA buttons.

---

## Logo

| File name | Used in | Container size |
|---|---|---|
| `logo.png` | `<nav>` top-left | 38 × 38 px circular, dark background |
| `logo.png` | `<footer>` bottom-left | 36 × 36 px circular, translucent white background |

> Supply a white SVG or PNG with a transparent background for best results.

---

## Recommended file formats

| Format | Use for |
|---|---|
| `.webp` | All photographs — smaller file size, same quality (preferred) |
| `.jpg` | Fallback for browsers without WebP support |
| `.png` | Logo only (requires transparency) |

> **Tip:** Serve WebP with a `.jpg` fallback using a `<picture>` element
> for maximum browser compatibility and performance.
