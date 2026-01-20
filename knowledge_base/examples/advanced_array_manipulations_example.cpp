// Example of Advanced Array Manipulations: Sorting an array using Selection Sort

#include <iostream>
using namespace std;

// Function to find the index of the largest element in the subarray
int posOfMax(int arr[], int size) {
    int maxIndex = 0;
    for (int i = 1; i < size; i++) {
        if (arr[i] > arr[maxIndex]) {
            maxIndex = i;
        }
    }
    return maxIndex;
}

// Function to perform selection sort
void selectionSort(int arr[], int n) {
    for (int i = n - 1; i > 0; i--) {
        int maxIndex = posOfMax(arr, i + 1);
        swap(arr[maxIndex], arr[i]);
    }
}

int main() {
    int array[10] = {64, 25, 12, 22, 11, 90, 42, 67, 38, 99};
    selectionSort(array, 10);
    cout << "Sorted Array: ";
    for (int i = 0; i < 10; i++) {
        cout << array[i] << " ";
    }
    cout << endl;
    return 0;
}