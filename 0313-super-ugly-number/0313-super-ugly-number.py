import heapq
from typing import List

class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        ugly = [1] * n
        # Heap stores (next_value, prime_value, index_in_ugly)
        heap = [(p, p, 0) for p in primes]
        heapq.heapify(heap)

        for i in range(1, n):
            next_val = heap[0][0]
            ugly[i] = next_val
            while heap and heap[0][0] == next_val:
                _, p, idx = heapq.heappop(heap)
                heapq.heappush(heap, (ugly[idx + 1] * p, p, idx + 1))

        return ugly[-1]