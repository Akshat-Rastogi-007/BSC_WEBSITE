---
name: Academic Editorial
colors:
  surface: '#fcf8fa'
  surface-dim: '#dcd9db'
  surface-bright: '#fcf8fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f5'
  surface-container: '#f0edef'
  surface-container-high: '#eae7e9'
  surface-container-highest: '#e4e2e4'
  on-surface: '#1b1b1d'
  on-surface-variant: '#45464d'
  inverse-surface: '#303032'
  inverse-on-surface: '#f3f0f2'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#505f76'
  on-secondary: '#ffffff'
  secondary-container: '#d0e1fb'
  on-secondary-container: '#54647a'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#271901'
  on-tertiary-container: '#98805d'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#d3e4fe'
  secondary-fixed-dim: '#b7c8e1'
  on-secondary-fixed: '#0b1c30'
  on-secondary-fixed-variant: '#38485d'
  tertiary-fixed: '#fcdeb5'
  tertiary-fixed-dim: '#dec29a'
  on-tertiary-fixed: '#271901'
  on-tertiary-fixed-variant: '#574425'
  background: '#fcf8fa'
  on-background: '#1b1b1d'
  surface-variant: '#e4e2e4'
typography:
  display-lg:
    fontFamily: Playfair Display
    fontSize: 64px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Playfair Display
    fontSize: 40px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-lg:
    fontFamily: Playfair Display
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Playfair Display
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Libre Franklin
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.7'
  body-md:
    fontFamily: Libre Franklin
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-caps:
    fontFamily: Archivo Narrow
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.0'
    letterSpacing: 0.1em
spacing:
  unit: 8px
  section-gap: 128px
  container-max: 1120px
  gutter: 32px
  margin-mobile: 24px
---

## Brand & Style

This design system embodies the prestige of high-end academia fused with the intentionality of modern editorial design. It targets an audience that values intellectual depth, institutional authority, and curated clarity. 

The aesthetic leans heavily into **Modern Minimalism** with a **Bespoke Editorial** twist. It mimics the tactile sensation of a premium journal or a high-end broadsheet. Visual hierarchy is established not through heavy decoration, but through masterful typesetting, generous white space, and a restrained, sophisticated color palette. The UI should evoke a sense of quiet confidence, archival quality, and uncompromising focus.

## Colors

The palette is anchored by a deep "Ink Navy" and a warm, sophisticated "Paper White" background. This avoids the digital harshness of pure white (#FFFFFF), providing a more comfortable reading experience that feels grounded and physical.

- **Primary (Ink Navy):** Used for headlines, primary navigation, and high-emphasis elements.
- **Background (Paper):** A soft off-white that serves as the canvas for all content.
- **Secondary (Slate):** Used for metadata, secondary text, and subtle borders.
- **Accent:** Minimal use of a muted gold or deep burgundy may be used for specific call-outs, though the primary contrast should remain monochromatic and typographic.

## Typography

Typography is the core of the design system. The pairing of a high-contrast serif with a utilitarian, efficient sans-serif creates a "New York Times" meets "Modern SaaS" aesthetic.

- **Headlines:** Use Playfair Display for all major headings. It should be set with tight letter-spacing to emphasize its elegant, high-contrast strokes.
- **Body:** Use Libre Franklin for readability. The increased line-height (1.6 - 1.7) is critical to maintaining the editorial feel and preventing dense blocks of text.
- **Labels:** Use Archivo Narrow in uppercase for secondary information, categories, and small UI labels to provide a functional, data-driven contrast to the serif headings.

## Layout & Spacing

The layout philosophy is defined by "The Luxury of Space." We use a **Fixed Grid** model on desktop to create a centered, focused reading experience similar to a printed column.

- **Extreme Whitespace:** Sections should be separated by large gaps (128px+) to allow the eye to rest and emphasize the importance of each content block.
- **The 12-Column Grid:** On desktop, content usually occupies the central 8 columns for readability, leaving the outer columns for "marginalia" (asides, citations, or metadata).
- **Responsive Behavior:** On mobile, margins remain generous (24px) to ensure the text doesn't feel crowded against the device edges.

## Elevation & Depth

This design system rejects heavy shadows and multi-layered depth. Instead, it utilizes **Tonal Layers** and **Low-contrast Outlines**.

- **Flat Hierarchy:** Depth is communicated through color blocks (e.g., a slightly darker paper tone for a sidebar) rather than elevation.
- **Hairline Borders:** Use 1px borders in a muted slate color (#E2E8F0) to define sections without adding visual weight.
- **Zero Shadows:** Elements should feel like they are printed on the page, not floating above it. If a popover or menu is required, use a crisp hairline border with a very subtle, high-spread, low-opacity neutral shadow.

## Shapes

The shape language is **Architectural and Sharp**. To maintain the "official" and "bespoke" feel, we move away from the common "bubbly" web aesthetic.

- **Sharp Corners:** All primary buttons, input fields, and containers use a 0px border radius. This creates a more disciplined, structural appearance.
- **Structural Lines:** Use vertical and horizontal rules (hr) to organize content, echoing the layout of a traditional scholarly journal.

## Components

### Buttons
Primary buttons are rectangular with sharp corners, featuring a solid Ink Navy fill and white text. Secondary buttons use a hairline border. Interaction is signaled by subtle color shifts (e.g., Ink Navy to a very dark grey), never by movement or lifting shadows.

### Input Fields
Inputs are defined by a bottom-border only (minimalist style) or a full sharp-edged stroke. Labels use the `label-caps` style and sit strictly above the input.

### Cards & Containers
Avoid "boxed" cards where possible. Use whitespace or a single horizontal rule to separate content. If a container is necessary, it should use a subtle background tint (e.g., $background-paper but 2% darker) with no shadow and 0px radius.

### Lists & Citations
Lists should use custom markers (like a small serif "em-dash") rather than standard bullets. Citations and footnotes should be set in a smaller `body-sm` or `label-caps` style to distinguish them from the main narrative.

### Navigation
Global navigation is minimalist and text-based. Avoid icons where a clear word will suffice. Hover states should use a simple underline or a subtle weight change.