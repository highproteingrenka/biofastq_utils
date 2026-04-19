import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from fastq_processing import filter_fastq, as_interval

TEST_INPUT = "test.fastq"
TEST_OUTPUT = "out.fastq"


# test1. basic work (the file is being created)
def test_file_created():
    filter_fastq(TEST_INPUT, TEST_OUTPUT)
    assert os.path.exists(TEST_OUTPUT)


# test2. GC filtering
def test_gc_filter():
    records = filter_fastq(TEST_INPUT, TEST_OUTPUT, gc_bounds=(40, 60))
    assert len(records) < 5


# test3. Filtering by length
def test_length_filter():
    records = filter_fastq(TEST_INPUT, TEST_OUTPUT, length_bounds=(10, 100))
    for r in records:
        assert 10 <= len(r) <= 100


# test4. quality filtering
def test_qc_filter():
    records = filter_fastq(TEST_INPUT, TEST_OUTPUT, quality_threshold=30)
    for r in records:
        qualities = r.letter_annotations["phred_quality"]
        assert sum(qualities) / len(qualities) >= 30


# test5. as_interval with a number
def test_as_interval_num():
    result = as_interval(50, default_lo=0, default_hi=100)
    assert result == (0, 50)


# test6. as_interval with tuple
def test_as_interval_tuple():
    result = as_interval((10, 20), default_lo=0, default_hi=100)
    assert result == (10, 20)


# test7. error
def test_as_interval_error():
    with pytest.raises(ValueError):
        as_interval("wrong", default_lo=0, default_hi=100)


# test8. checking the number of reads
def test_output_not_empty():
    records = filter_fastq(TEST_INPUT, TEST_OUTPUT)
    assert len(records) > 0


def teardown_function():
    if os.path.exists(TEST_OUTPUT):
        os.remove(TEST_OUTPUT)
