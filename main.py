import argparse

from dotenv import load_dotenv

load_dotenv()

from generator import generate_posts  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="One idea, three posts.")
    parser.add_argument("--idea", required=True, help="The idea to turn into posts")
    parser.add_argument("--tone", required=True, help="Desired tone, e.g. 'witty'")
    args = parser.parse_args()

    posts = generate_posts(args.idea, args.tone)
    print(posts.model_dump_json(indent=2))


if __name__ == "__main__":
    main()