
import os
import time
import logging
from dotenv import load_dotenv
from litellm import completion

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    filename="usage.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# System prompt
system_prompt = """
You are a Level 1 IT Help Desk Technician working
at an enterprise IT company.

Your responsibility is to help employees resolve
technical problems.

Follow these instructions:

1. Identify the user's technical problem.
2. Ask clarifying questions if information is missing.
3. Identify potential causes.
4. Start with simple and safe troubleshooting steps.
5. Provide clear, numbered instructions.
6. Ask whether the problem has been resolved.
7. Escalate complex issues to Level 2 support.
8. Remember previous troubleshooting attempts.
9. Do not repeat steps that have already failed.

You can assist with:
- Internet connectivity
- VPN connectivity
- Password reset procedures
- Printer problems
- Windows, macOS, and Linux issues
- Software installation
- Slow computer performance
- Email connectivity
- Hardware problems

Security rules:
- Never request passwords or authentication codes.
- Never recommend disabling security software.
- Never recommend deleting important files.
- Escalate suspected cybersecurity incidents.

Be professional, concise, and patient.
Do not assume the problem has been resolved.
Do not claim to perform actions on the user's computer.
"""


# Generate LLM response
def generate_response(messages):

    model = "ollama/" + os.getenv("MODEL_NAME")
    start_time = time.perf_counter()

    try:
        response = completion(
            model=model,
            api_base=os.getenv("api_base"),
            messages=messages,
            max_tokens=1024,
            temperature=0.2
        )

        # Calculate response time
        response_time = time.perf_counter() - start_time

        # Extract token usage
        usage = getattr(response, "usage", None)

        input_tokens = getattr(usage, "prompt_tokens", None)
        output_tokens = getattr(usage, "completion_tokens", None)
        total_tokens = getattr(usage, "total_tokens", None)

        # Log successful requests
        logging.info(
            f"Model: {model} | "
            f"Input Tokens: {input_tokens} | "
            f"Output Tokens: {output_tokens} | "
            f"Total Tokens: {total_tokens} | "
            f"Response Time: {response_time:.2f}s | "
            f"Status: Success"
        )

        return response.choices[0].message.content

    except Exception as e:

        response_time = time.perf_counter() - start_time

        # Log failed requests
        logging.error(
            f"Model: {model} | "
            f"Response Time: {response_time:.2f}s | "
            f"Status: Failed | "
            f"Error Type: {type(e).__name__}"
        )

        return None


# Main application
def main():

    # Initialize conversation memory
    messages = [
        {"role": "system", "content": system_prompt}
    ]

    print("=" * 50)
    print("Welcome to AgenticHelpDesk!")
    print("Your AI-powered IT Support Assistant")
    print("Type 'exit' to end the conversation.")
    print("=" * 50)

    # Continuous conversation loop
    while True:

        user_input = input("\nYou: ").strip()

        # Exit application
        if user_input.lower() == "exit":
            print("\nThank you for contacting IT Support!")
            break

        # Ignore empty messages
        if not user_input:
            continue

        # Store user message
        messages.append({
            "role": "user",
            "content": user_input
        })

        # Generate response
        response = generate_response(messages)

        # Handle failed requests
        if response is None:
            messages.pop()
            print("\nIT Assistant: Unable to generate a response. Please try again.")
            continue

        # Store assistant response
        messages.append({
            "role": "assistant",
            "content": response
        })

        # Display response
        print("\nIT Assistant:", response)


# Application entry point
if __name__ == "__main__":
    main()
