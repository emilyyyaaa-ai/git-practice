#include <iostream>
using namespace std;

int main(){
    cout <<"请输入你的成绩";
    int score;
    cin >> score;
    if(score <= -50 || score >= 150){
        cout << "-50 <= score <= 150 "
    }
    if(score <= 0 || score > 100){
        cout<<"invalid"
    }
    else{
        switch(score/10){
            case 9:
            cout << "A";
            break;
            case 8:
            cout << "B";
            break;
            case 7;
            cout << "C";
            break;
            case 6:
            cout << "D";
            break;
            default:
            cout << "F"
        
        }
    }
    return 0;






}
