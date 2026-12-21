"""Provider boundary. Demo providers never make external or paid API calls."""
from dataclasses import dataclass

@dataclass
class StoryResult:
    script: str
    provider: str
    estimated_cost_inr: int = 0

class DemoStoryProvider:
    def generate(self, title: str, concept: str) -> StoryResult:
        script = (
            f"TITLE: {title}\n\n"
            f"HOOK (0-3s): A surprising problem appears: {concept}\n"
            "SCENE 1 (3-10s): The characters confidently try the wrong solution.\n"
            "SCENE 2 (10-22s): Their plan creates a funny, harmless complication.\n"
            "SCENE 3 (22-35s): A clever twist resolves the problem.\n"
            "TAG (35-40s): End on a visual gag that makes the story loop naturally.\n"
            "STYLE: Original family-friendly 3D cartoon; expressive acting; clear silhouettes; "
            "consistent character design; no existing copyrighted characters or music."
        )
        return StoryResult(script=script, provider="demo", estimated_cost_inr=0)

class VideoProvider:
    """Implement this interface for a selected licensed video-generation API."""
    def generate(self, script: str, aspect_ratio: str = "9:16") -> str:
        raise NotImplementedError("Video generation provider is not configured.")

def get_story_provider():
    # Real provider integrations are added only after provider and spend limits are selected.
    return DemoStoryProvider()
