
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = BASE_DIR / "knowledge_base"


def read_json(filename):
    file_path = KNOWLEDGE_DIR / filename

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        raise RuntimeError("Knowledge resource is unavailable.")


def register_resources(mcp):

    @mcp.resource("knowledge://articles")
    def articles_resource() -> str:
        """Provides all developer knowledge articles."""
        return json.dumps(
            read_json("articles.json"),
            indent=2
        )

    @mcp.resource("knowledge://categories")
    def categories_resource() -> str:
        """Provides all knowledge categories."""
        return json.dumps(
            read_json("categories.json"),
            indent=2
        )
