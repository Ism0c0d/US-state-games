import turtle as t
from Us_state_game_brain import StatesGame
from tkinter import messagebox
import pandas

def game():
    sg = StatesGame()
    map_turtle = t.Turtle()
    write_turtle = t.Turtle()

    screen = t.Screen()
    screen.setup(width=725, height=491)
    screen.title('Us States Game')
    image = "blank_states_img.gif"
    t.addshape(image)
    map_turtle.shape(image)
    write_turtle.hideturtle()
    game_on = True
    while game_on:
        text = screen.textinput(title=f"{sg.score}/{len(sg.states)}", prompt="What's another State name (click cancel or"
                                                                             " close the window to stop)?")
        if text is None:
            game_on = False
            continue
        is_answer__correct = sg.verify_input(text.title())
        if is_answer__correct:
            messagebox.showinfo("Valid","You are correct!")
            sg.write_state(write_turtle,text.title())

    messagebox.showinfo(f"Thank you for playing, your score is {sg.score}/50")
    screen.exitonclick()


game()


