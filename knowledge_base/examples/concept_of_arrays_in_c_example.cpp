// This program demonstrates the basic concept of using arrays in C++

#include <iostream>
using namespace std;

int main() {
    // Define an array of integers
    int numbers[5] = {10, 20, 30, 40, 50};

    // Accessing elements from the array using index
    cout << "First element: " << numbers[0] << endl; // Access first element (index 0)
    cout << "Third element: " << numbers[2] << endl; // Access third element (index 2)

    // Modifying an element of the array
    numbers[1] = 25; // Change the value at index 1 to 25

    // Iterating over the array elements using a for loop
    cout << "All elements: ";
    for (int i = 0; i < 5; i++) {
        cout << numbers[i] << " ";  // Print each element followed by space
    }
    cout << endl;

    return 0; // End of the program
}