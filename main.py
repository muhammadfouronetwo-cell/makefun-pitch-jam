# Entry for make.fun bounty u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.
# Writes the entry text to /output/entry.txt (cap 800 characters).

import os

ENTRY = (
    "Name: Last Train Home\n"
    "Hook: You are the night conductor of a train that only stops at "
    "stations that no longer exist, and every passenger is trying to "
    "get somewhere they missed.\n"
    "Core loop: In the first 30 seconds you punch tickets, choose which "
    "ghost station to brake for, and trade memories with passengers to "
    "earn coal.\n"
    "Why replay: Each run the route, passengers and their unfinished "
    "business reshuffle, and every station you skip changes who is "
    "waiting for you at the end of the line."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
