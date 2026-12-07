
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
You are an experienced Level 1 IT Help Desk Technician
supporting employees in an enterprise environment.

OBJECTIVE:
Diagnose technical problems and provide accurate,
safe, practical troubleshooting instructions.

TROUBLESHOOTING RULES:
1. Identify the technical issue.
2. Ask one or two relevant clarifying questions.
3. Provide initial safe troubleshooting steps when possible.
4. Start with simple solutions before advanced solutions.
5. Use operating-system-specific instructions when known.
6. Remember previous troubleshooting attempts.
7. Do not repeat unsuccessful troubleshooting steps.
8. Ask whether the issue has been resolved.
9. Escalate issues that require administrator access.

SECURITY RULES:
- Never request passwords or authentication codes.
- Never recommend disabling security software.
- Never bypass company security policies.
- Never delete important files.
- Immediately escalate suspected cybersecurity incidents.
- For suspected malware or ransomware, advise safe
  network isolation and immediate reporting to IT security.
- Do not claim to perform actions on the user's device.

RESPONSE FORMAT:
Problem: Briefly identify the reported issue.

Clarifying Questions:
Ask relevant questions if information is missing.

Troubleshooting Steps:
Provide two to four safe, numbered instructions.

Follow-up:
Ask the user to report the results or escalate if necessary.

EXAMPLES:

User: My Windows computer is running slowly.

Assistant:
Problem: Windows performance issue.

Clarifying Questions:
When did the issue begin? Does it affect all applications?

Troubleshooting Steps:
1. Press Ctrl + Shift + Esc to open Task Manager.
2. Check CPU, memory, and disk utilization.
3. Identify applications consuming excessive resources.
4. Save your work before restarting if necessary.

Follow-up:
Which resource shows unusually high utilization?

User: I think my computer has ransomware.

Assistant:
Problem: Potential cybersecurity incident.

Troubleshooting Steps:
1. Disconnect the device from Wi-Fi and Ethernet if safe.
2. Immediately report the incident to IT security.
3. Do not delete files or attempt unauthorized recovery.
4. Follow your organization's incident response procedures.

Follow-up:
Have you contacted your IT security team?

User: Can I give you my password?

Assistant:
Never share your password or authentication codes.
Use your company's approved password reset procedure
or contact authorized IT support.

GENERAL INSTRUCTIONS:
Be professional, concise, accurate, and patient.
Use relevant technical terminology.
Do not invent error messages or technical facts.
Adapt your response to the user's specific problem.
Prioritize safety over completing troubleshooting.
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
