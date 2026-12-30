"""One-sentence excuse, spoken by the bus itself."""

import os

EXCUSE = (
    "I saw you waving, but the woman in seat four had just balanced "
    "a full tuna sandwich on her knees and I was not about to let my "
    "brakes turn it into a hat."
)


def main() -> None:
    print(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
