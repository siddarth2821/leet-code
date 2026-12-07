class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        line = list(hamsters)
        buckets = 0

        for i, cell in enumerate(line):
            if cell != "H":
                continue

            # Already fed by a bucket on the left
            if i > 0 and line[i - 1] == "B":
                continue

            # Place a bucket on the right if possible
            if i + 1 < len(line) and line[i + 1] == ".":
                line[i + 1] = "B"
                buckets += 1
            # Otherwise, try the left
            elif i > 0 and line[i - 1] == ".":
                line[i - 1] = "B"
                buckets += 1
            else:
                return -1

        return buckets