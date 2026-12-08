
from app.runner import run_pipeline


def main():
    results = run_pipeline()

    total = sum(len(items) for items in results.values())

    print(f"\nTotal items collected: {total}")

    for source, items in results.items():
        print(f"\n--- {source.upper()} ---")

        for item in items:
            print(f"Title: {item.title}")
            print(f"URL: {item.url}")


if __name__ == "__main__":
    main()
