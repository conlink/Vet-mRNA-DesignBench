"""Command-line interface placeholder for Phase 1."""

import click

from vet_mrna_designbench import __version__


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, prog_name="vet-mrna")
def main() -> None:
    """Responsible non-clinical sequence analysis toolkit."""


if __name__ == "__main__":
    main()
