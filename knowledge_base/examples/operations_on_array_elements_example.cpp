// Example C++ program to demonstrate operations on array elements

#include <iostream>
using namespace std;

int main() {
    int arraySize = 5; // Specify the size of the array
    int numbers[arraySize] = {1, 2, 3, 4, 5}; // Initializing an array of integers

    // Accessing and modifying elements
    numbers[1] = 10; // Set second element to 10

    // Reading an element's value
    cout << "The second element is " << numbers[1] << endl;

    // Using a loop to access array elements
    cout << "All elements in the array: ";
    for(int i = 0; i < arraySize; i++) {
        cout << numbers[i] << " ";
    }
    cout << endl;

    // Example of using elements in calculations
    int sum = 0;
    for(int i = 0; i < arraySize; i++) {
        sum += numbers[i];
    }
    cout << "Sum of all elements: " << sum << endl;

    return 0;
}