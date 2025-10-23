# thinksync_cli.py
from thinksync_core import generate_batch

def main():
    print("ThinkSync — Creative Idea Generator (CLI)")
    ideas = generate_batch(8)
    print()
    for i, idea in enumerate(ideas, 1):
        print(f"{i:2d}. {idea}")
    print()

if __name__ == "__main__":
    main()
