from abc import ABC, abstractmethod


class BiologicalSequence(ABC):

    @abstractmethod
    def __len__(self) -> int:
        """Returns the length of the sequence"""
        pass

    @abstractmethod
    def __getitem__(self, index) -> str:
        """Allows you to get an element by index or slice"""
        pass

    @abstractmethod
    def __str__(self) -> str:
        """Returns a string representation of the sequence"""
        pass


class NucleicAcidSequence(BiologicalSequence):

    _alphabet = None
    _complement_map = None

    def __init__(self, sequence: str):
        self.sequence = sequence.upper()

    def __len__(self) -> int:
        return len(self.sequence)

    def __getitem__(self, index) -> str:
        return self.sequence[index]

    def __str__(self) -> str:
        return self.sequence

    def check_alphabet(self) -> bool:
        return set(self.sequence).issubset(self._alphabet)

    def complement(self) -> str:
        complement_map = self._complement_map
        return "".join(complement_map[nuc] for nuc in self.sequence)

    def reverse(self) -> str:
        return self.sequence[::-1]

    def reverse_complement(self) -> str:
        return self.complement()[::-1]


class DNASequence(NucleicAcidSequence):
    _alphabet = {"A", "T", "G", "C"}

    _complement_map = {"A": "T", "T": "A", "G": "C", "C": "G"}

    def transcribe(self):
        return RNASequence(self.sequence.replace("T", "U"))


class RNASequence(NucleicAcidSequence):
    _alphabet = {"A", "U", "G", "C"}
    _complement_map = {"A": "U", "U": "A", "G": "C", "C": "G"}


class AminoAcidSequence(BiologicalSequence):

    _alphabet = {
        "A",
        "R",
        "N",
        "D",
        "C",
        "Q",
        "E",
        "G",
        "H",
        "I",
        "L",
        "K",
        "M",
        "F",
        "P",
        "S",
        "T",
        "W",
        "Y",
        "V",
    }

    _molecular_weights = {
        "A": 89.09,
        "R": 174.21,
        "N": 132.12,
        "D": 133.10,
        "C": 121.15,
        "Q": 146.15,
        "E": 147.13,
        "G": 75.07,
        "H": 155.16,
        "I": 131.17,
        "L": 131.17,
        "K": 146.19,
        "M": 149.21,
        "F": 165.19,
        "P": 115.13,
        "S": 105.09,
        "T": 119.12,
        "W": 204.22,
        "Y": 181.20,
        "V": 117.15,
    }

    def __init__(self, sequence: str):
        self.sequence = sequence.upper()

    def __len__(self) -> int:
        return len(self.sequence)

    def __getitem__(self, index) -> str:
        return self.sequence[index]

    def __str__(self) -> str:
        return self.sequence

    def check_alphabet(self) -> bool:
        return set(self.sequence).issubset(self._alphabet)

    def molecular_weight(self) -> float:
        return sum(self._molecular_weights[aa] for aa in self.sequence)
