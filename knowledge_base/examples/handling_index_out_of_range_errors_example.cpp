// Example program to demonstrate handling index out of range errors in C++
#include <iostream>
using namespace std;

int main() {
    int arr[5] = {1, 2, 3, 4, 5}; // A sample array with 5 elements
    int index;
    cout << "Enter an index to access: ";
    cin >> index; // Get user input for array index

    // Check if the index is within the bounds of the array
    if (index < 0 || index >= 5) {
        cout << "Error: Index out of range." << endl;
    } else {
        // If index is in range, access and print the array element
        cout << "The element at index " << index << " is " << arr[index] << endl;
    }
    return 0;
}