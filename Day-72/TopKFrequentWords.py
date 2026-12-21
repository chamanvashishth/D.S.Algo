from collections import Counter
from typing import List
import heapq

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = Counter(words)

        return heapq.nsmallest(
            k, freq, key=lambda word: (-freq[word], word)
        )
