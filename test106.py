class flashcard:
    def __init__(self,word,defintion):
        self.word=word
        self.defintion=defintion
    def __str__(self):
        return self.word+"-"+self.defintion
cards=[]
word=input("enter word")   
defintion=input("enter definiton")
card1=flashcard(word,defintion)
cards.append(card1)
i=0
while i <len(cards):
    print(cards[i])
    i=i+1