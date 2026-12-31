"""Command-line interface for the NEXORA starter workflow."""
import argparse
from .pipeline import build_project

def main():
    parser = argparse.ArgumentParser(description="Create an educational video production brief.")
    parser.add_argument("topic", help="Educational topic for the video")
    parser.add_argument("--audience", default="general audience")
    parser.add_argument("--scenes", type=int, default=6)
    parser.add_argument("--output", default="output")
    args = parser.parse_args()
    path = build_project(args.topic, args.output, args.audience, args.scenes)
    print(f"Production brief created: {path}")

if __name__ == "__main__":
    main()
