// Example of Array Initialization in C++
#include <iostream>
using namespace std;

int main() {
    // Initializing an array with predefined values
    int numbers[5] = {2, 4, 6, 8, 10};

    // Output: Display all elements of the array
    cout << "Array elements are:";
    for(int i = 0; i < 5; i++) {
        cout << " " << numbers[i];
    }
    cout << endl;

    // Initializing an array with default values (all elements zero)
    int defaultArray[5] = {};

    // Output: Display all elements of the array
    cout << "Default array elements are:";
    for(int i = 0; i < 5; i++) {
        cout << " " << defaultArray[i];
    }
    cout << endl;

    return 0;
}