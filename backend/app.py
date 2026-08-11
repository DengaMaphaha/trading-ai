from services.brain import TradingBrain


def main():
    print("=" * 60)
    print("TRADING AI")
    print("=" * 60)

    brain = TradingBrain()

    print(f"\nBrain Ready ({len(brain.lessons)} lessons loaded)")

    while True:
        print("\n" + "-" * 60)

        query = input("Ask about trading (or type 'exit'): ").strip()

        if query.lower() == "exit":
            print("\nGoodbye.")
            break

        results = brain.search(query)

        if not results:
            print("\nNo matching lessons found.")
            continue

        print("\nTop Matches:\n")

        for score, lesson in results[:5]:
            print(f"Title      : {lesson['title']}")
            print(f"Score      : {round(score, 2)}")
            print(f"Words      : {lesson['word_count']}")
            print(f"Headings   : {len(lesson['headings'])}")
            print("-" * 40)


if __name__ == "__main__":
    main()