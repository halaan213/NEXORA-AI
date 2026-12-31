"""Export a topic into a portable production brief."""
import json
from pathlib import Path
from .core import generate_script, adapt_content

def build_project(topic: str, output_dir: str = "output", audience: str = "general audience", scene_count: int = 6):
    project = generate_script(topic, audience=audience, scene_count=scene_count)
    project["promotion"] = adapt_content(topic, " ".join(s["narration"] for s in project["scenes"]))
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "production_brief.json"
    target.write_text(json.dumps(project, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target
