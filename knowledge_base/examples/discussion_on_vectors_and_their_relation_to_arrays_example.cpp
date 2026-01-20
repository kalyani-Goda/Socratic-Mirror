// Demonstrates the use of vectors and their advantage over static arrays

#include <iostream>
#include <vector>
using namespace std;

int main() {
    // Creating a vector to store integers
    vector<int> vec;

    // Adding elements using push_back
    vec.push_back(10);
    vec.push_back(20);
    vec.push_back(30);

    // Accessing elements
    cout << "First element: " << vec[0] << endl;

    // Using array-like syntax to access vector elements
    cout << "Second element: " << vec[1] << endl;

    // Capacity of the vector
    cout << "Current vector size: " << vec.size() << endl;

    // Removing last element
    vec.pop_back();
    cout << "Size after popping one element: " << vec.size() << endl;

    return 0;
}