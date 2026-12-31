# NEXORA AI — Development Roadmap

## Current release: v0.1 local-first prototype

The first working prototype is committed. It provides a deterministic educational-content workflow that can be run locally without paid APIs or third-party Python packages.

### Implemented in the repository

- [x] Python package and command-line interface.
- [x] Educational topic-to-script/scene-outline starter.
- [x] Scene-level animation visual-prompt starters.
- [x] YouTube, Instagram and Shorts copy adaptation.
- [x] Source-link presence audit for submitted claims (not independent fact verification).
- [x] JSON production-brief export.
- [x] Example multi-channel configuration.
- [x] Lightweight Creator Studio dashboard preview.
- [x] Unit tests and GitHub Actions test workflow.
- [x] MVP setup and limitation documentation.

### Not implemented yet

- [ ] Live LLM provider integration.
- [ ] Live web research and robust source verification.
- [ ] Image, voice and video generation provider integrations.
- [ ] Full production web application and persistent database.
- [ ] YouTube / Instagram OAuth integrations.
- [ ] Scheduling, analytics and publishing automation.
- [ ] Multi-agent orchestration and permission controls.

## Next phases

### Phase 2 — AI-assisted research and writing
- Add provider-neutral LLM adapters with environment-based secrets.
- Add source retrieval, citations and claim-to-source tracking.
- Add long-form script structures, narration timing and revision tools.

### Phase 3 — Animated video production
- Add storyboard exports, character/style consistency settings and asset manifests.
- Integrate optional image, voice and video providers.
- Add render-job tracking, retries and downloadable outputs.

### Phase 4 — Multi-channel creator workspace
- Add channel profiles, content calendars and reusable brand settings.
- Add a persistent database and authenticated dashboard.
- Add human approval gates before external publishing.

### Phase 5 — Social integrations and analytics
- Integrate supported YouTube and Instagram APIs using official authorization flows.
- Add scheduling, performance analytics and platform-specific validation.
- Keep publishing opt-in, auditable and compliant with platform policies.

### Phase 6 — Open-source ecosystem
- Improve contributor documentation and examples.
- Add integration tests and security reviews.
- Welcome external contributors and publish stable releases.

## Development principles

- Keep the core modular and provider-neutral.
- Never commit API keys, OAuth tokens or other secrets.
- Distinguish generated drafts from verified facts.
- Require human review for factual claims and public publishing.
- Build and test useful components before claiming integrations are complete.
