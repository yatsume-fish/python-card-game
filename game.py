import tkinter as tk
import random


##############################################################
# ------------------- DECLARING CLASSES ---------------------#
##############################################################

class Card():
  def __init__(self, rank, suit, icon):
    self.rank = rank
    self.suit = suit
    self.icon = icon
    
  def show(self):
    print(f"{self.rank} of {self.suit} {self.icon}")



class Deck():
  def __init__(self, s_pool, r_pool, i_pool):
    self.cards = []
    self.s_pool = s_pool
    self.r_pool = r_pool
    self.i_pool = i_pool
    self.build()


  def build(self):
    for s in self.s_pool:
      for r in self.r_pool:
        i = self.i_pool[self.s_pool.index(s)]
        self.cards.append(Card(r, s, i))


  def show(self):
    for c in self.cards :
      c.show()


  def draw(self):
    return self.cards.pop()


  def count(self):
    c = 0
    for i in self.cards:
      c += 1
    return c


  def shuffle(self):
    for i in range(self.count()-1, 0, -1):
      r = random.randint(0, i)
      self.cards[i], self.cards[r] = self.cards[r], self.cards[i]







##############################################################
# ----------------------- GAME LOGIC ------------------------#
##############################################################

std_suits_pool = ["Spades", "Hearts", "Clubs", "Diamonds"]
std_icon_pool = ["♠", "♥", "♣", "♦"]
std_ranks_pool = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]




def custom_deck():
  suits_pool = str(input("Please input the available suits in deck: ")).split()
  ranks_pool = str(input("Please input the available ranks in deck: ")).split()

  return suits_pool, ranks_pool



player_hand = []

full_deck = Deck(std_suits_pool, std_ranks_pool, std_icon_pool)
full_deck.shuffle()

for i in range(5):
  player_hand.append(full_deck.draw())







##############################################################
# ------------------- HANDLES RENDERING ---------------------#
##############################################################


bg_clr = "#41B676"
bg_drk_clr = "#358A5B"
txt_clr = 'black'
card_clr = 'white'


def window():  
  window = tk.Tk()
  window.minsize(480, 360)
  window.config(background=bg_clr)

  label_txt = tk.Label(window, text="Number of cards in full deck: ", font=("Arial", 20), bg=bg_clr, fg=txt_clr)
  label_txt.pack()

  label_crd_nmbr = tk.Label(window, text= str(full_deck.count()), font=("Arial", 20), bg=bg_clr, fg=txt_clr)
  label_crd_nmbr.pack()

  global hand_frame
  hand_frame = tk.Frame(window, bg=bg_drk_clr)
  hand_frame.pack(side="bottom", fill="x")
  
  for i in player_hand:
    render_card(i)

  window.mainloop()


def render_card(card: Card):

  card_frame = tk.Frame(hand_frame, bg=card_clr, width=70, height=100)

  card_rank = tk.Label(card_frame, text=card.rank ,font=("Arial", 15), bg=card_clr, fg=txt_clr)
  card_rank.pack(side="left")

  card_suit = tk.Label(card_frame, text=card.icon, font=("Arial", 15), bg=card_clr, fg=txt_clr)
  card_suit.pack(side="right")


  card_frame.pack(padx=10, pady= 20, side=tk.LEFT)
  


window()