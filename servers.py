import argparse
from mcp.server.fastmcp import FastMCP

text = FastMCP("Text")
duration = FastMCP("Duration")


@text.tool()
def count_words(value: str) -> int:
    """Count runs of non-whitespace characters."""
    return len(value.split())


@duration.tool()
def split_seconds(seconds: int) -> dict[str, int]:
    """Break a nonnegative duration into minutes and remaining seconds."""
    if seconds < 0:
        raise ValueError("negative duration")
    minutes, rest = divmod(seconds, 60)
    return {"minutes": minutes, "seconds": rest}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", choices=["text", "duration"])
    name = parser.parse_args().name
    {"text": text, "duration": duration}[name].run(transport="stdio")
