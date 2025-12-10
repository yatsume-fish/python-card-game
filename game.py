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

hand_size = 8


def custom_deck():
  suits_pool = str(input("Please input the available suits in deck: ")).split()
  ranks_pool = str(input("Please input the available ranks in deck: ")).split()

  return suits_pool, ranks_pool



player_hand = []

full_deck = Deck(std_suits_pool, std_ranks_pool, std_icon_pool)
full_deck.shuffle()



##############################################################
# ------------------- HANDLES RENDERING ---------------------#
##############################################################


clr_bg = "#41B676"
clr_bg_drk = "#358A5B"

clr_text = 'black'

clr_suit_black = 'black'
clr_suit_red = 'red'

clr_card = 'white'



def window():  
  window = tk.Tk()
  window.minsize(480, 360)
  window.config(background=clr_bg)

  frame_ui = tk.Frame(window, border=5, relief="sunken", bg=clr_bg_drk)
  frame_ui.pack(expand=True)

  label_cards_left = tk.Label(frame_ui, text="Cards left in deck: ", font=("Arial", 15), bg=clr_bg, fg=clr_text)
  label_cards_left.pack()

  label_cards_left_number = tk.Label(frame_ui, text= str(full_deck.count()), font=("Arial", 15), bg=clr_bg, fg=clr_text)
  label_cards_left_number.pack()

  button_draw_cards = tk.Button(frame_ui, text='draw cards', command=draw_cards(5))
  button_draw_cards.pack()

  global hand_frame
  hand_frame = tk.Frame(frame_ui, bg=clr_bg_drk, border=5, relief='flat')
  hand_frame.pack(pady=5, padx=5, side="bottom", fill="x")

  for i in player_hand:
    render_card(i)

  window.mainloop()


def render_card(card: Card):

  if card.suit == "Hearts" or card.suit == "Diamonds":
    suit_clr = clr_suit_red
  else :
    suit_clr = clr_suit_black

  card_frame = tk.Button(hand_frame, text=(card.rank, card.icon), font=("Arial", 15), bg=clr_card, fg=suit_clr)

  card_frame.pack(padx=10, pady= 20, side=tk.LEFT)
  


def draw_cards(num):
  num = hand_size
  for i in range(num):
    player_hand.append(full_deck.draw())
  print(num, "cards added to hand")



running = True

while running:
  window()