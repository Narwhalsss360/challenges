#include <stdlib.h>

//Definition for singly-linked list.
struct ListNode {
    int val;
    struct ListNode *next;
};

struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    if (l1 == NULL) {
        return l2;
    }

    if (l2 == NULL) {
        return l1;
    }

    struct ListNode* const l1Start = l1;
    int carry = 0;
    while (1) {
        l1->val += carry + (l2 ? l2->val : 0);
        if (l1->val >= 10) {
            l1->val = l1->val - 10;
            carry = 1;
        } else {
            carry = 0;
        }

        if (l1->next == NULL) {
            if (carry == 0 && (l2 ? l2->next : l2) == NULL) {
                return l1Start;
            }

            l1->next = (struct ListNode*)malloc(sizeof(struct ListNode));
            l1->next->val = 0;
            l1->next->next = NULL;
        }
        l1 = l1->next;
        l2 = l2 ? l2->next : NULL;
    }
}

int main() {
    return 0;
}
