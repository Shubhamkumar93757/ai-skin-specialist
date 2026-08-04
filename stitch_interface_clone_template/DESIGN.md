---
name: Clinical Intelligence
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#434654'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0354d8'
  primary: '#0052d6'
  on-primary: '#ffffff'
  primary-container: '#346df1'
  on-primary-container: '#fffeff'
  inverse-primary: '#b3c5ff'
  secondary: '#565e74'
  on-secondary: '#ffffff'
  secondary-container: '#dae2fd'
  on-secondary-container: '#5c647a'
  tertiary: '#565e68'
  on-tertiary: '#ffffff'
  tertiary-container: '#6f7681'
  on-tertiary-container: '#fffeff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b3c5ff'
  on-primary-fixed: '#00174a'
  on-primary-fixed-variant: '#003ea6'
  secondary-fixed: '#dae2fd'
  secondary-fixed-dim: '#bec6e0'
  on-secondary-fixed: '#131b2e'
  on-secondary-fixed-variant: '#3f465c'
  tertiary-fixed: '#dce3f0'
  tertiary-fixed-dim: '#c0c7d3'
  on-tertiary-fixed: '#151c25'
  on-tertiary-fixed-variant: '#404751'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Manrope
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Manrope
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  headline-lg-mobile:
    fontFamily: Manrope
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 32px
  xl: 48px
  container-max: 1200px
  gutter: 24px
---

## Brand & Style

The design system is rooted in the **Corporate / Modern** aesthetic with a specific focus on medical-grade precision and reliability. The visual narrative prioritizes clinical clarity and trust, essential for a healthcare application handling sensitive patient data.

The style leverages a structured, functional approach:
- **Clinical Minimalism:** Generous whitespace is used to reduce cognitive load during diagnosis and consultation.
- **Data Integrity:** UI elements are crisp and high-contrast to ensure no ambiguity in medical information display.
- **Trust-Centric:** A "safe" and professional atmosphere is established through a balanced use of cool tones and soft-edged containers that feel approachable yet authoritative.
- **High Utility:** Interaction patterns are predictable and accessible, aligning with the "First, do no harm" philosophy by preventing user error.

## Colors

The palette is anchored by "Clinical Blue," a hue chosen for its psychological associations with cleanliness, technology, and professional healthcare. 

- **Primary (#346DF1):** Used for primary actions and indicative of active AI analysis. It is vibrant enough to signal importance but deep enough to remain professional.
- **Secondary (#0F172A):** A deep navy used for primary headlines and high-contrast text, ensuring maximum legibility.
- **Tertiary (#EBF2FF):** A soft "Blue-Wash" used for secondary containers, highlights, and subtle callouts. It differentiates user-input areas from the general background.
- **Neutral (#64748B):** A slate gray used for supporting text, borders, and icon states to maintain a calm, non-distracting environment.
- **Success/Warning/Error:** Standard clinical semantic colors (Green #10B981, Amber #F59E0B, Red #EF4444) should be used sparingly for diagnostic status.

## Typography

This design system utilizes a dual-font strategy to balance character with utility. 

**Manrope** is used for headings. Its geometric but slightly softened terminals provide a modern, high-tech feel that suits an AI-driven product while remaining authoritative.

**Inter** is used for all functional body text, inputs, and labels. It is a systematic, highly legible typeface designed for screens, crucial for reading detailed medical transcripts and skin analysis results.

- **Weight Usage:** Use Medium (500) for labels and buttons to ensure they stand out against body copy.
- **Legibility:** Maintain a minimum 1.5x line-height for body content to facilitate easy reading of longer diagnostic reports.

## Layout & Spacing

The layout follows a **Fixed Grid** system for desktop to maintain a professional, "dashboard" feel, while transitioning to a fluid model for mobile.

- **Desktop:** 12-column grid with a 1200px max-width. Elements like "Patient Input" and "Doctor Response" should occupy a 5/7 or 6/6 split to emphasize the diagnostic results.
- **Tablet:** 8-column grid with 32px side margins.
- **Mobile:** 4-column fluid grid with 16px margins.
- **Rhythm:** An 8px linear scale is used for all internal component spacing to maintain a clean, mathematical alignment.

## Elevation & Depth

Visual hierarchy is established through **Tonal Layers** and **Low-Contrast Outlines** rather than heavy shadows. This reinforces the sterile and organized medical theme.

- **Level 0 (Background):** Solid white (#FFFFFF) or ultra-light gray (#F8FAFC).
- **Level 1 (Cards/Containers):** White background with a 1px solid border (#E2E8F0).
- **Interactive State:** Elements like hovered buttons or active input fields may use a very soft, diffused shadow (0px 4px 12px rgba(0, 0, 0, 0.05)) to indicate "lift."
- **Focus States:** Use a 2px primary-colored ring with a 2px offset for accessibility and HIPAA-compliant focus management.

## Shapes

The shape language uses **Rounded** (8px) corners as the standard. This strikes a balance between the precision of a sharp square and the overly casual nature of a pill shape.

- **Standard Elements:** Buttons, Cards, and Inputs use a 12px (rounded-lg) corner to feel modern and friendly.
- **Status Chips:** Small badges use a 4px (soft) radius to keep them distinct from larger interactive components.
- **Iconography:** Use a "Linear-Rounded" style for icons (2px stroke width, rounded caps) to match the UI's geometry.

## Components

### Buttons
- **Primary:** Solid Primary Blue background with White text. Used for "Analyze" or "Submit."
- **Secondary:** Outline Primary Blue with 1px border. Used for "Upload" or "Optional" actions.
- **Sizes:** Large (48px height) for main CTA, Medium (40px) for standard actions.

### Cards
- White background, 1px #E2E8F0 border, 12px border-radius.
- Internal padding should be consistent at 24px (md).

### Input Fields (Skin Image/Video)
- Dashed borders for upload zones (#CBD5E1) to indicate "drop zones."
- Use "Required" and "Optional" tags in the top right of the field using the `label-sm` typography.

### Status Indicators
- **AI Processing:** Pulsing primary blue animation or a shimmer effect on the results card.
- **HIPAA Badge:** A subtle footer or persistent header element with a lock icon and "HIPAA Compliant" text in Neutral Gray.

### Lists & Tables
- For medical history or skin concern lists, use 1px horizontal dividers between items with 16px vertical padding. No vertical borders.