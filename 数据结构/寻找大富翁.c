#include <stdio.h>

#define MAX_PEOPLE 1000000
#define MAX_RESULTS 10

static long long assets[MAX_PEOPLE + 1];

static void heap_sift(long long heap[], int root, int size)
{
    /* 将 root 结点向下调整，恢复当前子树的大根堆性质。 */
    long long value = heap[root];

    while (root <= size / 2) {
        int child = root * 2;

        if (child < size && heap[child + 1] > heap[child])
            child++;

        if (value >= heap[child])
            break;

        heap[root] = heap[child];
        root = child;
    }

    heap[root] = value;
}

static void build_heap(long long heap[], int size)
{
    /* 从最后一个非叶结点开始，依次调整直至根结点。 */
    for (int root = size / 2; root >= 1; root--)
        heap_sift(heap, root, size);
}

static void find_top_m(long long heap[], int size, int count,
                       long long results[])
{
    /* 每次把堆顶最大值移到堆尾，并把它存入结果数组。
       缩小堆的范围后重新调整，直到取出 count 个值。
     */
    for (int i = 0; i < count; i++) {
        long long maximum = heap[1];
        heap[1] = heap[size];
        heap[size] = maximum;
        results[i] = maximum;
        size--;

        if (size > 0)
            heap_sift(heap, 1, size);
    }
}

int main(void)
{
    /* 读入人数和资产，调用堆操作，再输出前 M 个资产值。 */
    int n, m;
    long long results[MAX_RESULTS];

    printf("请输入总人数 N 和需要查找的人数 M：\n");
    fflush(stdout);
    if (scanf("%d%d", &n, &m) != 2 ||
        n < 1 || n > MAX_PEOPLE || m < 1 || m > MAX_RESULTS)
        return 0;

    printf("请输入 %d 个资产值（单位：百万元）：\n", n);
    fflush(stdout);
    for (int i = 1; i <= n; i++) {
        if (scanf("%lld", &assets[i]) != 1)
            return 0;
    }

    if (m > n)
        m = n;

    build_heap(assets, n);
    find_top_m(assets, n, m, results);

    printf("资产排名前 %d 位（从高到低，单位：百万元）：\n", m);
    for (int i = 0; i < m; i++) {
        if (i > 0)
            putchar(' ');
        printf("%lld", results[i]);
    }
    putchar('\n');

    return 0;
}
