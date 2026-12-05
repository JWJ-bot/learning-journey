def average(n,stu):
    if n<0 or n>10:
        print("n不合法！")
        return
    select=stu[:n]
    avage=sum(s["age"] for s in select)/n
    avgrade=sum(s["grade"] for s in select)/n
    print(f"前{n}个学生年龄平均值：{avage:.2f}")
    print(f"前{n}个学生成绩平均值：{avgrade:.2f}")
stu=[{"name":"张三","age":18,"year":2008,"grade":80},
         {"name":"李四","age":19,"year":2007,"grade":92},
        {"name":"王五","age":18,"year":2008,"grade":76},
        {"name":"赵六","age":19,"year":2007,"grade":85},
        {"name":"孙七","age":18,"year":2008,"grade":94},
        {"name":"周八","age":19,"year":2007,"grade":79},
        {"name":"吴九","age":18,"year":2008,"grade":83},
        {"name":"郑十","age":19,"year":2007,"grade":90},
        {"name":"冯一","age":18,"year":2008,"grade":81},
        {"name":"陈二","age":19,"year":2007,"grade":75}
    ]
n=int(input("请输入n（1~10）："))
average(n,stu)
