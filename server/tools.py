
import json
import logging
from pathlib import Path

from mcp.server.fastmcp import Context

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = BASE_DIR / "knowledge_base"

# Only this directory is approved for repository analysis.
WORKSPACE_DIR = (BASE_DIR / "workspace").resolve()


def load_articles():
    """Load articles from the local knowledge base."""
    try:
        file_path = KNOWLEDGE_DIR / "articles.json"

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return data["articles"]

    except (OSError, json.JSONDecodeError, KeyError) as exc:
        logger.error(
            "Knowledge base loading failed: %s",
            type(exc).__name__
        )
        raise RuntimeError(
            "Knowledge source is currently unavailable."
        ) from exc


def register_tools(mcp):

    @mcp.tool()
    def search_knowledge(query: str) -> dict:
        """Search developer knowledge articles."""
        query = query.strip()

        if not query or len(query) > 200:
            raise ValueError(
                "Query must contain 1 to 200 characters."
            )

        articles = load_articles()
        results = []

        for article in articles:
            searchable_text = " ".join([
                article["title"],
                article["category"],
                article["content"],
                " ".join(article["tags"])
            ]).lower()

            if query.lower() in searchable_text:
                results.append({
                    "id": article["id"],
                    "title": article["title"],
                    "category": article["category"]
                })

        return {
            "query": query,
            "result_count": len(results),
            "results": results
        }

    @mcp.tool()
    def get_article(article_id: str) -> dict:
        """Retrieve a complete knowledge article using its ID."""
        article_id = article_id.strip().upper()

        if not article_id or len(article_id) > 20:
            raise ValueError("Invalid article ID.")

        articles = load_articles()

        for article in articles:
            if article["id"] == article_id:
                return article

        return {
            "error": "Article not found.",
            "article_id": article_id
        }

    @mcp.tool()
    def analyze_repository(repository_path: str) -> dict:
        """Analyze a repository inside the approved workspace."""

        try:
            requested_path = Path(repository_path)

            if not requested_path.is_absolute():
                requested_path = WORKSPACE_DIR / requested_path

            resolved_path = requested_path.resolve(strict=True)

            # Reject paths outside the approved workspace.
            resolved_path.relative_to(WORKSPACE_DIR)

            if not resolved_path.is_dir():
                return {
                    "error": "The supplied path is not a directory."
                }

            files = []
            directories = []

            for item in resolved_path.iterdir():

                # Do not follow symbolic links.
                if item.is_symlink():
                    continue

                if item.is_file():
                    files.append(item.name)

                elif item.is_dir():
                    directories.append(item.name)

            return {
                "repository": resolved_path.name,
                "file_count": len(files),
                "directory_count": len(directories),
                "files": files[:50],
                "directories": directories[:50]
            }

        except (OSError, ValueError, RuntimeError):
            return {
                "error": (
                    "Repository path is unavailable "
                    "or outside the approved workspace."
                )
            }

    @mcp.tool()
    async def inspect_client_roots(ctx: Context) -> dict:
        """Request and inspect workspace roots shared by the client."""

        try:
            result = await ctx.session.list_roots()

            roots = []

            for root in result.roots:
                roots.append({
                    "name": root.name,
                    "uri": str(root.uri)
                })

            return {
                "root_count": len(roots),
                "roots": roots
            }

        except Exception:
            logger.exception("Unable to retrieve client roots.")

            return {
                "error": "Unable to retrieve client roots."
            }
