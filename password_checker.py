from utils.scoring import total_score

def main():
    print("=== Password Strength Checker ===")
    print("Type 'q' to quit.\n")

    while True:
        password = input("Enter a password to check (or 'q' to quit): ")

        if password.lower() == "q":
            print("Goodbye!")
            break

        total, strength, feedback = total_score(password)

        print("\n--- RESULTS ---")
        print(f"Total Score : {total} / 13")
        print(f"Strength    : {strength}")

        print("\nFeedback:")
        # Remove duplicates and empty strings in feedback
        unique_feedback = []
        for msg in feedback:
            if msg and msg not in unique_feedback:
                unique_feedback.append(msg)

        for msg in unique_feedback:
            print("-", msg)

        print("\n" + "-" * 30 + "\n")


if __name__ == "__main__":
    main()
