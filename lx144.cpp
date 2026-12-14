#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int digit_sum(int n){
    int s = 0;
    while(n > 0){
        s += n % 10;
        n /= 10;
    }
    return s;
}
int main(){
    int left,right;
    cin >>left >> right;
    vector<int> v;
    for (int i = left;i <= right;++i){
        if (i % 7 == 0 && digit_sum(i) % 3 == 0){
            v.push_back(i);
        }
    }
    cout << v.size() << "";
    long long sum = 0;
    if (!v.empty()){
        cout << *min_element(v.begin()),v.end()) << "" << *max_element(v.begin(),v.end()) << endl;
    }else{
        cout << "NONE" << endl;
    }
    return 0;
}