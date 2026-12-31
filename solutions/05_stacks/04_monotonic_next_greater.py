"""参考解：L05 · 单调递减栈求右侧首个更大元素

不变量：stack 存储尚未找到右侧更大元素的下标，对应数值从栈底到栈顶非递增。
每个下标最多入栈与出栈各 1 次。
时间复杂度：O(n)；空间复杂度：O(n)。
"""


def next_greater_elements(nums: list) -> list:
    ans: list = [-1] * len(nums)
    stack: list[int] = []
    for i, val in enumerate(nums):
        while stack and val > nums[stack[-1]]:
            idx = stack.pop()
            ans[idx] = val
        stack.append(i)
    return ans


if __name__ == "__main__":
    assert next_greater_elements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_elements([5, 4, 3]) == [-1, -1, -1]
    assert next_greater_elements([]) == []
    print("示例断言通过！")
