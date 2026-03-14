#include <stdio.h>

int lengthOfLongestSubstringImpl1(char* s) {
    int longest = 0;

    char* start = s;
    if (*start == '\0') {
        return 0;
    }

    char* end = start + 1;
    if (*end == '\0') {
        return 1;
    }

    while (*end != '\0') {
        char* back = end - 1;
        while (start - 1 != back) {
            if (*back == *end) {
                break;
            }
            back--;
        }
        if (start - 1 == back) {
            if (end - back > longest) {
                longest = end - back;
            }
        } else {
            if (back == end - 1) {
                if (longest == 0) {
                    longest = 1;
                }
            }
            start = back + 1;
        }
        end++;
    }
    return longest;
}


int lengthOfLongestSubstringImpl2(char* s) {
}

int lengthOfLongestSubstring(char* s) {
    return lengthOfLongestSubstringImpl2(s);
}

int main() {
    printf("%d", lengthOfLongestSubstring("abcabcbb"));
    return 0;
}
