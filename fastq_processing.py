from Bio import SeqIO
from Bio.SeqUtils import gc_fraction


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
    gc_bounds = (0, 100),
    length_bounds = (0, 2**32),
    quality_threshold = 0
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
    gc_lo, gc_hi = as_interval(gc_bounds, 0, 100)
    len_lo, len_hi = as_interval(length_bounds, 0, 2**32)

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

   