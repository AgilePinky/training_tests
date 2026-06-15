import random


class Level2:
    @staticmethod
    def func_1():
        n = 6
        n_fact = 1
        for i in range(1, n + 1):
            n_fact = n_fact * i
        print(n_fact)

    @staticmethod
    def func_2():
        n = 1222301
        num_sum = 0
        while n >= 1:
            num_sum = num_sum + n % 10
            n = n // 10
        print(num_sum)

    @staticmethod
    def func_3():
        n = 8
        if n == 0:
            return []
        if n == 1:
            return [0]
        if n == 2:
            return [0, 1]

        my_list = [0, 1]
        for i in range(2, n):
            my_list.append(my_list[i - 2] + my_list[i - 1])
        return my_list

    @staticmethod
    def func_4():
        n = 38
        for i in range(2, n + 1):
            if n % i == 0 and i != n:
                return "Not natural"
        return "Natural"

    @staticmethod
    def func_5():
        # два решения
        orig_line = "Привет"
        first_rev_line = ""
        sec_rev_line = ""
        for i in orig_line[::-1]:
            first_rev_line = first_rev_line + i

        len_line = len(orig_line)
        for i in range(len(orig_line)):
            for j in range(len_line):
                if j == len_line - 1:
                    sec_rev_line += orig_line[j]
                    len_line -= 1

        return (f"Первый способ = {first_rev_line}\n"
                f"Второй способ = {sec_rev_line}")

    @staticmethod
    def func_6():
        n = [90, 8, 2, 78, 5, 3, 6, 8, 3, 2, 0, 79]
        max_num = 0
        for i in n:
            if i > max_num:
                max_num = i
        return max_num

    @staticmethod
    def func_7():
        n = [90, 8, 2, 78, 5, 3, 6, 8, 3, 2, 0, 79]
        sorted_list = []
        for i in n:
            if i % 2 == 0:
                sorted_list.append(i)
        return sorted_list

    @staticmethod
    def func_8():
        n = 5
        for i in range(n):
            for j in range(i + 1):
                print("*", end="")
            print("")

    @staticmethod
    def func_9():
        score = {"Computer": 0, "User": 0}
        rand_num = random.randint(1, 100)
        while score["Computer"] != 2 and score["User"] != 2:
            n = input("input number: ")
            if int(n) == rand_num:
                score["User"] += 1
            else:
                score["Computer"] += 1
        return score

    @staticmethod
    def func_10():
        n = "16242468891"
        my_dict = {}
        for i in n:
            if i not in my_dict:
                my_dict[i] = 1
            else:
                my_dict[i] += 1
        return my_dict

class Level3:
    @staticmethod
    def func_1():
        line = "кот пёс кот"
        word = ""
        my_dict = {}
        for symb in (line + " "):
            if symb != " ":
                word += symb
            else:
                word = word[:]
                print(word)
                if word not in my_dict.keys():
                    my_dict[word] = 1
                else:
                    my_dict[word] += 1
                word = ""
        return my_dict


    @staticmethod
    def func_2():
        list1 = [1, 5, 7, 3, 5, 6]
        list2 = [1, 2, 7, 4, 9, 6]
        list3 = [list1[i] for i in range(len(list1)) if list2[i] == list1[i]]
        return list3

    @staticmethod
    def func_3():
        list1 = [1, 5, 7, 3, 5, 6]
        list2 = [1, 2, 7, 4, 9, 6]
        list_without_unic1 = []

        for i in list1:
            if i in list2:
                list_without_unic1.append(i)

        list_without_unic2 = list(set(list1) & set(list2))


        return (f"Первый способ: {list_without_unic1}\n"
                f"Второй способ: {list_without_unic2}")


    @staticmethod
    def func_4():
        # не понял как это делать
        pass

    @staticmethod
    def func_5():
        my_list = [("Иван", 25), ("Анна", 30), ("Пётр", 20)]

        my_list.sort(reverse=True)
        return my_list


    @staticmethod
    def func_6():
        return





print(Level3.func_5())
