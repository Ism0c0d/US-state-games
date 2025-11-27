import pandas as pd
import turtle
class StatesGame:
    def __init__(self):
        self.score = 0
        self.data = pd.read_csv("50_states.csv")
        self.states = self.data["state"]
        self.state_bank = []

#Verify Input
    def verify_input(self, answer):
        if answer not in self.state_bank and answer in self.states.tolist():
            self.score += 1
            self.state_bank.append(answer)
            return True
        else: return False

    def write_state(self,writer, state_name):
        x,y = self.coordinates(state_name)
        writer.penup()
        writer.goto(x, y)
        writer.write(state_name
                     )
#find coordinates
    def coordinates(self, state_name):
        state_found = self.data[self.states == state_name.title()]
        x = state_found["x"].item()
        y = state_found["y"].item()
        return x,y


# verify completion
    def completion(self):
        if self.score == 50:
            return False
