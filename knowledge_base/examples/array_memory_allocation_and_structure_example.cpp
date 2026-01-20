// This example demonstrates the memory allocation and structure of an array in C++
#include <iostream>
using namespace std;

int main() {
    // Declare an array of integers
    int numbers[5];

    // Initialize the array
    for(int i = 0; i < 5; i++) {
        numbers[i] = i * 2;  // Assign a value to each element
    }

    // Print the memory address of each element
    cout << "Memory addresses of array elements:" << endl;
    for(int i = 0; i < 5; i++) {
        cout << "numbers[" << i << "] is at address " << &numbers[i] << endl;
    }

    return 0;
}
// This code demonstrates that each element of the integer array occupies a contiguous position in memory.
// It shows how to access and manipulate array elements using their indices and the impacts of the contiguous memory allocation structure.