// Example of passing arrays to functions in C++
#include <iostream>
using namespace std;

// Function to compute the average of an array elements
int average(int arr[], int n) {
    int sum = 0;
    for(int i = 0; i < n; i++) {
        sum += arr[i]; // access each element
    }
    return sum / n; // return the average
}

int main() {
    int myArray[5] = {5, 3, 2, 8, 7}; // Define an array
    int avg = average(myArray, 5); // Passing array and size to function
    cout << "The average is: " << avg << endl; // Output the result
    return 0;
}