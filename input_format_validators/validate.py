import sys
import re
import math
import heapq

def invalid(message):
    # Prints the message to standard error and exits with code not equal to 42

    print(f"Invalid input: {message}", file=sys.stderr)
    sys.exit(1)

def read_line(pattern, where):
    # Validates the syntax of an input line, ensuring it matches pattern exactly

    line = sys.stdin.readline()

    if not line:
        invalid(f"missing line: {where}")

    if not line.endswith("\n"):
        invalid(f"missing final newline on {where}")

    line = line[:-1]
    if not re.fullmatch(pattern, line):
        invalid(f"invalid syntax on {where}")

    return line

def dijkstra(network, start_server):
    # Computes the lowest total overhead from start_server to every server

    overheads = {server: math.inf for server in network}
    overheads[start_server] = 0
    pq = [(0, start_server)]

    while pq:

        current_overhead, u = heapq.heappop(pq)

        if current_overhead > overheads[u]:
            continue

        for neighbor, cost in network[u]:

            overhead = current_overhead + cost

            if overhead < overheads[neighbor]:

                overheads[neighbor] = overhead
                heapq.heappush(pq, (overhead, neighbor))

    return overheads

# Check first line, must have 2 ints
first_line = read_line(r'[1-9][0-9]{0,5} [1-9][0-9]{0,5}', 'first line')

n, m = map (int, first_line.split()) # split line

# Check bounds
if not 2 <= n <= 2 * (10 ** 5):
    invalid('n outside [2, 200000]')
if not 1 <= m <= 2 * (10 ** 5):
    invalid('m outside [1, 200000]')
if m < n - 1:
    invalid('connecting all n servers with two-way channels needs at least n-1 channels')

# Store cache entries to ensure exactly ceiling (n / 100) of them are corrupted
cache = []

for i in range(n):

    # Read a cache entry line, which is exactly one int
    cache_line = read_line(r'(0|[1-9][0-9]{0,7})', f'cache entry {i + 1}')

    entry = int(cache_line)

    if not 0 <= entry <= (10 ** 7):
        invalid(f'cache entry {i + 1} outside [0, 10^7]')

    cache.append(entry)

channels = {i : [] for i in range(1, n+1)} # creating data structure to store servers, 1 to n inclusive

for i in range(m):

    # Read channel line, which is 3 ints: server a, server b and the overhead k
    channel_line = read_line(
        r'[1-9][0-9]{0,5} [1-9][0-9]{0,5} [1-9][0-9]{0,7}',
        f'channel {i + 1}',
    )

    a, b, k = map (int, channel_line.split())

    # Check bounds
    if not 1 <= a <= n or not 1 <= b <= n:
        invalid(f'channel {i + 1} endpoint outside [1, n]')

    if not 1 <= k <= (10 ** 7):
        invalid(f'channel {i + 1} overhead outside [1, 10^7]')

    # Add channels to the network (two-way)

    channels[a].append((b, k))
    channels[b].append((a, k))

if sys.stdin.readline() != '':
    invalid('extra trailing input')

# Run Dijkstra algorithm to check every server can reach server n and to verify that exactly ceil (n / 100) cache entries are corrupted

overheads = dijkstra (channels, n)

num_corrupted = 0 # The number of corrupted cache entries, must be exactly ceil (n / 100)

for i in range(1, n + 1):

    if math.isinf(overheads[i]):
        # Means server n can't be reached from this server, so the network isn't connected
        invalid('network is not connected')

    if overheads[i] != cache[i - 1]:
        # means the cache entry is corrupted
        num_corrupted += 1


expected_corrupted = math.ceil(n / 100)
if num_corrupted != expected_corrupted:
    invalid(f'expected {expected_corrupted} corrupted cache entries, found {num_corrupted}')

# If made it here, input is valid, so exit with code 42
sys.exit(42)
