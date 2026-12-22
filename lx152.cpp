int steep(const int h[],int n){
    int D = -1;
    int d = -1;

    for(int i = 0;i <n;i++){
        int next = (i + 1) % n;
        int delta = h[next] - h[i];

        if (delta > 0){
            if (delta > D){
                D = delta;
                d = i;
            }
        }
    }
    return d;
}