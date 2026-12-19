#Name: Ozan Sarpkaya
#Assignment: Numerology Inheritance
#Reflection:

#   Share what you liked about the assignment?
# I enjoyed learning about the @property decorator to lessen the amount of code needed to get to the objective at hand.
# I also enjoyed utilizing the feedback you gave, while also having to look more into it to make sure I was using
#it all correctly.
#   Share what you struggled with?
#Having to simplify even my newer code took me a bit because I was over-complicating a lot of it to begin with.
#   In your own words, describe how decoration works & how does it help coders write better code?
#Decoration makes it so the method turns into something that can be read like a variable sort of. This makes it easier
#on coders because it eliminates a lot of redundancy while also being able to utilize the methods they need.
#       Share exactly 2 things you learned in this assignment:
#1: Utilizing the @property decorator and making my code less redundant and more efficient.
#2: Numerology is actually pretty interesting!

#-------------------------------------------------------------------------

#Importing the parent class from the Numerology file
from Numerology import Numerology

#Inheriting the parent class Numerology, thus inheriting the self variables, the getters, and the helper methods
class NumerologyLifePathDetails(Numerology):

#Making a dictionary that links each life path number to its description provided in the instructions
#Using dunders since it's only used here
    __LifePathDescriptionsOS = {
        1: "The Independent: Wants to work/think for themselves",
        2: "The Mediator: Avoids conflict and wants love and harmony",
        3: "The Performer: Likes music, art and to perform or get attention",
        4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
        5: "The Adventurer: Likes to travel and meet others, often a extrovert",
        6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
        7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
        8: "The Executive: Gravitates to money and power",
        9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
    }

    def __init__(self, sNameOS, sDOBOS):
#Utilizing "super" here which calls back on the parent class (Numerology), specifically the __init__ part
#That is where my birth date and nume numbers come from, and all my logic
        super().__init__(sNameOS, sDOBOS)

#My Properties ----------------
#@property is the decorator: it makes each method into something that's read and called on
#@property calls the parent class' (Numerology) getter and returns that value requested

    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()

#I also need a property for this class so that I can output the description for the LifePath number, using my dictionary
    @property
    def LifePathDescription(self):
        return self.__LifePathDescriptionsOS[self.LifePath]
