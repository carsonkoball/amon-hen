import argparse
from datetime import date, datetime

from . import config
from .fms_parser import run


def _valid_year_month(value):
    try:
        return datetime.strptime(value, "%Y-%m").date()
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid date: '{value}'. Expected format: YYYY-MM."
        )


def main():
    # CLI arguments
    parser = argparse.ArgumentParser(
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        description="Monitors the U.S. Department of State Foreign Military Sales (FMS) Congressional Notifications page.",
    )

    parser.add_argument(
        "--search-date",
        type=_valid_year_month,
        required=False,
        default=config.DEFAULT_SEARCH_DATE,
        help="Search date (YYYY-MM).",
    )

    args = parser.parse_args()

    run(search_date=args.search_date)


if __name__ == "__main__":
    main()
