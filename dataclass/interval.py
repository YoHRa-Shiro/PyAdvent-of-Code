from dataclasses import dataclass


@dataclass
class Interval:
    start: int
    end: int

    def __repr__(self):
        return f"({self.start}, {self.end})"

    def __len__(self):
        return len(range(self.start, self.end + 1))
