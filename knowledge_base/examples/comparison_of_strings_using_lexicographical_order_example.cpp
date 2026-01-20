// Include necessary library
#include <iostream>

// Use standard namespace
using namespace std;

// Main function that demonstrates string comparison
int main() {
  // Declare and initialize two strings
  const char *string1 = "Apple";
  const char *string2 = "Banana";

  // Compare strings using the standard strcmp function from cstring library to see which one is lexicographically smaller
  if (strcmp(string1, string2) < 0) {
    cout << string1 << " comes before " << string2 << " in lexicographical order." << endl;
  } else if (strcmp(string1, string2) > 0) {
    cout << string2 << " comes before " << string1 << " in lexicographical order." << endl;
  } else {
    cout << "Both strings are equal." << endl;
  }

  return 0; // Return 0 to indicate successfull run of the program
}