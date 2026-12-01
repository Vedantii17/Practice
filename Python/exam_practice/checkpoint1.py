# class Item:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(self.name)
# class Order:
#     def __init__(self):
#         self.item=[]
#     def addItem(self,i):
#         self.item.append(i)
#     def displayItem(self):
#         for i in self.item:
#             i.show()
# i=Item("Soap")
# i1=Item("Cake")
# i2=Item("Chocolate")
# o=Order()
# o.addItem(i1)
# o.addItem(i2)
# o.displayItem()
# i.show()

# 

class Song:
    def __init__(self,title,singer):
        self.title=title
        self.singer=singer
    def play_info(self):
        print(f"Playing song :{self.title} and the singer is {self.singer} ")

class Playlist():
    def __init__(self):
        self.songs=[]
    def addSong(self,s):
        self.songs.append(s)
    def showSong(self):
        for s in self.songs:
            s.play_info()

title=input("Enter the song :")
singer=input("Enter singer :")

s=Song(title,singer)
s1=Song("Mitwa","Sonu Nigam")
p=Playlist()
p.addSong(s1)
p.showSong()
s.play_info()
