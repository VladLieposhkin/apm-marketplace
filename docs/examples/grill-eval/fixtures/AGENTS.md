# AGENTS.md (eval fixture)

A cut-down copy of island-hopper's, so the grill has something to check a spec against.

Island Hopper is a React app for planning a trip across islands. The trip lives in `localStorage` under `island-hopper:trip`.

- `src/trip.ts`: the trip's state: `addStop`, `removeStop`, `resetTrip`, `travelMinutes`.
- `src/components/TripPanel.tsx`: the **My Trip** panel, with the stop list and the **Reset trip** button.
- Tests: Vitest and React Testing Library in `tests/component/`, Playwright in `tests/e2e/`.
- Runtime evidence: screenshots and a video from `npm run evidence`, at desktop size and 320 px wide.

```evidence-adapter
setup: npm ci
verify: npm run verify
runtime_evidence: screenshots/
```
