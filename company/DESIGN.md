# LandRealestate Design System

**Version 0.3 · 21 November 2026 · Internal design proposal**

[Open the interactive HTML guide](design-system.html) · [Brand record](brand.md) · [Previous design direction](brand-assets/area-design-v0.1.md)

Internal use only. The owner confirmed on 21 November 2026 that the public Netlify project will host the company website; this guide and its HTML companion remain internal. Website requirements are tracked in the [company website PRD](../projects/company-website/PRD.md).

This system covers the company website, property and development pages, commercial fit-out case studies, and related interfaces. The specification defines design tokens and component behaviour. The HTML companion shows their appearance and lets reviewers exercise core states.

## Brand direction

The current visual direction follows the owner-supplied Estately reference with an independently composed LandRealestate interface. Use white information cards, generous rounded corners, a Soft Peach-to-Sky background, ink actions, broad photography and a separate property summary. Kepler Std Regular remains the editorial typeface. Standard-width sans-serif replaces narrow interface type to improve legibility.

- **Property development:** lead with context, site location, design and verified development stage.
- **Real estate agency:** prioritise location, area or floor plan, verified listing status and a clear view-details action.
- **Commercial fit-outs:** use approved photographs, confirmed scope and deliverables. Match the viewpoint of before-and-after photographs where possible.
- **Identity:** use the supplied LandRealestate horizontal logo in the website header, footer and brand identity section. Use a 24 px icon grid and consistent 2 px strokes. Pair unfamiliar icons with text.

## Colour tokens

| Token | Value | Use |
| --- | --- | --- |
| `color.brand.primary` | `#17191A` | Ink. Navigation, editorial headings, primary actions and site boundaries. |
| `color.brand.soft` | `#E8F1F5` | Mist. Selection backgrounds and property attributes. |
| `color.surface.base` | `#FFFFFF` | Reading surfaces, cards and input backgrounds. |
| `color.surface.subtle` | `#FFF2E3` | Soft Peach. Light editorial sections. |
| `color.surface.feature` | `#E0EFF7` | Sky. Feature blocks, paired with Soft Peach and Divider. |
| `color.text.primary` | `#202223` | Charcoal. Body text, labels and standard icons. |
| `color.text.secondary` | `#60666B` | Supporting text, captions and metadata. |
| `color.text.inverse` | `#FFFFFF` | Dark surfaces and sufficiently dark image overlays. |
| `color.border.divider` | `#DFE3E6` | Quiet separators. |
| `color.border.control` | `#7A8288` | Control outlines and field borders. |
| `color.focus.ring` | `#202223` / `#FFFFFF` | A 2 px ring with a 4 px offset. Use the inverse variant on dark surfaces. |

Use ink text on white and light gradient surfaces. Use white text on ink actions. Target at least 4.5:1 for standard text and 3:1 for large text and boundaries needed to identify controls. Status colours retain their semantic roles independently of the brand palette.

### Validation and feedback

| Role | Foreground and border | Background | Behaviour |
| --- | --- | --- | --- |
| Default or hint | `#60666B` / `#7A8288` | `#FFFFFF` | Put format, unit or constraints beside the input. |
| Information | `#204E70` | `#EAF3FA` | Describe the current state or next action. |
| Success | `#255B40` | `#E9F4EB` | Name the completed action. |
| Warning | `#754707` | `#FFF3DA` | Explain the consequence and available choices. |
| Error | `#A13232` | `#FBEDED` | State what failed and how to fix it. |

Always pair status colour with text. Put field errors beside their controls, set `aria-invalid`, and connect hints and errors with `aria-describedby`. Preserve values after a failed submission. For forms with multiple invalid fields, provide a summary that links to them. Use a polite status region for save results and significant loading changes. Reserve semantic success green for completed actions. Use the brand selection treatment for checked or selected states.

## Typography

**Kepler Std Regular (400)** is the intended typeface for editorial display, headings, body copy, the contact strip and featured numbers. This matches the typeface and weight used in the requested reference sections. Standard-width Helvetica Neue or Arial supports interface controls, navigation and compact metadata. Use natural letter spacing and normal font stretch.

| Role | Family | Desktop size / line height | Mobile size / line height | Weight |
| --- | --- | --- | --- | --- |
| Editorial display / H1 | Kepler Std | 56 / 62 px | 36 / 42 px | 400 |
| Section / H2 | Kepler Std | 40 / 50 px | 28 / 34 px | 400 |
| Project / H3 | Kepler Std | 24 / 30 px | 22 / 28 px | 400 |
| Metric | Kepler Std | 32 / 38 px | 28 / 34 px | 400 |
| Editorial body and contact strip | Kepler Std | 17 / 26 px | 16 / 24 px | 400 |
| Labels and controls | Helvetica Neue | 16 / 22 px | 16 / 22 px | 500–600 |
| Metadata | Helvetica Neue | 14 / 20 px | 14 / 20 px | 400–500 |

**Font stacks:** Kepler Std → Baskerville → Georgia → serif. Helvetica Neue → Arial → sans-serif for controls. The HTML preserves Kepler as the intended editorial family. Exact Kepler rendering requires an authorised web font project or a locally available face. [Adobe Fonts web setup](https://helpx.adobe.com/fonts/web/introduction/add-fonts-website.html)

Keep serif letter spacing at its natural setting. Use one main H1 and nest headings by content. Aim for 45–70 characters per line for sustained reading. Use tabular numbers where values are compared and keep numbers with their units.

## Layout and motion

- **Desktop, 1024 px and up:** 12 columns, 1440 px maximum content width, 24 px gutters and 40–64 px margins.
- **Tablet, 768–1023 px:** 8 columns with 24 px gutters and margins.
- **Mobile, below 768 px:** 4 columns with 16 px gutters and margins. Stack editorial text before its image. Switch to a disclosure-based global menu. Card grids use two columns where content fits and one column on compact phones. Check wrapping, touch targets and overflow at 320 px and with enlarged text.
- **Spacing:** 4, 8, 12, 16, 24, 32, 48, 64 and 96 px. Standard section spacing is 48–96 px, and field-group spacing is 16–24 px.
- **Shape:** 32 px feature sections, 24 px image and information cards, 16 px nested panels, 14 px input fields and pill-shaped buttons and filters. Keep a 16–24 px gap between image and summary. Use borders to identify controls and avoid heavy shadows.
- **Motion:** 150–200 ms for colour and state transitions. Respect reduced-motion preferences. Carousels use manual navigation by default.

## Component standards

| Component | Variants and dimensions | Usage and interaction |
| --- | --- | --- |
| Buttons | Primary, secondary, tertiary, destructive, inverse and icon. Heights 44, 48 and 56 px. Pill radius; horizontal padding 24 px. Icon-only target 44 × 44 px. | Prioritise one action per group. Use a link for navigation and a button for an action. Label icon-only controls. Confirm consequential destructive actions with precise language. |
| Dropdowns | Native select with default, selected, disabled, hint and invalid states. Disclosure menu for short link or action lists. | Keep the label visible. For a custom disclosure, Escape closes the panel and returns focus to the trigger. |
| Cards | Property, image-led case study, service, metric and text cover. | Property content follows name, location, verified attributes and detail action. Use 4:3 imagery for listing cards. Include source and date when a metric changes over time. Use the text-cover variant when photography is unavailable. |
| Carousel | One visible item, previous and next controls, current position. | Keep controls outside the moving content. Announce progress. Preserve focus when items change and keep hidden slides out of the focus order. |
| Range slider | Native range, labelled minimum/maximum and step with live numeric readout. | Support arrow keys. Offer an exact-value field if the task requires precision. |
| Forms | Text, textarea, select, radio and checkbox groups. | Use persistent labels, fieldsets for related choices, visible error text and a clear success state. Keep controls legible in the disabled state. |
| Avatar | Circles of 24, 32, 40 and 56 px. Photo, initials and neutral placeholder. | Use authorised photos. Use empty alternative text or hide the graphic when the name appears beside it. |
| Navigation | Global navigation, mobile menu, breadcrumbs, tabs and pagination. | Preserve reading and focus order. Use `aria-current` for the current page. Use arrow keys within tab groups and expose selected state. |
| Footer | Wordmark, location, site links and policy links where applicable. | Use verified contact information and valid links. Stack columns in reading order on mobile. |
| Badge and chip | Read-only property or status label, selectable filter. | Use plain content for labels and buttons for selectable chips. Indicate selection and status with text or an accessible state. |
| Accordion | Native disclosure for compact supplementary content. | Use a clear heading as the trigger and expose its expanded state. |
| Search | Persistent text label, clear action and results count. | Update results as the query changes, announce the count and provide a reset action when there are no matches. |
| Switch and progress | Labelled binary switch and determinate progress. | Use a switch for an immediate on/off preference. Use progress for a measured task and state the value in text where helpful. |
| Data tables | Header row, units, values, empty state and pagination if needed. | Associate headers with cells. Allow keyboard-accessible horizontal overflow on narrow screens when columns must remain visible. |
| Dialog | Details and confirmation. | Use a labelled modal. Keep focus inside it, support Escape and return focus to its trigger. |
| Alerts, loading and empty states | Information, success, warning and error banners, loading indicator and empty-content recovery. | Preserve layout during loading. Name the operation in progress. Provide a relevant next action when no results match. |

### Component state matrix

| Component | Rest and hover | Focus and activation | Feedback and recovery |
| --- | --- | --- | --- |
| Primary button | Ink fill with white label. Darker fill on hover. | 2 px ring and pressed feedback. | Loading locks repeated activation and keeps width. Disabled uses a muted surface and a legible label. |
| Secondary and tertiary | Control outline for secondary and an underlined action for tertiary. | Retain the label and focus ring on all supported backgrounds. | Use a clear alternative action or an explanation when a control is unavailable. |
| Destructive button | Error foreground or fill with visible text. | Confirmation names what will be cleared. Cancel receives initial focus. | Keep error and completion feedback close to the action. |
| Select and form field | Control border, visible label and optional hint. | Identify focus with the ring. Native options remain keyboard accessible. | Error border and associated message. Keep input values during loading and validation. |
| Tabs, navigation and chips | Readable text and visible grouping. | Expose selected or current state independently of colour. | Use the active label, panel association or current-page indicator. |
| Cards, slider and carousel | Display meaningful content with visible available actions. | Keep control order stable and make the range value available to keyboard and screen readers. | Use the text-cover card when the image is unavailable. Announce carousel position and let users change direction. |

### State checklist

For each applicable component, review default, hover, pressed, focus, selected, disabled, loading, empty, error and success. Use visible focus and retain a readable label in every state. Test mouse, keyboard and touch access. Verify long content, disabled interactions, reduced motion, validation at the field and the recovery path. Form interactions in the HTML affect the current preview only. The project card uses previously recorded public information about Koya Residences, whose developer is Lantona.

## Imagery and release review

Show enough landscape, architecture or interior context for the viewer to understand scale and surroundings. Keep real properties tied to their approved assets and distinguish renderings where necessary. Check desktop and phone crops, focus order, labels, contrast and incomplete-content states. Update the Markdown, HTML and asset index together when visual decisions change.


## Responsive feature composition

Desktop uses a heading spanning the width, then a wide photograph next to a narrower property summary. Place a full-width rounded shortcut or filter bar beneath them. On tablet, preserve the summary column only while both columns remain readable. Below 768 px, stack heading, image, summary and filter bar. Controls have a minimum 44 px touch target. Phone filters become full-width rows and navigation uses a keyboard-operable disclosure.

## Version history

Version 0.3 replaces the green-and-stone theme with ink actions, soft peach and sky surfaces, rounded cards and a property-led composition. Editorial font families remain unchanged. Interface text now uses a standard-width sans-serif stack.


## Logo

[Download the transparent logo](brand-assets/landrealestate-logo-v1.png) · [Asset provenance](brand-assets/logo-v1.md)

The horizontal lockup pairs the architectural LR symbol with the LandRealestate wordmark. Use the complete supplied artwork. Keep its original aspect ratio and reserve clear space equal to at least one quarter of the symbol height on all sides.

- Header and footer use a 260 px image box on desktop and up to 200 px on mobile (52vw on compact widths), including the transparent canvas built into the asset.
- Use the dark original on white or a quiet pale surface. Keep detailed imagery outside its clear space.
- Scale the symbol and lettering together. Use a 200 px lockup where space allows. Compact navigation may reduce it to 52vw; check the visible letterforms at the final display size.
- Provide the accessible name “LandRealestate home” when the lockup links to the page top or homepage.
- The current supplied asset is a 2172 × 724 transparent raster PNG generated with ImageGen. Its lettering is drawn artwork. Kepler Std remains the typography specification for live editorial text.

The owner requested placement of this asset in the website preview and design system on 21 November 2026.
