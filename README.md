# NEXORA-AI

**An open-source foundation for AI-assisted educational media production and creator automation.**

NEXORA AI aims to help independent creators research, plan, produce, adapt, and manage educational animated content across multiple channels. The long-term vision includes specialized AI agents, long-form video workflows, YouTube and Instagram integrations, and a reusable automation platform.

## Prototype status

The repository now includes an early local-first MVP:

- Educational script and scene-outline generator.
- Animation visual-prompt starter generation.
- YouTube, Instagram, and Shorts copy adaptation.
- Source-link presence audit for research claims.
- JSON production-brief exporter.
- Example multi-channel configuration.
- Lightweight Creator Studio dashboard preview.
- Automated unit tests.

**Honest status:** this release uses deterministic templates. It is not yet connected to a live LLM, live research engine, image/video generation provider, or social-media publishing APIs. See [MVP documentation](docs/MVP.md) for setup and limitations.

## Quick start

Requires Python 3.9+; no third-party dependencies.

```bash
python -m nexora.cli "The Dancing Plague" --audience "general audience" --scenes 8
python -m unittest discover -s tests -v
```

Open [dashboard/index.html](dashboard/index.html) for the dashboard preview. See [the example workflow](examples/first_video.md), [architecture](docs/ARCHITECTURE.md), [project vision](docs/PROJECT_VISION.md), and [roadmap](docs/ROADMAP.md).

## Project direction

NEXORA is being developed toward a modular system for:
1. Researching educational topics and organizing source-backed notes.
2. Writing long-form scripts and breaking them into animated scenes.
3. Preparing narration, visual prompts, and production assets.
4. Repurposing long videos into short-form social content.
5. Managing multiple channel identities and publishing workflows.
6. Coordinating specialized agents with permissions and human review.

Contributions, feedback, and practical integrations are welcome.
