// Example of defining and using an array in C++
#include <iostream>
using namespace std;

int main() {
    // Declare an array of integers
    int numbers[5];

    // Initialize elements
    numbers[0] = 5;
    numbers[1] = 10;
    numbers[2] = 15;
    numbers[3] = 20;
    numbers[4] = 25;

    // Access and print elements in the array
    cout << "The elements in the array are:" << endl;
    for(int i = 0; i < 5; i++) {
        cout << numbers[i] << ' ';
    }
    cout << endl;

    return 0;
}