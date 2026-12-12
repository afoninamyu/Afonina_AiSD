#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

main() {
    const long long INF = 1e13;
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> graph(n+1);
    for (int i; i < m; ++i){
    	int s, f, w;
    	cin >> s >> f >> w;
    	graph[s].push_back({f, w});
    	graph[f].push_back({s, w});
	}
	int a, b;
	cin >> a >> b;
	vector<long long> dist(n+1, INF);
	dist[a] = 0;
	priority_queue<pair<long long, int>> pq;
	pq.push({0, a});
	while(!pq.empty()){
		long long cur_d = -pq.top().first;
		int cur_n = pq.top().second;
		pq.pop();
		if (cur_n == b)
			break;
		if (cur_d > dist[cur_n])
			continue;
		for (auto &p : graph[cur_n]){
			int nei = p.first;
			int w = p.second;
			long long d = cur_d + w;
			if (d < dist[nei]){
				dist[nei] = d;
				pq.push({-d, nei});
			}
		}
	}
	if (dist[b] == INF)
		cout << -1;
	else
		cout << dist[b];
    return 0;
}
