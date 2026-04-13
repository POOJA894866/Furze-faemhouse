# Furze Farmhouse – React Project Structure

A fully responsive React refactor of the Furze Farmhouse homepage, built with modular components and a centralized data management system via `content.json`.

---

## 📁 Project Structure

```
src/
├── components/
│   ├── common/
│   │   └── Button.jsx                 # Universal button component supporting 6 styles
│   ├── layout/
│   │   ├── Navigation.jsx             # Fixed top navigation with logo + links + Book CTA
│   │   └── Footer.jsx                 # Blue footer with nav, socials, legal links
│   ├── pages/
│   │   └── HomePage.jsx               # Main page renderer - maps sections to components
│   └── sections/                      # 12 section components (one per homepage section)
│       ├── Hero.jsx
│       ├── FeatureList.jsx
│       ├── SplitFeature.jsx           # Reusable for Retreat/Family/Escape/Place
│       ├── StepsGrid.jsx
│       ├── AmenitiesGrid.jsx
│       ├── CardsGrid.jsx
│       ├── HostingSplit.jsx
│       ├── StatsList.jsx
│       ├── FaqAccordion.jsx
│       ├── CtaHero.jsx
│       ├── ContactSplit.jsx
│       └── Newsletter.jsx
├── data/
│   └── content.json                   # Single source of truth for all content
├── styles/
│   ├── Global.css                     # Essential resets, design tokens, typography
│   ├── Button.css                     # Button system (6 modifiers + size variant)
│   ├── Navigation.css
│   ├── Footer.css
│   └── sections/
│       ├── Hero.css
│       ├── FeatureList.css
│       ├── SplitFeature.css
│       ├── StepsGrid.css
│       ├── AmenitiesGrid.css
│       ├── CardsGrid.css
│       ├── HostingSplit.css
│       ├── StatsList.css
│       ├── FaqAccordion.css
│       ├── CtaHero.css
│       ├── ContactSplit.css
│       └── Newsletter.css
├── assets/                            # Images referenced in content.json
│   ├── hero-farmhouse.jpg
│   ├── feature-dog.jpg
│   ├── feature-hot-tub.jpg
│   ├── ... (see reference/README.md for full list)
│   └── logo.png
├── App.jsx                            # Root component: Nav + HomePage + Footer
├── main.jsx                           # React entry point
└── index.css                          # (Legacy - can be removed)

public/                                # Static files
reference/                             # Original HTML reference files
├── index.html
├── content.json
└── README.md
```

---

## 🎯 Core Concepts

### 1. **Single Source of Truth: content.json**
All page content, structure, and links are defined in `/src/data/content.json`. This ensures:
- Easy updates without touching components
- Consistent data mapping across sections
- Reusable component logic

### 2. **Component-to-Section Mapping**
Each section type in `content.json` is matched to a React component:

| Section Type | Component | Used In |
|---|---|---|
| `hero` | `Hero.jsx` | Section 1 |
| `feature-list` | `FeatureList.jsx` | Section 2 |
| `split-feature-bg` | `SplitFeature.jsx` | Sections 3, 6, 9, 11 |
| `steps-grid` | `StepsGrid.jsx` | Section 4 |
| `amenities-grid` | `AmenitiesGrid.jsx` | Section 5 |
| `cards-grid` | `CardsGrid.jsx` | Section 7 |
| `hosting-split` | `HostingSplit.jsx` | Section 8 |
| `stats-grid` | `StatsList.jsx` | Section 10 |
| `faq-accordion` | `FaqAccordion.jsx` | Section 12 |
| `cta-hero` | `CtaHero.jsx` | Section 13 |
| `contact-split` | `ContactSplit.jsx` | Section 14 |
| `newsletter` | `Newsletter.jsx` | Section 15 |

### 3. **Button System**
Universal button component supporting all 6 styles from `content.json`:

```jsx
<Button label="Explore" href="#explore" style="outline-dark" size="sm" />
```

**Button Styles:**
- `primary` — Black fill (nav only)
- `primary-blue` — Blue fill (main conversions)
- `outline-dark` — Dark outline on light backgrounds
- `outline-white` — White outline on blue backgrounds
- `text-arrow` — Dark text + arrow on light backgrounds
- `text-arrow-white` — White text + arrow on blue backgrounds

**Size Modifiers:**
- Default: `10px 22px` padding
- `size="sm"`: `7px 16px` padding

### 4. **Design Tokens (CSS Variables)**
All colors, typography, and spacing defined in `Global.css`:

```css
--color-bg: #ffffff
--color-blue: #3366dd
--color-light-blue: #b8ccee
--font-display: 'Playfair Display', Georgia, serif
--font-body: 'DM Sans', system-ui, sans-serif
--nav-height: 56px
--spacing-xl: 32px
--spacing-3xl: 80px
```

---

## 🔧 How It Works

### Data Flow
```
content.json
    ↓
HomePage.jsx (maps section type → component)
    ↓
Section Component (renders with data)
    ↓
HTML + CSS
```

### Example: Hero Section
**content.json:**
```json
{
  "id": "section-1-hero",
  "type": "hero",
  "heading": "Experience the Soul of the Scottish Countryside",
  "body": "Escape to a beautifully restored farmhouse...",
  "image": { "src": "assets/hero-farmhouse.jpg", "alt": "..." },
  "ctas": [
    { "label": "Explore", "href": "#explore", "style": "outline-white" },
    { "label": "Book", "href": "#book", "style": "outline-white" }
  ]
}
```

**Component (Hero.jsx):**
```jsx
const Hero = ({ data }) => {
  return (
    <section className="hero" id={data.id}>
      <img src={data.image.src} alt={data.image.alt} loading="eager" />
      <h1 className="hero__heading">{data.heading}</h1>
      <p className="hero__body">{data.body}</p>
      <div className="hero__ctas">
        {data.ctas.map(cta => (
          <Button label={cta.label} href={cta.href} style={cta.style} />
        ))}
      </div>
    </section>
  );
};
```

---

## 📱 Responsive Design

All components follow a mobile-first approach:

- **Mobile (< 600px):** Single column, stacked buttons, adjusted spacing
- **Tablet (600px – 1024px):** 2-column grids where applicable
- **Desktop (> 1024px):** Full layouts (3-4 columns, side-by-side splits)

Breakpoints defined in `Global.css` and individual section CSS files.

---

## 🎨 Styling Architecture

### CSS Strategy
- **Global resets & tokens** in `Global.css`
- **Component-scoped styles** in individual CSS files (BEM naming: `.component__element--modifier`)
- **No CSS-in-JS** — pure CSS for simplicity and performance
- **Accessible color contrast** — all text meets WCAG AA standards

### BEM Naming Example
```css
.split-feature { }              /* Block */
.split-feature__text { }        /* Element */
.split-feature__text--left { }  /* Modifier */
```

---

## 🔄 Updating Content

### To Update Homepage Content
1. Edit `/src/data/content.json`
2. Components automatically re-render with new data
3. No component code changes needed

### To Add a New Button Style
1. Add new modifier class to `Button.css`
2. Add mapping in `Button.jsx`
3. Use new style in `content.json`

### To Modify Section Layout
1. Edit section CSS file (e.g., `sections/Hero.css`)
2. Component structure stays the same
3. CSS only controls presentation

---

## 🚀 Key Features Implemented

✅ **Navigation**
- Fixed top bar with 3 zones (logo, links, CTA)
- Dropdown support for "More" menu
- Mobile-responsive

✅ **Hero Section**
- Full-viewport background image
- Dark overlay for text legibility
- Green gradient fallback

✅ **Feature List**
- 5 alternating image/text rows
- Responsive grid
- Error loading fallbacks

✅ **Split Layouts**
- Reusable `SplitFeature` for 4 different sections
- Text + image + optional subfeatures/stats/locations
- Image position toggleable

✅ **Process Steps**
- Dashed border container
- 3-step card grid
- Overlaid text on images

✅ **Amenities Grid**
- 4-column icon grid
- Responsive to 2 columns on tablet

✅ **Activities Cards**
- 3-column rounded image cards
- Centered heading + body

✅ **FAQ Accordion**
- First item open by default
- Smooth toggle animation
- Chevron rotation indicator

✅ **Contact Section**
- Embedded Google Maps iframe
- Contact info icons
- Small button variant for directions

✅ **Newsletter Signup**
- Joined input + button (appears connected)
- Success message on submit
- Disclaimer text

✅ **Footer**
- Logo + navigation links
- Social media icons (5 platforms)
- Legal links (privacy, terms, cookies)

---

## 🔗 Navigation Anchors

All internal links use hash anchors:
- `#explore-villa`
- `#activities`
- `#surroundings`
- `#explore`
- `#book`
- `#learn-more`
- `#discover`

These should be mapped to section IDs in `content.json` for smooth scroll navigation.

---

## 📋 Next Steps for Development

### Backend Integration
- [ ] Wire newsletter form to email service (Mailchimp, ConvertKit)
- [ ] Wire contact form to CMS / email provider
- [ ] Set up Google Maps embed with real coordinates

### Images
- [ ] Replace all placeholder images in `assets/`
- [ ] Optimize images for web (Squoosh, ImageOptim)
- [ ] Add 2x resolution for Retina displays
- [ ] Use WebP format with PNG fallback

### Analytics & SEO
- [ ] Add Google Analytics
- [ ] Implement Open Graph meta tags
- [ ] Add sitemap.xml
- [ ] Schema markup for structured data

### Performance
- [ ] Lazy load images
- [ ] Code-split sections (React.lazy)
- [ ] Minify CSS/JS
- [ ] Enable gzip compression

### Accessibility
- [ ] Add ARIA labels to buttons
- [ ] Keyboard navigation for dropdown menu
- [ ] Test with screen readers
- [ ] Color contrast audit

---

## 📖 Component API Reference

### Button
```jsx
<Button 
  label="Text"          // Required: button text
  href="#anchor"        // Optional: link destination
  style="primary-blue"  // Button style modifier
  size="sm"             // Optional: size modifier
  onClick={handler}     // Optional: click handler (renders as button)
/>
```

### Navigation
```jsx
<Navigation data={contentData.navigation} />
// data structure from content.json
```

### HomePage
```jsx
<HomePage />
// Renders all sections from content.json in order
```

### Section Component Example (Hero)
```jsx
<Hero data={sectionData} />
// sectionData from content.json[sections][0]
```

---

## 🐛 Troubleshooting

### Images not loading
- Check image paths in `content.json`
- Verify files exist in `assets/` folder
- Use relative paths: `assets/image-name.jpg`

### Styles not applying
- Ensure CSS file is imported in component
- Check class names match BEM convention
- Clear browser cache with Cmd+Shift+Delete

### Content.json not found
- Verify path in `HomePage.jsx` import
- Check file is in `/src/data/` folder
- JSON syntax must be valid (use JSON validator)

---

## 📄 License

This React conversion maintains the original design integrity of the Furze Farmhouse homepage while providing a scalable, component-based architecture for future development and maintenance.

---

Generated from: `/reference/index.html`, `/reference/content.json`, `/reference/README.md`
