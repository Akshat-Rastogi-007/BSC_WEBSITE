import re

with open('style.css', 'r') as f:
    css = f.read()

# 1. Replace the :root block completely
root_dark = """/* ---------- CSS Custom Properties (Design Tokens) ---------- */
:root {
  /* Surface & Background — Deep dark tones */
  --surface: #0f0f12;
  --surface-dim: #1a1a1f;
  --surface-bright: #161619;
  --surface-container-lowest: #0a0a0d;
  --surface-container-low: #121215;
  --surface-container: #1c1c20;
  --surface-container-high: #242428;
  --surface-container-highest: #2e2e33;

  /* Text Colors */
  --on-surface: #e8e5e0;
  --on-surface-variant: #9a9590;
  --on-primary: #0f0f12;

  /* Primary / Accent */
  --primary: #e8e5e0;
  --primary-container: #1e1b2e;
  --accent: #c9a84c;
  --accent-dim: #a68a3a;
  --accent-glow: rgba(201, 168, 76, 0.15);
  --secondary: #7a8899;

  /* Borders */
  --outline: #3a3a42;
  --outline-variant: #2a2a30;

  /* Inverse */
  --inverse-surface: #e8e5e0;
  --inverse-on-surface: #0f0f12;

  /* Spacing */
  --unit: 8px;
  --section-gap: 128px;
  --container-max: 1120px;
  --gutter: 32px;
  --margin-mobile: 24px;

  /* Transitions */
  --ease-smooth: cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
}"""

root_light = """/* ---------- CSS Custom Properties (Design Tokens) ---------- */
:root {
  /* Surface & Background */
  --surface: #fcf9f8;
  --surface-dim: #dcd9db;
  --surface-bright: #fcf9f8;
  --surface-container-lowest: #ffffff;
  --surface-container-low: #f6f3f5;
  --surface-container: #f0edef;
  --surface-container-high: #eae7e9;
  --surface-container-highest: #e4e2e4;

  /* Text Colors */
  --on-surface: #1b1b1d;
  --on-surface-variant: #45464d;
  --on-primary: #ffffff;

  /* Primary / Accent */
  --primary: #000000;
  --primary-container: #131b2e;
  --burgundy: #4a0e0e;
  --accent: #4a0e0e;
  --accent-dim: #702626;
  --accent-glow: rgba(74, 14, 14, 0.15);
  --secondary: #505f76;

  /* Borders */
  --outline: #76777d;
  --outline-variant: #c6c6cd;

  /* Inverse */
  --inverse-surface: #303032;
  --inverse-on-surface: #f3f0f2;

  /* Spacing */
  --unit: 8px;
  --section-gap: 128px;
  --container-max: 1120px;
  --gutter: 32px;
  --margin-mobile: 24px;

  /* Transitions */
  --ease-smooth: cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
}"""

css = css.replace(root_dark, root_light)

# 2. Header text change
css = css.replace("Academic Editorial Design System — Dark Theme\n   Deep charcoal/navy with warm amber accents", "Academic Editorial Design System\n   Based on Stitch \"Academic Editorial\" design spec")

# 3. body::before texture
body_before_dark = """/* Subtle noise texture */
body::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: -1;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.02'/%3E%3C/svg%3E");
}"""
body_before_light = """/* Paper texture noise overlay */
body::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: -1;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.03'/%3E%3C/svg%3E");
}"""
css = css.replace(body_before_dark, body_before_light)

# 4. .linen-overlay
linen_dark = """/* Subtle grid overlay */
.linen-overlay {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: -1;
  background-image: url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0IiBoZWlnaHQ9IjQiPgo8cmVjdCB3aWR0aD0iNCIgaGVpZ2h0PSI0IiBmaWxsPSIjMDAwIi8+CjxwYXRoIGQ9Ik0wIDBoNHYxSDB6bTAgMmg0djFIMHoiIGZpbGw9IiMxYTFhMWYiIGZpbGwtb3BhY2l0eT0iLjQiLz4KPC9zdmc+");
  opacity: 0.08;
}"""
linen_light = """/* Linen line pattern overlay */
.linen-overlay {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: -1;
  background-image: url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0IiBoZWlnaHQ9IjQiPgo8cmVjdCB3aWR0aD0iNCIgaGVpZ2h0PSI0IiBmaWxsPSIjZmZmIi8+CjxwYXRoIGQ9Ik0wIDBoNHYxSDB6bTAgMmg0djFIMHoiIGZpbGw9IiNlNWU1ZTUiIGZpbGwtb3BhY2l0eT0iLjQiLz4KPC9zdmc+");
  opacity: 0.2;
  mix-blend-mode: multiply;
}"""
css = css.replace(linen_dark, linen_light)

# 5. header background
css = css.replace("background: rgba(15, 15, 18, 0.7);", "background: rgba(252, 249, 248, 0.7);")
css = css.replace("background: rgba(15, 15, 18, 0.95);", "background: rgba(252, 249, 248, 0.95);")
css = css.replace("background: rgba(15, 15, 18, 0.98);", "background: rgba(252, 249, 248, 0.98);")
css = css.replace("background: rgba(15, 15, 18, 0.85);", "background: rgba(252, 249, 248, 0.85);")

# 6. hero overlay
css = css.replace("rgba(15,15,18,0.5)", "rgba(252,249,248,0.5)")

# 7. other rgba(201, 168, 76, x) elements (the amber accents -> burgundy or black)
css = css.replace("rgba(201, 168, 76, 0.04)", "rgba(0, 0, 0, 0.04)")
css = css.replace("rgba(201, 168, 76, 0.08)", "rgba(0, 0, 0, 0.08)")
css = css.replace("rgba(201, 168, 76, 0.05)", "rgba(74, 14, 14, 0.05)")
css = css.replace("rgba(201, 168, 76, 0.15)", "rgba(74, 14, 14, 0.15)")
css = css.replace("rgba(201, 168, 76, 0.2)", "rgba(74, 14, 14, 0.2)")
css = css.replace("rgba(201, 168, 76, 0.3)", "rgba(74, 14, 14, 0.3)")

with open('style.css', 'w') as f:
    f.write(css)
print("CSS updated successfully")
