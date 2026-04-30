#text summarizer app using OpenAI GPT
import openai

def summarize_text(api_key, text):
    openai.api_key = api_key

    prompt = f"Summarize the following text in simple language:\n\n{text}\n\nSummary:"
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful text summarizer."},
                {"role": "user", "content": prompt},
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"
    

import gradio as gr

iface = gr.Interface(
    fn=summarize_text,
    inputs=[
        gr.Textbox(
            placeholder="Enter your OpenAI API key",
            type="password",
            label="OpenAI API Key",
        ),
        gr.Textbox(
            lines=6,
            placeholder="Paste the text to summarize...",
            label="Text to Summarize",
        )
    ],
    outputs=gr.Textbox(label="Summary", show_copy_button=True),
    title="Text Summarizer",
    description="Enter your OpenAI API key and some text to get a short and simple summary using GPT.",
)
iface.launch(share=True)


#Sentiment Analyzer UI
import gradio as gr
from transformers import pipeline

sentiment_pipeline = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

def analyze_sentiment(text):
    result = sentiment_pipeline(text)[0]
    label = result['label']
    score = result['score']
    return f"Sentiment: {label}\nConfidence: {score:.2f}"

gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(lines=3, placeholder="Type your sentence here..", label="Input Text"),
    outputs=gr.Textbox(label="Sentiment Result"),
    title="Sentiment Analyzer",
    description="Enter a sentence and find out its sentiment based on score."
).launch()