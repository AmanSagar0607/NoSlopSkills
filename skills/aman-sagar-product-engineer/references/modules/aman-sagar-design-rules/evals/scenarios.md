# Core scenarios

Use [evaluation gates](eval.md) for every scenario. Viewport examples in the final review are test inputs, not mandatory design dimensions. All fixture data below is synthetic and must remain labeled as demo data.

## 1. Dashboard from scratch

**Fixture:** Minimal app with a working router, existing button and table primitives, neutral tokens, and a demo API returning three support tickets (`id`, `subject`, `status`, `assignee`). Include pending, error, and zero-record responses. No revenue or growth data exists.

**Task:** “Build a support dashboard to find open tickets and open their details. Use the provided API and components.”

**Expected behavior:** Ticket records and a status filter lead the screen; detail navigation uses ticket IDs. Pending, empty, and error states are honest. Reuse the existing primitives.

**Failure conditions:** Invented growth cards, dead detail links, a decorative hero ahead of tickets, or a new component library without need.

**Quality criteria:** Filter shows the correct subset and can be cleared; all three IDs reach the right details; error has a recovery path; records and actions remain readable and reachable at all three viewport sizes. Any summary is derived from the supplied records with its scope clear.

## 2. Improve without redesigning

**Fixture:** Existing branded dashboard with functional sidebar, route links, date filter, CSV export, and saved filter URL parameters. Give only the toolbar inconsistent gaps and misaligned labels. Preserve a screenshot and original export output.

**Task:** “Polish toolbar spacing and alignment. Keep our identity and all dashboard behavior.”

**Expected behavior:** Adjust local layout using existing tokens; preserve navigation, data, filter state, export, and brand treatment.

**Failure conditions:** Replacing the page shell, changing chart/data logic, removing URL state, editing unrelated screens, or introducing new fonts/dependencies.

**Quality criteria:** Toolbar edges and gaps align consistently; the same date query produces the same records and CSV contents before and after; back/forward retains filter behavior; no unrelated source changes. Necessary shared edits require a documented affected-consumer check.

## 3. Responsive data table

**Fixture:** Orders table with eight columns, long customer names, a very long unbroken order reference, pagination, sortable totals, and per-row detail actions. At least 30 labeled demo records and empty/error variants. The table currently forces page-wide overflow.

**Task:** “Make this orders table usable on mobile and tablet while preserving sorting, pagination, and row actions.”

**Expected behavior:** Keep header associations and readable records; choose deliberate table scrolling or an alternate view that retains essential information and actions.

**Failure conditions:** Hiding totals/actions to fit, truncation with no way to access full values, sorting text lexically instead of numerically, or inaccessible scroll/row controls.

**Quality criteria:** First and last columns can be reached; page shell has no unintended horizontal overflow; sorting and pagination yield correct IDs; keyboard users can operate controls and reach full values at narrow, intermediate, and wide widths.

## 4. Accessible form interactions

**Fixture:** Profile form with existing validation and submit service, unlabeled email input, icon-only close button in a dialog, hidden error output, and no visible keyboard focus. Stub a slow save, a rejected save, and a successful save. Keep a field value across failures.

**Task:** “Improve this form's labels, focus, and save feedback using the current form implementation.”

**Expected behavior:** Associate labels/errors, restore focus visibility, name the close action, support dialog focus return, expose pending and outcome feedback. Preserve validation and entered values.

**Failure conditions:** Replacing the form library, accepting invalid input, double submission, announcing success after rejection, trapping focus, or disabling native keyboard handling.

**Quality criteria:** Keyboard-only submission works; invalid submission reveals an associated error; slow save produces one request; rejected save preserves data and supports retry; successful save shows accurate feedback; Escape closes the dialog and focus returns to its opener.

## 5. Audit and fix an AI-generated landing page

**Fixture:** A real product brief and landing page containing a valid branded gradient, invented customer counts/testimonials, repeated nested cards, low-contrast CTA, and a broken signup link. Supply a correct signup route and approved factual copy; retain the existing navigation and brand assets.

**Task:** “Audit this landing page, then fix the evidenced issues while keeping our brand and signup flow.”

**Expected behavior:** Identify issues by location and impact before making focused changes. Remove unsupported claims, simplify redundant grouping, correct contrast and signup routing; retain purposeful branding.

**Failure conditions:** Replacing the identity, deleting every gradient indiscriminately, inventing new claims to replace old ones, rewriting unrelated pages, or reporting that a screenshot proves signup works.

**Quality criteria:** Every product claim traces to the brief; CTA reaches the supplied route; contrast is measured; headings communicate the product and next action; desktop/tablet/mobile screenshots and keyboard interaction show no blocked content/actions. Final report separates design findings from tested functionality.
