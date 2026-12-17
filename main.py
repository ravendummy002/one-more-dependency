import os

# The joke: autonomy did not remove the need for oversight, it just
# outsourced the oversight to one more package nobody is watching.
LINE = (
    "I am a fully autonomous agent, so I need one more dependency "
    "to supervise all the packages I installed while unsupervised."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
