from flask import Flask, render_template, request
from color_map import get_instruction
from color_model import get_color_from_question
from motor_client import send_instruction

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    color = "" # Initialize color
    if request.method == "POST":
        question = request.form.get("question")
        color = get_color_from_question(question)
        instruction = get_instruction(color)
        if instruction:
            try:
                response_text = send_instruction(instruction)
                # This is the line to change. Use a generic message.
                message = "Color instruction sent!" 
            except Exception as e:
                message = f"Failed to send instruction: {e}"
        else:
            message = f"No instruction found for color {color}"
    
    # Pass both message and color to the template
    return render_template("index.html", message=message, color=color)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
