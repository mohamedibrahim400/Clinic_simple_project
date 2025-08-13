class patients:
    def __init__(self,pid,name,age,phone):
        self.pid=pid
        self.name=name
        self.age=age
        self.phone=phone
        self.visits=[]

    def aadd_visit(self,visits):
        self.visits.append(visits)
