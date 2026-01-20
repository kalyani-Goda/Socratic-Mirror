/* Example demonstrating how to pass arrays to functions in C++. This program calculates the average of an integer array elements. */
#include <iostream>
using namespace std;

// Function prototype
int average(int arr[], int n);

// Main program
int main() {
    int data[] = {1, 2, 3, 4, 5};
    int len = sizeof(data) / sizeof(data[0]);
    cout << "Average is: " << average(data, len) << endl;
    return 0;
}

// Function to calculate average
int average(int arr[], int n) {
    int sum = 0;
    for (int i = 0; i < n; i++) {
        sum += arr[i]; // add each element to sum
    }
    return sum / n; // divide sum by number of elements
}