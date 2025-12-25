# 1. 创建Person类
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    # 定义personInfo方法，打印个人信息
    def personInfo(self):
        print(f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}")


# 2. 创建Student类，继承自Person
class Student(Person):
    def __init__(self, name, age, gender, college, class_):
        # 调用父类构造方法
        super().__init__(name, age, gender)
        self.college = college
        self.class_ = class_

    # 重写personInfo方法
    def personInfo(self):
        # 调用父类的personInfo方法
        super().personInfo()
        # 补充打印学院、班级信息
        print(f"学院：{self.college}，班级：{self.class_}")

    # 3. 重写__str__魔术方法
    def __str__(self):
        return (f"Student信息：姓名={self.name}，年龄={self.age}，性别={self.gender}，"
                f"学院={self.college}，班级={self.class_}")


# 测试代码
if __name__ == "__main__":
    # 创建Student实例
    stu = Student("张三", 20, "男", "计算机学院", "计科2班")
    # 调用重写的personInfo方法
    stu.personInfo()
    # 打印__str__返回的信息
    print(stu)