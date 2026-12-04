---
paths:
  - "[UI source glob, e.g. src/app/**]"
---
# UI rules

Sources: [framework documentation, major version]; Nielsen, *10 Usability Heuristics*
(1994); WCAG 2.2 AA.

- Components: [library | own components]. Do not rebuild a control the library offers.
- No literal colors, sizes or spacing: tokens from `[design system path]`.
- Every screen has loading, empty and error states (Nielsen, heuristics 1 and 9).
- Visible text comes from `[translation files]`, never written in the template.
- Errors: form field error vs toast — [agreed rule]. Destructive actions ask for
  confirmation (Nielsen, heuristic 5).
- Check at widths: [list]. Keyboard navigation with visible focus.
- Verify: [lint and test commands for this area].
