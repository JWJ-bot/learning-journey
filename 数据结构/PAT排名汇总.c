#include <stdio.h>
#include <string.h>

#define MAX_LOCATIONS 100
#define MAX_PER_LOCATION 300
#define MAX_STUDENTS (MAX_LOCATIONS * MAX_PER_LOCATION)

typedef struct {
    char id[14];
    int score;
    int location;
    int local_rank;
    int final_rank;
} Student;

static Student students[MAX_STUDENTS];
static Student buffer[MAX_STUDENTS];

static int comes_before(const Student *a, const Student *b)
{
    /* 分数高者靠前。同分时，13 位考号较小者靠前。 */
    if (a->score != b->score)
        return a->score > b->score;

    return strcmp(a->id, b->id) < 0;
}

static void quick_sort(Student group[], int left, int right)
{
    /* 以中间记录为基准划分考点区间，递归排序左右两段。 */
    if (left >= right)
        return;

    int i = left;
    int j = right;
    Student pivot = group[left + (right - left) / 2];

    while (i <= j) {
        while (i <= j && comes_before(&group[i], &pivot))
            i++;

        while (i <= j && comes_before(&pivot, &group[j]))
            j--;

        if (i <= j) {
            Student temp = group[i];
            group[i] = group[j];
            group[j] = temp;
            i++;
            j--;
        }
    }

    quick_sort(group, left, j);
    quick_sort(group, i, right);
}

static void merge(Student list[], Student temp[], int left, int mid, int end)
{
    /* 合并两个已排序的相邻区间，借助 temp 写回原数组。 */
    int i = left;
    int j = mid;
    int k = left;

    while (i < mid && j < end) {
        if (comes_before(&list[j], &list[i]))
            temp[k++] = list[j++];
        else
            temp[k++] = list[i++];
    }

    while (i < mid)
        temp[k++] = list[i++];

    while (j < end)
        temp[k++] = list[j++];

    for (k = left; k < end; k++)
        list[k] = temp[k];
}

static void merge_sort(Student list[], Student temp[], int left, int end)
{
    /* 递归排序左右两半，再合并为一个有序区间。 */
    if (end - left <= 1)
        return;

    int mid = left + (end - left) / 2;

    merge_sort(list, temp, left, mid);
    merge_sort(list, temp, mid, end);
    merge(list, temp, left, mid, end);
}

static void assign_local_ranks(Student group[], int count)
{
    /* 扫描考点内的有序成绩，同分沿用名次，异分按位置定名次。 */
    int rank = 1;

    for (int i = 0; i < count; i++) {
        if (i > 0 && group[i].score != group[i - 1].score)
            rank = i + 1;

        group[i].local_rank = rank;
    }
}

static void assign_final_ranks(Student list[], int count)
{
    /* 扫描总榜，按成绩计算总排名，保留原有考点排名。 */
    int rank = 1;

    for (int i = 0; i < count; i++) {
        if (i > 0 && list[i].score != list[i - 1].score)
            rank = i + 1;

        list[i].final_rank = rank;
    }
}

int main(void)
{
    /* 逐考点读入、排序并计算考点排名，再生成和输出总榜。 */
    int locations;
    int total = 0;

    printf("请输入考点总数 N：\n");
    fflush(stdout);
    if (scanf("%d", &locations) != 1 ||
        locations < 1 || locations > MAX_LOCATIONS)
        return 0;

    for (int location = 1; location <= locations; location++) {
        int count;
        printf("请输入第 %d 个考点的考生人数：\n", location);
        fflush(stdout);
        if (scanf("%d", &count) != 1 ||
            count < 1 || count > MAX_PER_LOCATION)
            return 0;

        Student *group = students + total;

        printf("请输入该考点的 %d 条考生信息（每行输入考号和分数）：\n", count);
        fflush(stdout);
        for (int i = 0; i < count; i++) {
            if (scanf("%13s%d", group[i].id, &group[i].score) != 2)
                return 0;

            group[i].location = location;
        }

        quick_sort(group, 0, count - 1);
        assign_local_ranks(group, count);
        total += count;
    }

    merge_sort(students, buffer, 0, total);
    assign_final_ranks(students, total);

    printf("考生总人数：%d\n", total);
    printf("PAT 总排名表\n");
    printf("考号           总排名  考点编号  考点排名\n");
    for (int i = 0; i < total; i++) {
        printf("%-13s  %-6d  %-8d  %d\n", students[i].id, students[i].final_rank,
               students[i].location, students[i].local_rank);
    }

    return 0;
}
