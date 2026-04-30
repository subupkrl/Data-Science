# import gradio as gr
# print("Gradio version:", gr.__version__)

import gradio as gr

def add_numbers(a, b):
    return a + b

demo = gr.Interface(
    fn=add_numbers,
    inputs=["number", "number"],
    outputs="number")
demo.launch()


import gradio as gr

def simple_app(name, photo, age, language):
    greeting = f"Hello {name}!"
    info = f"You are {age} years old and prefer {language}."
    return greeting, photo, info

demo = gr.Interface(
    fn=simple_app,
    inputs=[
        gr.Textbox(label="Enter your name"),
        gr.Image(label="Upload your photo"),
        gr.Slider(0, 100, label="Your age"),
        gr.Dropdown(["Python", "JavaScript", "C++"], label="Favorite language"), ],
    outputs=[
        gr.Textbox(label="Greeting"),
        gr.Image(label="Your Photo"),
        gr.Textbox(label="Your Info") ],
)
demo.launch()


import gradio as gr

def greet(name):
    return f"Hello, {name}!"

with gr.Blocks() as demo:
    name = gr.Textbox(label="Enter your name")
    button = gr.Button("Greet")
    output = gr.Textbox(label="Greeting")
    button.click(fn=greet, inputs=name, outputs=output)

demo.launch()


import gradio as gr

def age_alert(age):
    return "You are", age,"years old!"

with gr.Blocks() as demo:
    age_input = gr.Slider(0, 100, label="Select your age")
    output = gr.Textbox(label="Age Info")
    age_input.change(fn=age_alert, inputs=age_input, outputs=output)

demo.launch()


import gradio as gr
import requests

def get_joke():
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    if response.status_code == 200:
        joke = response.json()
        return f"{joke['setup']} {joke['punchline']}"
    else:
        return "Oops! Could not fetch a joke right now."

with gr.Blocks() as demo:
    btn = gr.Button("Tell me a joke!")
    output = gr.Textbox(label="Here's your joke")
    btn.click(fn=get_joke, inputs=None, outputs=output)

demo.launch()


