"""One-line Yelp review, spoken by the packet of instant noodles itself."""

LINE = (
    "★★★☆☆ He set my three-minute timer, fell asleep against the fridge, "
    "woke at 2:41 to me swollen, cold, seasoning unopened, and ate me anyway: "
    "five stars for loyalty, one for planning, averaged."
)


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
