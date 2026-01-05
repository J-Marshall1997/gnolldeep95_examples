import json
import argparse
import os
from dotenv import load_dotenv

from character import CharactersAPI
from api_client import ApiClient

def build_context():
    load_dotenv()
    return CharactersAPI(
        ApiClient(
            base_url=os.getenv("BASE_URL"),
            api_key=os.getenv("API_KEY"),
        )
    )

def main():
    parser = argparse.ArgumentParser(prog="api-cli")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("characters", help="List characters")

    char = sub.add_parser("character", help="Get character info")
    char.add_argument("id", help="Character ID")

    move = sub.add_parser("move", help="Move character")
    move.add_argument("id", help="Character ID")
    move.add_argument("direction", help="Direction to move. Options: up, down, north, east, south, west")

    move = sub.add_parser("path", help="Move character along a path")
    move.add_argument("id", help="Character ID")
    move.add_argument("--path", nargs="+", help="Path to follow. Made up of many directions")

    args = parser.parse_args()
    characters_api = build_context()

    if args.cmd == "characters":
        result = characters_api._list()
        print(json.dumps(result, indent=2))

    elif args.cmd == "character":
        result = characters_api._get(args.id)
        print(json.dumps(result, indent=2))

    elif args.cmd == "move":
        result = characters_api._move(args.id, args.direction)
        print(json.dumps(result, indent=2))

    elif args.cmd == "path":
        result = characters_api._path(args.id, args.path)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()