# 学生基本信息
student = {
    "姓名": "   张三   ",
    "高考分数": 686,
    "选科": ["物理", "化学", "生物"],
    "兴趣标签": ["计算机", "机器人", "AI", "计算机", "自动化", "AI", "游戏开发"],
    "目标城市": "杭州",
}
student["姓名"]= student["姓名"].strip()  # 去掉姓名前后的空格  
student["兴趣标签"] = list(set(student["兴趣标签"]))  # 去掉兴趣标签中的重复项


# 大学基础信息
# tuple 表示这些大学的基础信息一般不应该随便修改
# 格式：(大学名称, 所在城市, 最低录取分数线)
universities = (
    ("清华大学", "北京", 700),
    ("浙江大学", "杭州", 680),
    ("上海交通大学", "上海", 690),
    ("哈尔滨工业大学", "哈尔滨", 660),
    ("华中科技大学", "武汉", 655),
    ("电子科技大学", "成都", 645),
)

def analyse_student(student,universities):
    """
    :param student: 学生信息字典
    :param universities: 大学信息元组
    :return: 冲刺大学列表，稳妥大学列表，暂不推荐大学列表
    """
    score=student["高考分数"]
    challenge_list = []
    safe_list = []
    not_recommended_list = []
    for university in universities:
        if score >= university[2]:
            safe_list.append(university[0])
        elif score >= university[2] - 10:
            challenge_list.append(university[0])
        else:
            not_recommended_list.append(university[0])
    return challenge_list, safe_list, not_recommended_list
challenge, safe, not_recommended = analyse_student(student, universities)




# 专业推荐池
major_pool = [
    "计算机科学与技术",
    "人工智能",
    "机器人工程",
    "自动化",
    "软件工程",
    "数据科学与大数据技术",
    "电子信息工程",
]


# 学生原始志愿表
wish_list = [
    ["清华大学", ["计算机科学与技术", "人工智能"]],
    ["浙江大学", ["机器人工程", "自动化"]],
    ["上海交通大学", ["人工智能", "电子信息工程"]],
    ["哈尔滨工业大学", ["机器人工程", "软件工程"]],
    ["电子科技大学", ["软件工程", "电子信息工程"]],
]


# 一份复杂列表，用于完成列表遍历、清空、倒序、嵌套倒序任务
my_list = [
    "写完这段代码高考分数必如意",
    750,
    ["计算机", "机器人", "自动化"],
    "",
    12.9682,
    6 + 9j,
    ["清华大学", "浙江大学"],
    "Apple"]
new_list = []
for j in range(len(my_list)-1, -1, -1):
    if isinstance(my_list[j], list):
        my_list[j].reverse()
    new_list.append(my_list[j])
            
    


task_list = ["整理成绩", "查询大学", "筛选专业", "提交志愿"]
i=0
while i < len(task_list):
    task_list.pop(0)
    i += 1
major_map = {
    "计算机": ["计算机科学与技术", "软件工程"],
    "AI": ["人工智能", "数据科学与大数据技术"],
    "机器人": ["机器人工程", "自动化"],
    "自动化": ["自动化", "电子信息工程"],
    "游戏开发": ["软件工程", "计算机科学与技术"],
}
recommmended_majors = []
for interest in student["兴趣标签"]:
    if interest in major_map:
        recommmended_majors.extend(major_map[interest])
recommmended_majors = list(set(recommmended_majors))  # 去掉重复的专业
def create_report(students, challenges, safes, not_recommendeds, recommmended_majorses):
    """
    :param students: 学生信息字典
    :param challenges: 冲刺大学列表
    :param safes: 稳妥大学列表
    :param not_recommendeds: 暂不推荐大学列表
    :param recommmended_majorses: 推荐专业列表
    :return: 学生志愿分析报告字符串"""
    report = f"学生姓名: {students['姓名']}\n"
    report += f"高考分数: {students['高考分数']}\n"
    report += f"兴趣标签: {students['兴趣标签']}\n"
    report += f"推荐专业{recommmended_majorses}\n"
    
    report += "推荐大学:\n"
    report += f"稳妥大学: {safes}\n"
    report += f"冲刺大学: {challenges}\n"
    report += f"暂不推荐大学: {not_recommendeds}\n\n"
    report += "加油！愿你进入理想大学，奔赴热爱的人生！\n"
    
    return report
from time import sleep

def process_bar(seconds,students, challenges, safes, not_recommendeds, recommmended_majorses,function):
        """
        :seconds: 每格的加载时间
        :function: 加载完成后执行的函数
        """
        for i in range(101):
            print("■"*i+"□"*(100-i),end="\r") #进度条
            sleep(seconds)
        return function(students, challenges, safes, not_recommendeds, recommmended_majorses)
def final_analysis(students, challenges, safes, not_recommendeds, recommmended_majorses):
    return process_bar(0.05,students, challenges, safes, not_recommendeds, recommmended_majorses,create_report)
result  = final_analysis(student, challenge, safe, not_recommended, recommmended_majors)
print(result)
    
    