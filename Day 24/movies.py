class Movie :
    def __init__(self , title , genre , duration):
        self.title = title
        self.genre = genre 
        self.duration = duration

    def show_Details(self) :
        print(self.title)
        print(self.genre)
        print(self.duration)

    def check_duration(self) :

        if self.duration>120 :
            print(True)
        else :
            print(False)



obj = Movie("ws" , "sci fi" , 130)

obj.show_Details()

obj.check_duration()
