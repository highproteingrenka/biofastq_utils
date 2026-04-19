from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
import argparse
import logging

logging.basicConfig(
    filename="fastq_filter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def parse_bounds(s: str):
    parts = s.split(",")
    if len(parts) == 1:
        return float(parts[0])
    elif len(parts) == 2:
        return (float(parts[0]), float(parts[1]))
    else:
        raise argparse.ArgumentTypeError("Use: value or lo,hi")


def as_interval(
    bounds: tuple[float, float] | int | float, *, default_lo: float, default_hi: float
) -> tuple[float, float]:
    """
    If number -> (default_lo, number)
    If the tuple -> (lo, hi)
    Returns:
        Tuple[float, float]: (lo, hi)
    """
    if isinstance(bounds, (int, float)):
        return float(default_lo), float(bounds)

    if isinstance(bounds, tuple) and len(bounds) == 2:
        lo, hi = bounds
        return float(lo), float(hi)

    raise ValueError("Bounds must be a number or a tuple of two numbers")


def filter_fastq(
    input_fastq: str,
    output_fastq: str,
    *,
    gc_bounds=(0, 100),
    length_bounds=(0, 2**32),
    quality_threshold=0,
) -> list:
    """
    Filters FASTQ records according to GC content,
    sequence length, and average quality score.

    input_fastq: str (path)
    output_fastq: str (path)
    gc_bounds: tuple / float
    length_bounds tuple / float
    quality_threshold int / float

    Returns list.
    """
    gc_lo, gc_hi = as_interval(gc_bounds, default_lo=0, default_hi=100)
    len_lo, len_hi = as_interval(length_bounds, default_lo=0, default_hi=2**32)

    filtered_records = []

    for record in SeqIO.parse(input_fastq, "fastq"):

        seq = str(record.seq)
        length = len(record)
        qualities = record.letter_annotations["phred_quality"]

        if not qualities:
            continue

        avg_quality = sum(qualities) / len(qualities)
        gc = gc_fraction(seq) * 100

        if (
            gc_lo <= gc <= gc_hi
            and len_lo <= length <= len_hi
            and avg_quality >= quality_threshold
        ):
            filtered_records.append(record)

    SeqIO.write(filtered_records, output_fastq, "fastq")
    return filtered_records


def main():
    parser = argparse.ArgumentParser(
        prog="fastq_filter",
        description="Filters FASTQ records",
        epilog="""
                    Examples:
                    python main.py --input in.fastq --output out.fastq
                    python main.py --input in.fastq --output out.fastq --gc_bounds 30,70
                    """,
        formatter_class=argparse.RawTextHelpFormatter,
    )

    parser.add_argument("--input", required=True, help="input file")
    parser.add_argument("--output", required=True, help="output file")
    parser.add_argument(
        "--gc_bounds",
        type=parse_bounds,
        default=(0, 100),
        metavar="lo,hi",
        help="GC composition",
    )
    parser.add_argument(
        "--length_bounds",
        type=parse_bounds,
        default=(0, 2**32),
        metavar="min,max",
        help="Length limits",
    )
    parser.add_argument(
        "--quality_threshold",
        type=float,
        default=0,
        metavar="min",
        help="Minimal quality",
    )

    args = parser.parse_args()

    logging.info(f"Started processing: {args.input}")

    try:
        filter_fastq(
            input_fastq=args.input,
            output_fastq=args.output,
            gc_bounds=args.gc_bounds,
            length_bounds=args.length_bounds,
            quality_threshold=args.quality_threshold,
        )
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        raise

    logging.info(f"Finished processing. Output: {args.output}")


if __name__ == "__main__":
    main()
