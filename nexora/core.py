"""Core content-planning functions. No external AI service is required for the starter mode."""
from dataclasses import dataclass, asdict
from typing import List, Dict
import re

@dataclass
class Scene:
    number: int
    narration: str
    visual_prompt: str
    duration_seconds: int

def generate_script(topic: str, audience: str = "general audience", tone: str = "curious", scene_count: int = 6) -> Dict:
    """Create an editable first-draft outline; this is a template engine, not factual research."""
    topic = topic.strip()
    if not topic:
        raise ValueError("topic must not be empty")
    if scene_count < 1 or scene_count > 40:
        raise ValueError("scene_count must be between 1 and 40")
    beats = [
        ("The hook", f"Imagine discovering something surprising about {topic}."),
        ("The context", f"To understand {topic}, first we need to look at the background."),
        ("The key idea", f"The central idea behind {topic} is worth examining step by step."),
        ("A closer look", f"Let's explore an example that makes {topic} easier to understand."),
        ("Why it matters", f"This matters because {topic} connects to questions people encounter in the real world."),
        ("The takeaway", f"The big lesson is to stay curious and keep asking questions about {topic}."),
    ]
    scenes: List[Scene] = []
    for i in range(scene_count):
        title, line = beats[i % len(beats)]
        narration = line if i < len(beats) else f"Another angle to investigate is how {topic} affects people and the world around them."
        scenes.append(Scene(i + 1, narration, f"Animated educational illustration for '{topic}': {title.lower()}. Clear visual metaphor, readable composition, consistent characters, no embedded text.", 12))
    return {"topic": topic, "audience": audience, "tone": tone, "disclaimer": "Starter draft only: verify factual claims and add reliable sources before publication.", "scenes": [asdict(s) for s in scenes]}

def adapt_content(topic: str, summary: str, channel_name: str = "NEXORA") -> Dict:
    if not topic.strip() or not summary.strip():
        raise ValueError("topic and summary are required")
    short = re.sub(r"\s+", " ", summary).strip()
    return {
        "youtube": {"title": f"{topic}: Explained", "description": f"{short}\n\nSubscribe to {channel_name} for more educational stories."},
        "instagram": {"caption": f"🌍 {topic}\n\n{short}\n\nSave this post and follow for more educational content.", "hashtags": ["#LearnSomething", "#Education", "#Explained", "#NEXORAAI"]},
        "shorts": {"hook": f"What should everyone know about {topic}?", "closing": "Follow for more stories that explain the world."}
    }

def audit_references(claims: List[Dict]) -> Dict:
    """Flag claims without source URLs; does not independently verify source truth."""
    results=[]
    for claim in claims:
        text = str(claim.get("claim", "")).strip()
        sources = [s for s in claim.get("sources", []) if isinstance(s, str) and s.startswith(("https://", "http://"))]
        results.append({"claim": text, "has_source": bool(sources), "sources": sources, "status": "source supplied; manual verification required" if sources else "UNSOURCED — verify before publishing"})
    return {"claims_reviewed": len(results), "ready_to_publish": all(x["has_source"] for x in results), "results": results}
