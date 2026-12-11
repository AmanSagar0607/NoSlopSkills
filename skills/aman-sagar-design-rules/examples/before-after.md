# Focused before and after examples

These are illustrative decisions, not a required visual template.

## Billing dashboard

**Before:** A large “Financial command center” hero, three invented growth metrics, and glass cards above the invoice list.

**After:** A “Billing” heading, the existing outstanding balance when available, an “Export invoices” action, and the real invoice table. Show an empty state when no invoices exist. Preserve filtering, permissions, and download behavior.

**Why:** The user's job is finding and acting on invoices. Additional decoration pushed that work below the fold.

## Settings polish

**Before:** Every field has its own card; save failures appear only in the console. A redesign replaces the form library and changes unrelated navigation.

**After:** Keep the existing form and submit handler. Group related fields under semantic headings, align labels, and use the existing error region to expose save failures. Verify invalid input and successful save.

**Why:** Layout and feedback improve without replacing working behavior or expanding scope.

## Responsive actions

**Before:** Fixed-width toolbar clips “Download report” on a narrow screen; icon-only replacements have no accessible names.

**After:** Let the toolbar wrap with consistent gaps. Keep visible action labels where possible; name any icon-only control. Verify tab order after wrapping.

**Why:** Mobile layout retains the same usable actions and reading order.

## Motion and copy

**Before:** “Unlock seamless productivity” button scales on hover and spins during every state change.

**After:** Use the actual action label, such as “Create project.” Show “Creating…” while pending, announce an error if it fails, and retain restrained feedback with reduced motion.

**Why:** The label explains the consequence and the interaction communicates state.
