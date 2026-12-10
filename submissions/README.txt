Submissions are categorized as follows:

- accepted/: correct reference solutions.
- wrong_answer/: intentionally incorrect solutions caught by the test data.
- run_time_error/: submissions expected to terminate abnormally.
- time_limit_exceeded/: submissions expected to exceed the time limit.

The accepted submitions all work by running Dijkstra's algorithm starting from server n.
Once the algorithm returns a list with all of the minimum overhead values from server n,
the programms output the minimum overhead (as it is from server n to server 1),
then go through all of the cache values and check which ones are corrupted. If they
find one that is corrupted, it is outputed as according to the problem statement.

The intentionally incorrect submissions target these common mistakes:

- wrong_answer/Wrong-Astar.cpp treats the cache values as an admissible A*
  heuristic. Because some cache values are incorrect and may overestimate the
  remaining overhead, stopping when the destination is first removed from the
  priority queue does not guarantee an optimal path. secret08 rejects this
  submission: the correct path 1 -> 2 -> 101 has total overhead 2, but the incorrect
  A* search returns 4.

- wrong_answer/Wrong-Overflow.cpp stores complete minimum overhead values in
  signed 32-bit integers. Although one channel has an overhead of at most 10,000,000,
  the total overhead may be much larger than INT_MAX. secret20 rejects this submission because
  the correct minimum overhead from server 1 to server n is 19,990,000,000, so
  total overhead values must use 64-bit integers.

- wrong_answer/Wrong-Reverse.py runs Dijkstra's algorithm starting from server 1
  instead of server n, which is where it should be starting it from. This means
  it'll still get a correct solution for the minimum overhead from server 1 to server n,
  but the overhead calculations to correct the cache will be wrong as they need to be
  from server n and not server 1.

- time_limit_exceeded/Wrong-TLE.py is too slow as it scans all nodes for the minimum overhead
  instead of using a priority queue. Otherwise it is identical to running the accepted submission.
