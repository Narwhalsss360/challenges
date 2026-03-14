#include <stdio.h>

int nextInOrder(int* nums1, int nums1Size, int* i1, int* nums2, int nums2Size, int* i2) {
    if (*i1 == nums1Size && *i2 == nums2Size) {
        *i1 = -1;
        *i2 = -1;
        return 0;
    }

    if (*i1 == nums1Size) {
        return nums2[(*i2)++];
    }

    if (*i2 == nums2Size) {
        return nums1[(*i1)++];
    }

    if (nums1[*i1] <= nums2[*i2]) {
        return nums1[(*i1)++];
    } else {
        return nums2[(*i2)++];
    }
}

double findMedianSortedArrays(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int n = nums1Size + nums2Size;
    int m = n / 2;

    int i1 = 0, i2 = 0;
    if (m == 0) {
        return nextInOrder(nums1, nums1Size, &i1, nums2, nums2Size, &i2);
    }

    int last;
    for (int i = 0; i < m; ++i) {
        last = nextInOrder(nums1, nums1Size, &i1, nums2, nums2Size, &i2);
    }

    if (n % 2 == 0) {
        float sum = last + nextInOrder(nums1, nums1Size, &i1, nums2, nums2Size, &i2);
        return sum / 2.0;
    }

    return nextInOrder(nums1, nums1Size, &i1, nums2, nums2Size, &i2);
}

int main() {
    int a[] = {1, 2, 5, 6}, b[] = {3, 4};
    const int aSize = sizeof(a) / sizeof(a[0]);
    const int bSize = sizeof(b) / sizeof(b[0]);
    int ai = 0;
    int bi = 0;
    while (1) {
        int next = nextInOrder(a, aSize, &ai, b, bSize, &bi);
        if (ai == -1) {
            break;
        }
        printf("[%d, %d]: %d\n", ai, bi, next);
    }
    return 0;
}
