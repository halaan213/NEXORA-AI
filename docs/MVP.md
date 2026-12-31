# NEXORA AI MVP — v0.1

## What works now

- Generate a structured educational script/scene outline from a topic using a local deterministic template engine.
- Produce visual prompt starters for each scene.
- Adapt a topic summary into YouTube description, Instagram caption/hashtags, and a Shorts hook/closing.
- Audit a list of claims for the presence of HTTP(S) source links. This checks source presence, not factual accuracy.
- Export a JSON production brief.
- Configure example channel profiles in `config/channels.example.json`.
- Run automated unit tests.
- Preview a lightweight Creator Studio dashboard in `dashboard/index.html`.

## Quick start

Requires Python 3.9 or newer. No third-party packages are required.

```bash
python -m nexora.cli "The history of the printing press" --audience "curious teenagers" --scenes 8
python -m unittest discover -s tests -v
```

Open `dashboard/index.html` in a browser for the static UI preview.

## Current limitations

This is an early, local-first prototype. The starter generator is template-based, not a connected language model. The project does not yet conduct live research, independently fact-check claims, generate image/audio/video files, connect YouTube or Instagram accounts, schedule posts, or publish automatically. Those integrations require provider APIs, credentials, permission scopes, and platform-policy review.

## Next milestones

1. Add an optional LLM provider adapter with secure environment-based credentials.
2. Add source retrieval and citation storage for research workflows.
3. Add real media-provider adapters and asset/job tracking.
4. Add OAuth-based YouTube and Instagram integrations with explicit user approval.
5. Add channel database, scheduling, analytics, and a production web application.
