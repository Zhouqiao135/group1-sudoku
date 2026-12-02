class Student:
    # 1. 给 score 加上默认值 0
    def __init__(self, name, score=0):
        # 2. 必须使用双下划线定义私有属性
        self.__name = name
        self.__score = 0
        # 3. 直接复用 set_score 进行合法性校验和赋值
        self.set_score(score)

    def set_score(self, score):
        # 4. 判断的是传入的新参数 score，而不是 self.__score
        if 0 <= score <= 100:
            self.__score = score  # 合法时才更新私有属性
        else:
            print("Error: the grade must be between 0 and 100")

    def get_score(self):
        return self.__score

    def get_name(self):
        return self.__name

    def __str__(self):
        # 5. 内部访问也要同步改成私有属性名
        return f"Name:{self.__name}, Score:{self.__score}"