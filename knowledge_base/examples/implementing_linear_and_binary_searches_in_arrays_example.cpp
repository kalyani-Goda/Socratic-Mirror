// This C++ program demonstrates linear and binary search methods on arrays.
#include <iostream>
using namespace std;

// Function to perform linear search
int linearSearch(int arr[], int n, int x) {
    for (int i = 0; i < n; i++) {
        if (arr[i] == x) return i; // Return the index if element is found
    }
    return -1; // Return -1 if element is not found
}

// Function to perform binary search
int binarySearch(int arr[], int l, int r, int x) {
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (arr[m] == x) return m; // Return the index if element is found
        if (arr[m] < x) l = m + 1; // If element is greater, ignore left half
        else r = m - 1; // If element is smaller, ignore right half
    }
    return -1; // Return -1 if element is not found
}

// Main function to run the searches
int main() {
    int arr[] = {2, 3, 4, 10, 40};
    int n = sizeof(arr)/sizeof(arr[0]);
    int x = 10; // Element to search
    cout << "Linear Search Output: " << linearSearch(arr, n, x) << endl;     // Execute linear search
    cout << "Binary Search Output: " << binarySearch(arr, 0, n - 1, x) << endl; // Execute binary search
    return 0;
}