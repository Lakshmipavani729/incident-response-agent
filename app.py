from flask import Flask, request, render_template_string
from hindsight_client import Hindsight
from dotenv import load_dotenv
import os

# Load .env
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("HINDSIGHT_API_KEY", "").strip()

print("API key loaded:", bool(API_KEY))

app = Flask(__name__)

BANK_ID = "incident-response"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Incident Response Agent</title>
</head>

<body style="font-family: Arial; max-width: 700px; margin: 30px auto;">

    <h1>Incident Response Agent (with Memory)</h1>

    <form method="POST">

        <input
            name="service"
            placeholder="Service name (e.g. checkout-api)"
            required
            style="width: 100%; padding: 8px;"
        >

        <br><br>

        <textarea
            name="problem"
            placeholder="Describe the incident or paste the error"
            required
            style="width: 100%; height: 100px; padding: 8px;"
        ></textarea>

        <br><br>

        <button type="submit" style="padding: 8px 20px;">
            Send
        </button>

    </form>

    {% if error %}
        <h3 style="color: red;">Error</h3>
        <p>{{ error }}</p>
    {% endif %}

    {% if memory %}
        <h3>Memory (past similar incidents)</h3>
        <pre style="white-space: pre-wrap;">{{ memory }}</pre>
    {% endif %}

    {% if response %}
        <h3>Agent Response</h3>
        <p>{{ response }}</p>
    {% endif %}

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
async def home():

    response = ""
    memory = ""
    error = ""

    client = None

    if request.method == "POST":

        service = request.form["service"]
        problem = request.form["problem"]

        try:

            client = Hindsight(
                base_url="https://api.hindsight.ai",
                api_key=API_KEY
            )

            result = await client.arecall(
                bank_id=BANK_ID,
                query=f"Past incidents related to {service}: {problem}"
            )

            items = result.results if result and result.results else []

            if items:

                memory = "\n\n".join(
                    "- " + str(getattr(item, "text", item))
                    for item in items
                )

                response = (
                    "I found similar past incidents in memory. "
                    "Try the fix that worked before."
                )

            else:

                response = (
                    "No similar past incident found yet. "
                    "I saved this incident, so next time I will remember it."
                )

            await client.aretain(
                bank_id=BANK_ID,
                content=f"Incident in service {service}: {problem}"
            )

        except Exception as e:

            error = f"{type(e).__name__}: {e}"

        finally:

            if client is not None:
                try:
                    await client.aclose()
                except Exception as close_error:
                    print("Warning:", close_error)

    return render_template_string(
        HTML,
        response=response,
        memory=memory,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)