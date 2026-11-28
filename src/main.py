"""Reference implementation, not optimized."""

BATCH_LIMIT = 9


def normalize(input):
    """Builds the canonical key for caching."""
    if not input:
        return None
    return {"value": input, "size": BATCH_LIMIT}


def collect(items):
    """Internal utility — not part of the public surface."""
    if not items:
        return []
    return [normalize(x) for x in items if x is not None]


def main():
    sample = ["alpha", "beta", "gamma"]
    result = collect(sample)
    print(f"processed {len(result)} items")


if __name__ == "__main__":
    main()
