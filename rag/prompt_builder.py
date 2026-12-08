
def build_context(documents):

    context_parts = []

    for document in documents:

        context_parts.append(
            f"Topic: {document['section']}\n"
            f"{document['content']}"
        )

    return "\n\n".join(context_parts)


def build_conversation_context(messages):

    previous_updates = []

    for message in messages[:-1]:

        if message["role"] == "user":

            previous_updates.append(
                message["content"]
            )

    if not previous_updates:
        return "No previous user updates."

    return "\n".join(
        f"- {update}"
        for update in previous_updates
    )


def build_rag_prompt(query, documents, messages):

    context = build_context(documents)

    conversation = build_conversation_context(
        messages
    )

    return f"""
Reference material:
{context}

Previous user updates:
{conversation}

Latest user update:
{query}

Treat user updates as the current troubleshooting state.
Do not recommend checks the user has already completed.
Continue with the next unresolved troubleshooting step.
Ignore unrelated reference material.

Provide only the next IT support response.
"""
