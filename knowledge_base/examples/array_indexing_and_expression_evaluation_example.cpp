// Example: Array Indexing and Expression Evaluation in C++
#include<iostream>
using namespace std;

int main() {
    int arr[5] = {2, 3, 5, 7, 11};  // Declare an array of size 5 and initialize it

    // Access elements using indices directly
    cout << "The first element: " << arr[0] << endl;

    // Using expressions to access elements
    int index = 2;
    cout << "Element at index " << index << ": " << arr[index] << endl;

    // Expression evaluation for indices
    index = (3 * 2) % 5;  // Compute index as an expression
    cout << "Element at computed index " << index << ": " << arr[index] << endl;

    // Out-of-range access attempt - this can lead to runtime errors!
    // cout << arr[10] << endl; // Uncommenting this line will cause an error

    return 0;
}