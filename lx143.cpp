#include <iostream>
using namespace std;


int cost(int X, int Y, int Z){
    cost_total = X * 6 + Y * 8 + Z * 10
    return cost_total;

}


int main(){
    int n,budget;
    cin >> n >> budget;
    for (int X = 1; X <= budget /6; X++){
        for (int Y = 1; Y <= budget /8: Y++){
            for (int Z = 1: Z <= budget / 10; Z++){
                if (cost(X,Y,Z) <= budget && X + Y + Z = n){
                    cout<<X<<""<<Y<<""<<Z<<endl;
                }
            }
        }
    return 0;
    }
    
    







}