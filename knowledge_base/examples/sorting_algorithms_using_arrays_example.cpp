/**
 * Example of Selection Sort using Arrays in C++.
 * This code demonstrates how to sort an array of integers
 * using the Selection Sort algorithm.
 */
#include <iostream>
using namespace std;

// Function to perform Selection Sort on array a
void selectionSort(int a[], int n) {
    for (int i = n-1; i > 0; i--) {
        // Find the maximum element in the unsorted portion of the array
        int maxIndex = 0;
        for (int j = 1; j <= i; j++) {
            if (a[j] > a[maxIndex]) {
                maxIndex = j;
            }
        }
        // Swap the maximum element with the last element of the unsorted part
        int temp = a[i];
        a[i] = a[maxIndex];
        a[maxIndex] = temp;
    }
}

// Main function to run the sort
int main() {
    int arr[] = {35, 12, 29, 70, 18, 29};
    int n = sizeof(arr) / sizeof(arr[0]);
    // Call the sort function
    selectionSort(arr, n);
    // Output the sorted array
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
    return 0;
}
