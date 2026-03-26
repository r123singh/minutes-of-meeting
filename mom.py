from  openai import OpenAI
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *

import sys

client = OpenAI(
    api_key = "sk-proj-"
)


def meeting_minutes(transcription):
    abstract_summary = abstract_summary_extraction(transcription)
    print("meeting_minutes::summary created++")
    return {
        'abstract_summary': abstract_summary
    }


def abstract_summary_extraction(transcription):
    response = client.chat.completions.create(
        model="gpt-4",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "You are a highly skilled AI trained in language comprehension and summarization. I would like you to read the following text and summarize it into a concise abstract paragraph. Aim to retain the most important points, providing a coherent and readable summary that could help a person understand the main points of the discussion without needing to read the entire text. Please avoid unnecessary details or tangential points."
            },
            {
                "role": "user",
                "content": transcription
            }
        ]
    )

    return response.choices[0].message.content

def sentiment_analysis(transcription):
    response = client.chat.completions.create(
        model="gpt-4",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "As an AI with expertise in language and emotion analysis, your task is to analyze the sentiment of the following text. Please consider the overall tone of the discussion, the emotion conveyed by the language used, and the context in which words and phrases are used. Indicate whether the sentiment is generally positive, negative, or neutral, and provide brief explanations for your analysis where possible."
            },
            {
                "role": "user",
                "content": transcription
            }
        ]
    )
    return response.choices[0].message.content

text = """User: Hi, I am facing issues.
Assistant: Sorry sir, we are raising a ticket.
User: Thank you"""

class MainWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setWindowTitle("Minutes of Meeting")
        self.resize(400,300)

        self.button1 = QPushButton('Audio Transcription', self)
        self.button1.move(20,30)
        self.button1.resize(360,30)

        self.button2 = QPushButton('Summary', self)
        self.button2.move(20,70)
        self.button2.resize(360,30)

        self.button3 = QPushButton('Key Point Extraction', self)
        self.button3.move(20,110)
        self.button3.resize(360,30)

        self.button4 = QPushButton('Action Item Extraction', self)
        self.button4.move(20,150)
        self.button4.resize(360,30)

        self.button5 = QPushButton('Sentiment Analysis', self)
        self.button5.move(20,190)
        self.button5.resize(360,30)

        self.button6 = QPushButton('Export Minutes of meeting to Docx', self)
        self.button6.move(20,230)
        self.button6.resize(360,30)

        self.button2.clicked.connect(self.openSummaryWindow)
    
    def openSummaryWindow(self):
       self.window = SummaryWindow()
       self.window.show() # IMPORTANT!!!! 
    


class SummaryWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super(SummaryWindow, self).__init__(*args, **kwargs)
        self.setWindowTitle("Conversation Summary")
        self.resize(400,500)
        self.inputlabel = QLabel("Input the raw text:",self)
        self.inputlabel.move(20,30)

        self.textbox = QTextEdit(self)
        self.textbox.move(20,60)
        self.textbox.setLineWrapMode(QTextEdit.WidgetWidth)
        self.textbox.resize(360,150)
        self.textbox.setFontPointSize(7)
        
        self.button = QPushButton('Click me', self)
        self.button.move(20,220)
        self.button.resize(360,20)

        self.summaryLabel = QLabel("Summary output:", self)
        self.summaryLabel.move(20,240)

        self.summary = QTextEdit(self)
        self.summary.move(20,270)
        self.summary.setLineWrapMode(QTextEdit.WidgetWidth)
        self.summary.resize(360,200)

        self.button.clicked.connect(self.on_click)

    def on_click(self):
        inputText = self.textbox.toPlainText()
        if len(inputText) > 0:
            summary_dict = meeting_minutes(inputText)
            self.summary.setText(str(summary_dict["abstract_summary"]))


app = QApplication(sys.argv)
window = MainWindow()
window.show() # IMPORTANT!!!!
app.exec_()