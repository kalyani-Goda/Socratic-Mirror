// Including necessary library
#include <iostream>
using namespace std;

// Function to find the presence of a character in a string
bool findChar(const char* str, char c) {
    int i = 0;
    // Loop until end of string marked by '\0'
    while (str[i] != '\0') {
        if (str[i] == c) {
            return true; // Return true if character is found
        }
        i++;
    }
    return false; // Return false if character is not found
}

int main() {
    const char* myString = "Hello World";
    char myChar = 'o';
    // Check if the character is in the string
    bool present = findChar(myString, myChar);
    cout << "The character " << myChar << " is " << (present ? "" : "not ") << "present in the string." << endl;
    return 0;
}