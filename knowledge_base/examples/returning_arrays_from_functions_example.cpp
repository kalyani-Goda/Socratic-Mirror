// This example demonstrates returning an array from a function via pointers

#include<iostream>
using namespace std;

// Function to fill array elements
void fillArray(int* arr, int size) {
    for(int i = 0; i < size; i++) {
        arr[i] = i * 2; // Fill array with dummy data (multiples of two)
    }
}

// Main function
int main() {
    int size = 5;
    int* myArray = new int[size]; // Dynamically allocate an array of integers
    fillArray(myArray, size); // Call function to fill the array

    // Output the contents of the array
    for(int i = 0; i < size; i++) {
        cout << myArray[i] << ' ';
    }
    cout << endl;

    delete[] myArray; // Important: Free dynamically allocated memory to prevent memory leaks
    return 0;
}