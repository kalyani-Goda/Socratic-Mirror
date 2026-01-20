// Command Line Arguments C++ Example
#include <iostream>
using namespace std;

int main(int argc, char *argv[]) {
    // argc: Number of command line arguments
    // argv: Array of character pointers listing all the arguments

    cout << "Command Line Arguments Received:\n";

    // Loop through each command line argument and print it
    for (int i = 0; i < argc; i++) {
        cout << "Argument " << i << ": " << argv[i] << endl;
    }

    return 0;
}