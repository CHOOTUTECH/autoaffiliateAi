---
name: Precision AI Marketing System
colors:
  surface: '#f9f9ff'
  surface-dim: '#d3daea'
  surface-bright: '#f9f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f0f3ff'
  surface-container: '#e7eefe'
  surface-container-high: '#e2e8f8'
  surface-container-highest: '#dce2f3'
  on-surface: '#151c27'
  on-surface-variant: '#464555'
  inverse-surface: '#2a313d'
  inverse-on-surface: '#ebf1ff'
  outline: '#777587'
  outline-variant: '#c7c4d8'
  surface-tint: '#4d44e3'
  primary: '#3525cd'
  on-primary: '#ffffff'
  primary-container: '#4f46e5'
  on-primary-container: '#dad7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#00687a'
  on-secondary: '#ffffff'
  secondary-container: '#57dffe'
  on-secondary-container: '#006172'
  tertiary: '#7e3000'
  on-tertiary: '#ffffff'
  tertiary-container: '#a44100'
  on-tertiary-container: '#ffd2be'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3323cc'
  secondary-fixed: '#acedff'
  secondary-fixed-dim: '#4cd7f6'
  on-secondary-fixed: '#001f26'
  on-secondary-fixed-variant: '#004e5c'
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb695'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7b2f00'
  background: '#f9f9ff'
  on-background: '#151c27'
  surface-variant: '#dce2f3'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  title-lg:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  container-max: 1440px
  edge-margin-desktop: 40px
  edge-margin-mobile: 20px
  gutter: 24px
  section-gap: 64px
  unit-xs: 4px
  unit-sm: 8px
  unit-md: 16px
  unit-lg: 24px
  unit-xl: 40px
---

## Brand & Style
The brand personality is authoritative yet approachable, focusing on the intersection of high-performance data and creative ease. The design system targets marketing professionals and affiliate entrepreneurs who value efficiency and clarity.

The visual style is **Corporate / Modern** with a strong influence from **Glassmorphism**. It prioritizes a "high-definition" feel characterized by extreme clarity, subtle depth through translucent layers, and a meticulous attention to whitespace. The interface should feel "light as air" but functionally dense where it matters, evoking a sense of calm control over complex AI-driven data.

## Colors
This design system utilizes a sophisticated light-mode palette that balances technical vibrancy with professional restraint. 

- **Primary & Secondary:** Used for high-level brand moments and key action states.
- **Accents:** Reserved for AI-driven insights or "smart" features to differentiate them from standard CRUD operations.
- **Semantic Colors:** Integrated with high legibility in mind, using soft backgrounds for status indicators.
- **Backgrounds:** A tiered system of `#F8FAFC` for the foundation and pure `#FFFFFF` for interactive surfaces to create a natural hierarchy.

## Typography
The typography system relies on **Inter** to deliver a neutral, highly legible experience across data-heavy dashboards. 

- **Weight Usage:** Use `600` for semantic headers and `700` only for large display hero sections.
- **Letter Spacing:** Tighten tracking slightly on larger headlines (`-0.02em`) to maintain a premium, editorial look.
- **Hierarchy:** Ensure a clear distinction between data labels (Label-SM) and actionable text (Label-MD).

## Layout & Spacing
The system follows a **Fixed Grid** philosophy for desktop to maintain Stripe-like precision, transitioning to a fluid model for mobile devices.

- **Desktop:** 12-column grid with a 1440px max-width, using 24px gutters.
- **Rhythm:** All spacing must be multiples of 4px or 8px. Use generous 64px gaps between major sections to prevent visual clutter.
- **Responsive Behavior:** On tablet, reduce edge margins to 32px. On mobile, stack all multi-column layouts and use 20px edge margins.

## Elevation & Depth
Depth is created through a combination of **Glassmorphism** and **Ambient Shadows**.

- **Glassmorphic Layers:** Navigation sidebars and floating headers should use a `backdrop-filter: blur(20px)` with a `rgba(255, 255, 255, 0.7)` background. Add a 1px white inner-border (top/left) to simulate light catching the edge of the glass.
- **Shadows:** Use extremely soft, multi-layered shadows for cards. Avoid harsh blacks; instead, use shadows tinted with the primary color: `0 10px 15px -3px rgba(79, 70, 229, 0.05)`.
- **Active States:** Elements being interacted with should "lift" slightly using a more pronounced, diffused shadow rather than a color change alone.

## Shapes
The shape language is consistently rounded to evoke a modern, approachable feel.

- **Standard Cards:** Must use a 20px (`1.25rem`) corner radius.
- **Buttons & Inputs:** Follow the `rounded-lg` (16px) standard for a cohesive look with cards.
- **Small Elements:** Chips and tags should use a fully pill-shaped (`9999px`) radius to distinguish them as secondary interactive units.

## Components
- **Buttons:** Primary buttons use a subtle gradient from `#4F46E5` to `#8B5CF6`. Shadow on hover increases in spread. Secondary buttons use a subtle border with a faint primary-tinted background.
- **Glassmorphic Sidebars:** Persistent sidebars should have a 1px right border in `#E5E7EB`. Use a vertical gradient highlight for active menu items.
- **Cards:** White background with 20px radius and a 1px border. On hover, the border color shifts to the primary color at 20% opacity.
- **Input Fields:** 1px solid `#E5E7EB` border. On focus, use a 4px outer glow in the primary color at 10% opacity.
- **Chips/Status:** Use low-saturation background tints of the semantic colors (Success, Warning, Danger) with high-saturation text for contrast and accessibility.
- **AI-Generated Content Blocks:** Give these a subtle, animated mesh-gradient border to signify they are dynamically generated.