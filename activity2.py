class employee:
    def __init__(self,name,salary,hours):
        self.name=name
        self.salary=salary
        self.hours=hours
    def show(self):
        print("name is:",self.name)
        print("salary is:",self.salary)
        print("hours are:",self.hours)



class manager(employee):
    def __init__(self,name,num_projects,salary,hours):
        self.num_project=num_projects
        employee.__init__(self,name,salary,hours)

obj=manager('sara',5,10000,40)
obj.show()
        