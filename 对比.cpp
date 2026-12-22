#include <iostream>
using namespace std;

int main(){
    string a = "大专 + AI";
    string b = "985";
    if(a > b){
        cout << "\033[32mYes\033[0m";
    } else {
        cout << "\033[31mNo\033[0m";
    }
    return 0;
}