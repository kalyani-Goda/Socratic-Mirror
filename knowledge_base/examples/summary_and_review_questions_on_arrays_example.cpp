// This C++ program demonstrates the creation and basic operations on an integer array
#include <iostream>
using namespace std;

int main() {
    // Declaring an array of integers with a fixed size of 10
    int numbers[10];

    // Initializing elements of the array
    for(int i = 0; i < 10; i++) {
        numbers[i] = i * 2; // Assign each element with double of its index
    }

    // Access and print each element of the array
    cout << "Array elements:" << endl;
    for(int i = 0; i < 10; i++) {
        cout << numbers[i] << ' ';
    }
    cout << endl;

    return 0;
}