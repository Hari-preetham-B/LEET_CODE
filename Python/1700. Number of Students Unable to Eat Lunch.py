class Solution(object):
    def countStudents(self, students, sandwiches):
        count=[0,0]
        for student in students:
            count[student] += 1

        for i, sandwich in enumerate(sandwiches):
            if count[sandwich] == 0:
                return len(sandwiches) - i
            count[sandwich] -= 1

        return 0
