#include <iostream>
#include <vector>
#include <queue>
#include <tuple>

using namespace std;

bool good(int n, int num, const vector<vector<tuple<int, int, int>>>& graph){
	long long mass = 3000 * 1000 + 100 * num;
	
	vector<int> timed(n+1, 1441);
	timed[1] = 0;
	priority_queue<pair<int, int>> pq;
	pq.push({0, 1});
	
	while(!pq.empty()){
		int cur_t = -pq.top().first;
		int cur_p = pq.top().second;
		pq.pop();
		if (cur_p == n)
			return true;
		if (cur_t > timed[cur_p])
			continue;
		for (auto &punkt: graph[cur_p]){
			int p = get<0>(punkt);
			int t = get<1>(punkt);
			long long w = get<2>(punkt);
			int new_t = cur_t + t;
			if (w >= mass && new_t < timed[p]){
				timed[p] = new_t;
				pq.push({-new_t, p});
			}
		}
	}
	return false;
}

int main() {
    int n, d;
    cin >> n >> d;
    
    if (n==1){
    	cout << 10000000;
    	return 0;
	}
    
    vector<vector<tuple<int, int, int>>> graph(n+1);
    int max_w = 0;
    for (int i = 0; i < d; ++i){
    	int s, f, t, w;
    	cin >> s >> f >> t >> w;
    	graph[s].push_back(tuple<int, int, int>(f, t, w));
    	graph[f].push_back(tuple<int, int, int>(s, t, w));
    	if (w > max_w)
    		max_w = w;
	}
	
	int l = 0;
	int r = max(1, (max_w - 3000 * 1000)/100 + 1);
	while (r - l > 1){
		int m = (l + r)/2;
		if (good(n,m,graph))
			l = m;
		else
			r = m;
	}
	cout << l;
	return 0;
}
