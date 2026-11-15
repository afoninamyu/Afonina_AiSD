#include <iostream>
#include <vector>
using namespace std;

struct Node {
	int data;
	Node* left;
	Node* right;
	Node(int d): data(d), left(nullptr), right(nullptr) {}
};

class BinSearchTree{
public:
	Node* root = nullptr;
	
	void insert(int key){
		if (root == nullptr){
			root = new Node(key);
			return;
		}
		Node* curr = root;
		while (true){
			if (key < curr->data){
				if (curr->left == nullptr){
					curr->left = new Node(key);
					return;
				}
				curr = curr->left;
			} else if (key > curr->data){
				if (curr->right == nullptr){
					curr->right = new Node(key);
					return;
				}
				curr = curr->right;
			} else
				return;
		}
	}
	
	int next(int key){
		Node* curr = root;
		int ge = -1;
		while (curr != nullptr){
			if (curr->data >= key){
				ge = curr->data;
				curr = curr->left;
			} else
				curr = curr->right;
		}
		return ge;
	}
};

main() {
    int n;
    cin >> n;
    
	BinSearchTree bst;
	bool flag = false;
	int y = 0;
	for (int i = 0; i < n; ++i){
		char cmd;
		int num;
		cin >> cmd >> num;
		
		if (cmd == '+'){
			if (flag)
				num = (num + y) % 1000000000;
			bst.insert(num);
			flag = false;
		} else {
			y = bst.next(num);
			cout << y << endl;
			flag = true;
		}
	}
    return 0;
}
