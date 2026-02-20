import turtle
import pandas as pd

# Screen setup
screen = turtle.Screen()
screen.title("Indian States Game")
screen.setup(width=700, height=700)

image = "Photo.gif"
screen.addshape(image)
turtle.shape(image)

# Load data
data = pd.read_csv("india_states.csv")
all_states = data.state.to_list()
guessed_states = []

# Single writer turtle
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

while len(guessed_states) < len(all_states):

    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/{len(all_states)} States Correct",
        prompt="What's another state's name? (Type 'Exit' to quit)"
    )

    if answer_state is None:
        break

    answer_state = answer_state.title()

    if answer_state == "Exit":
        break

    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)

        state_data = data[data.state == answer_state]
        x = int(state_data.x.item())
        y = int(state_data.y.item())

        writer.goto(x, y)
        writer.write(answer_state, align="center", font=("Arial", 8, "bold"))

turtle.mainloop()