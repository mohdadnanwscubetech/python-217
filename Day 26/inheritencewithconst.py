
class A :
    def __init__(self):
        print("A constructor")

class C(A) :
    def __init__(self):
        print("c")        


class B(C) :

    def __init__(self):

        super().__init__()
        # C.__init__(self)
        # A.__init__(self)
        print("B constructor")

    


b = B()