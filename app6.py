import google.generativeai as genai

genai.configure(api_key="AIzaSyDisLLY5QIyq4SPkUzI5W0HQGOCBkloCAc")

for m in genai.list_models():
    print(m.name)
    