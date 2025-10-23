# thinksync_core.py
import random
from typing import List
import json
from pathlib import Path

# try to load templates from prompts/idea_templates.json
TEMPLATE_FILE = Path(__file__).parent / "prompts" / "idea_templates.json"
if TEMPLATE_FILE.exists():
    data = json.loads(TEMPLATE_FILE.read_text(encoding="utf-8"))
    TEMPLATES = data.get("templates", [])
    L = data.get("lists", {})
    CONCEPTS = L.get("concepts", [])
    AUDIENCES = L.get("audiences", [])
    VERBS = L.get("verbs", [])
    TECH = L.get("tech", [])
    PAIN_POINTS = L.get("pain_points", [])
    MECHANICS = L.get("mechanics", [])
    GENRES = L.get("genres", [])
    TWISTS = L.get("twists", [])
    ACTIONS = L.get("actions", [])
    CONSTRAINTS = L.get("constraints", [])
    FORMATS = L.get("formats", [])
else:
    # fallback small lists
    TEMPLATES = [
        "{format} for {audience}: {concept}",
        "An app that {verb} {audience} using {tech}"
    ]
    CONCEPTS = ["shared micro-learning", "ambient reminders"]
    AUDIENCES = ["students", "remote teams"]
    VERBS = ["connects", "helps"]
    TECH = ["a smartphone app", "AR"]
    PAIN_POINTS = ["forgetting routines"]
    MECHANICS = ["gamification"]
    GENRES = ["sci-fi"]
    TWISTS = ["time travel"]
    ACTIONS = ["create short videos"]
    CONSTRAINTS = ["with a 24-hour limit"]
    FORMATS = ["micro-course"]

def generate_one(seed: int = None, steer: dict = None) -> str:
    if seed is not None:
        random.seed(seed)
    template = random.choice(TEMPLATES)
    steer = steer or {}
    # pick random items, but allow steered audience or concept
    def pick(name, fallback):
        return steer.get(name) or (random.choice(fallback) if fallback else "")
    filled = template.format(
        format=pick("audience_format", FORMATS),
        audience=pick("audience", AUDIENCES),
        concept=pick("concept", CONCEPTS),
        verb=pick("verb", VERBS),
        tech=pick("tech", TECH),
        pain_point=pick("pain_point", PAIN_POINTS),
        mechanic=pick("mechanic", MECHANICS),
        genre=pick("genre", GENRES),
        twist=pick("twist", TWISTS),
        action=pick("action", ACTIONS),
        constraint=pick("constraint", CONSTRAINTS),
        format_choice=pick("format", FORMATS)
    )
    return filled

def generate_batch(n: int = 6, seed: int = None, steer: dict = None) -> List[str]:
    results = []
    for i in range(n):
        s = None if seed is None else seed + i
        results.append(generate_one(s, steer))
    return results
