from pathlib import Path

PROMPT_DIR = Path(__file__).parent / "prompts"


def load_prompt(name: str) -> str:
    """Load a prompt by name, ex: 'extract_profile_v1' reads prompts/extract_profile_v1.txt"""
    path = PROMPT_DIR / f"{name}.txt"
    return path.read_text(encoding="utf-8")

