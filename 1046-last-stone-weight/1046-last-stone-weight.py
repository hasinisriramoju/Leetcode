class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap=[-num for num in stones]
        heapq.heapify(heap)

        while len(heap)>1:

            left=-heapq.heappop(heap)
            right=-heapq.heappop(heap)

            if left!=right:
                ans=left-right

                heapq.heappush(heap,-ans)
        if heap:
            return -heap[0]

        return 0


        










        
        