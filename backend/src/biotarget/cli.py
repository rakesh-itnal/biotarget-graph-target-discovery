import argparse

from biotarget.api.dependencies import get_settings
from biotarget.repositories.graph_repository import GraphRepository


def main() -> None:
    parser=argparse.ArgumentParser(description="BioTarget Graph utility")
    parser.add_argument("command",choices=["init-db"])
    args=parser.parse_args()
    if args.command=="init-db":
        GraphRepository(get_settings().sqlite_path).initialise()
        print("BioTarget Graph database initialised")

if __name__=="__main__":
    main()
