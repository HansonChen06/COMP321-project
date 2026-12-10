#include <iostream>
#include <vector>
#include <queue>
#include <functional>
#include <utility>
#include <limits>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;

    // Read cached overhead values
    vector<long long> cache(n + 1);
    for (int i = 1; i <= n; ++i) cin >> cache[i];

    // Data channels are two-way, so store both directions
    vector<vector<pair<int, int>>> adj(n + 1);

    // Read the data channels and their overheads
    for (int i = 0; i < m; ++i) {
        
        int a, b, overhead;
        cin >> a >> b >> overhead;
        adj[a].push_back({b, overhead});
        adj[b].push_back({a, overhead});
    }

    // Set up Dijkstra's algorithm
    // Use 64-bit distances because total overhead may exceed 2^31 - 1
    const long long INF = numeric_limits<long long>::max() / 4;
    vector<long long> dist(n + 1, INF);

    using State = pair<long long, int>;
    priority_queue<State, vector<State>, greater<State>> pq;

    // Calculate minimum overhead from every server to server n
    dist[n] = 0;
    pq.push({0, n});

    while (!pq.empty()) {
        
        auto [du, u] = pq.top();
        pq.pop();

        // Skip outdated entries
        if (du != dist[u]) continue;

        for (auto [v, weight] : adj[u]) {
            if (du + weight < dist[v]) {
                // Update the minimum overhead and add it to the queue
                
                dist[v] = du + weight;
                pq.push({dist[v], v});
            }
        }
    }

    // Output the minimum total overhead from server 1 to server n
    cout << dist[1] << '\n';

    // Find corrupted cache entries and output their correct values
    for (int i = 1; i <= n; ++i) {
        if (cache[i] != dist[i]) cout << i << ' ' << dist[i] << '\n';
    }

    return 0;
}                                                                                                                         
