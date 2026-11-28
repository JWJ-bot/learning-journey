#include <ctype.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 94
#define MAX_BITS 255
#define MAX_WEIGHT 1000000000LL
#define MAX_SETS 10000
#define LINE_SIZE 512

typedef struct {
    long long w;    /* 叶子权值或子树总权值 */
    int p, l, r;    /* 双亲、左孩子、右孩子下标 */
} HTNode;

typedef HTNode HT[2 * MAXN];

typedef struct {
    char bits[MAX_BITS + 1];
    int seen;       /* 本套编码中是否读到该字符 */
} Code;

/* 逐行读取。超长行也读到行尾，以免影响下一条记录。 */
static int ReadLine(char line[LINE_SIZE])
{
    size_t len = 0;
    int ch, bad = 0;

    while ((ch = getchar()) != EOF && ch != '\n') {
        if (ch == '\0' || len == LINE_SIZE - 1)
            bad = 1;
        else
            line[len++] = (char)ch;
    }

    line[len] = '\0';
    if (bad) return -1;
    return len > 0 || ch == '\n';
}

/* 取出下一个由空白分隔的字段。 */
static char *NextField(char **rest)
{
    char *p = *rest;
    while (isspace((unsigned char)*p)) ++p;
    if (*p == '\0') return NULL;

    char *start = p;
    while (*p && !isspace((unsigned char)*p)) ++p;
    if (*p) *p++ = '\0';
    *rest = p;
    return start;
}

/* 校验正整数的范围，同时拒绝溢出和多余字符。 */
static int ParsePositive(const char *s, long long max, long long *value)
{
    if (!s) return 0;

    char *end;
    errno = 0;
    long long v = strtoll(s, &end, 10);
    if (errno == ERANGE || end == s || *end || v < 1 || v > max)
        return 0;

    *value = v;
    return 1;
}

static int ReadCount(int max, int *count)
{
    char line[LINE_SIZE], *rest = line;
    long long value;

    if (ReadLine(line) != 1 ||
        !ParsePositive(NextField(&rest), max, &value) ||
        NextField(&rest))
        return 0;

    *count = (int)value;
    return 1;
}

/* 支持可打印的非空格 ASCII 字符。 */
static int SymbolIndex(const char *s)
{
    if (!s) return -1;

    int c = (unsigned char)s[0];
    return c >= 33 && c <= 126 && s[1] == '\0' ? c - 33 : -1;
}

/* 读入原始权值，建立从字符到叶子下标的映射。 */
static int InitHuffmanTree(HT t, int n, int index[MAXN])
{
    for (int i = 1; i <= n; ++i) {
        char line[LINE_SIZE], *rest = line;
        if (ReadLine(line) != 1) return 0;

        int key = SymbolIndex(NextField(&rest));
        if (key < 0 || index[key] ||
            !ParsePositive(NextField(&rest), MAX_WEIGHT, &t[i].w) ||
            NextField(&rest))
            return 0;

        index[key] = i;
    }
    return 1;
}

/* 在尚未被合并的根中选出两个最小者，同权时优先选下标小的。 */
static void SelectTwoMin(const HT t, int end, int *a, int *b)
{
    *a = *b = 0;
    for (int i = 1; i <= end; ++i) {
        if (t[i].p) continue;
        if (*a == 0 || t[i].w < t[*a].w) {
            *b = *a;
            *a = i;
        } else if (*b == 0 || t[i].w < t[*b].w) {
            *b = i;
        }
    }
}

/* 合并最小的两棵子树，用数组下标记录父子关系。 */
static void CreateHuffmanTree(HT t, int n)
{
    for (int i = n + 1; i < 2 * n; ++i) {
        int a, b;
        SelectTwoMin(t, i - 1, &a, &b);
        t[i] = (HTNode){t[a].w + t[b].w, 0, a, b};
        t[a].p = t[b].p = i;
    }
}

/* 沿双亲下标计算叶子深度，累加权值乘以深度。 */
static long long ComputeHuffmanWPL(const HT t, int n)
{
    if (n == 1) return t[1].w;  /* 单字符约定使用一位编码 */

    long long wpl = 0;
    for (int i = 1; i <= n; ++i) {
        int depth = 0;
        for (int p = i; t[p].p; p = t[p].p) ++depth;
        wpl += t[i].w * depth;
    }
    return wpl;
}

/* 检查一行候选数据，并将有效编码存入对应叶子的位置。 */
static const char *ReadCode(char *line, const int index[MAXN],
                            Code codes[MAXN + 1])
{
    char *rest = line;
    char *symbol = NextField(&rest);
    if (!symbol) return "缺少字符及其编码";

    int key = SymbolIndex(symbol);
    if (key < 0 || index[key] == 0) return "未知字符";

    Code *entry = &codes[index[key]];
    if (entry->seen) return "字符重复";
    entry->seen = 1;

    char *bits = NextField(&rest);
    if (!bits) return "编码为空";
    if (NextField(&rest)) return "编码行含多余字段";

    size_t len = strlen(bits);
    if (len > MAX_BITS) return "编码过长";
    if (strspn(bits, "01") != len) return "编码含非二进制字符";

    memcpy(entry->bits, bits, len + 1);
    return NULL;
}

/* 按叶子下标匹配原始权值和给定码长。 */
static long long ComputeGivenWPL(const HT t, const Code codes[], int n)
{
    long long wpl = 0;
    for (int i = 1; i <= n; ++i)
        wpl += t[i].w * (long long)strlen(codes[i].bits);
    return wpl;
}

static int CompareBits(const void *a, const void *b)
{
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

/* 按字典序排序编码指针，再检查相邻编码是否存在前缀冲突。 */
static int CheckPrefixCodes(const Code codes[], int n)
{
    const char *order[MAXN];
    for (int i = 0; i < n; ++i)
        order[i] = codes[i + 1].bits;

    qsort(order, (size_t)n, sizeof order[0], CompareBits);

    for (int i = 0; i + 1 < n; ++i)
        if (strncmp(order[i], order[i + 1], strlen(order[i])) == 0)
            return 0;

    return 1;
}

static const char *CheckHuffmanCode(const Code codes[], int n,
                                    long long given, long long best)
{
    if (n == 1 && strlen(codes[1].bits) != 1)
        return "单字符编码须为一位";
    if (!CheckPrefixCodes(codes, n))
        return "存在前缀冲突或重复编码";
    if (given != best)
        return "WPL 未达到最优值";
    return NULL;
}

/* 读完一套的 n 行，检查遗漏字符并输出判定。 */
static int JudgeSet(const HT t, int n, const int index[],
                    int set, long long best)
{
    Code codes[MAXN + 1] = {0};
    const char *reason = NULL;

    for (int i = 0; i < n; ++i) {
        char line[LINE_SIZE];
        int status = ReadLine(line);

        if (status == 0) {
            printf("第 %d 套：no；输入不完整，提前结束。\n", set);
            return 0;
        }

        const char *error = status < 0 ? "输入行超长或含空字节"
                                      : ReadCode(line, index, codes);
        if (!reason && error) reason = error;
    }

    int missing = 0;
    for (int i = 1; i <= n; ++i)
        if (!codes[i].seen) ++missing;

    if (missing && !reason) reason = "有字符遗漏";

    if (reason) {
        printf("第 %d 套：no；%s", set, reason);
        if (missing) printf("；遗漏 %d 个字符", missing);
        printf("；给定 WPL 未计算；最优 WPL = %lld\n", best);
    } else {
        long long given = ComputeGivenWPL(t, codes, n);
        reason = CheckHuffmanCode(codes, n, given, best);
        printf("第 %d 套：%s", set, reason ? "no" : "yes");
        if (reason) printf("；%s", reason);
        printf("；给定 WPL = %lld；最优 WPL = %lld\n", given, best);
    }

    return 1;
}

int main(void)
{
    HT t = {0};  /* 下标 0 表示空链接 */
    int index[MAXN] = {0};
    int n, m;

    if (!ReadCount(MAXN, &n) || !InitHuffmanTree(t, n, index) ||
        !ReadCount(MAX_SETS, &m)) {
        puts("字符数、字符权值表或编码套数输入有误。");
        return EXIT_FAILURE;
    }

    CreateHuffmanTree(t, n);
    long long best = ComputeHuffmanWPL(t, n);

    for (int set = 1; set <= m; ++set)
        if (!JudgeSet(t, n, index, set, best))
            return EXIT_FAILURE;

    return EXIT_SUCCESS;
}