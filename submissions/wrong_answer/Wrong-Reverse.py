# wrong solution runs Dijkstra from server 1 instead of server n
# It correctly finds the minimum overhead from server 1 to server n
# but the overhead values used to check the cache entries are incorrect.
# The cache values represent minimum overhead from each server to server n
# while this solution calculates minimum overhead from server 1 to each server

import heapq
import sys

input = sys.stdin.buffer.readline

n, m = map(int, input().split())

# cache values, index from 1 to n
cache = [0] * (n + 1)
for i in range(1, n + 1):
    cache[i] = int(input())

graph = [[] for _ in range(n + 1)]

for _ in range(m):

    a, b, w = map(int, input().split())
    graph[a].append((b, w))
    graph[b].append((a, w))

# Dijkstra's algorithm
dist = [float('inf')] * (n + 1)

# WRONG: start from server 1 instead of n
dist[1] = 0
heap = [(0, 1)]

while heap:

    d, c_node = heapq.heappop(heap)

    # skip outdated entries
    if d != dist[c_node]:
        continue

    for next_node, w in graph[c_node]:

        new_dist = d + w

        if new_dist < dist[next_node]:
            dist[next_node] = new_dist
            heapq.heappush(heap, (new_dist, next_node))

# minimum overhead from server 1 to n
print(dist[n])

# WRONG: these overhead values are from server 1, not n
for i in range(1, n + 1):

    if cache[i] != dist[i]:

        print(i, dist[i])
