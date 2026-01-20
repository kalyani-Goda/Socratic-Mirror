// Demonstrates how C++ interprets arrays and accesses their elements
#include <iostream>
using namespace std;

int main() {
    int arr[3] = {10, 20, 30};  // Array declaration with initialization
    cout << "The base address of arr: " << arr << endl;  // Displays the address of the first element

    // Access each element using their indexes
    cout << "Element at index 0: " << arr[0] << endl;  // Accessing the first element
    cout << "Element at index 1: " << arr[1] << endl;  // Accessing the second element
    cout << "Element at index 2: " << arr[2] << endl;  // Accessing the third element

    return 0;
}