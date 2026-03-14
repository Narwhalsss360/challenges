#include <stdlib.h>

/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    int* const end = nums + numsSize;
    for (int* first = nums; first != end; ++first) {
        for (int* second = first + 1; second != end; ++second) {
            if (*first + *second != target) {
                continue;
            }

            int* returnArray = malloc(sizeof(int) * 2);
            *returnSize = 2;
            returnArray[0] = first - nums;
            returnArray[1] = second - nums;
            return returnArray;
        }
    }
    return NULL;
}

int main() {
    return 0;
}
