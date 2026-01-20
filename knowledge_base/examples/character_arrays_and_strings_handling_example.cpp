// Example code demonstrating the handling of character arrays in C++

#include <iostream>
using namespace std;

int main() {
    // Declaring a character array of size 11
    char greeting[11] = "Hello world"; // automatically includes '\0' at the end

    // Printing the greeting using cout which automatically stops at '\0'
    cout << greeting << endl;

    // Example of modifying a character
    greeting[5] = '\0'; // changes the string to "Hello"
    cout << "Modified greeting: " << greeting << endl;

    // Reading into character arrays safely
    char input[256];
    cout << "Enter a string: ";
    cin.getline(input, 256); // reads up to 255 characters and appends '\0'
    cout << "You entered: " << input << endl;

    return 0;
}