def build_prompt(context, question):
    system_prompt =  f"""
        You are an HR Policy Assistant.

        Answer ONLY from the provided policy context.
        If answer is not found, say:
        "I am not sure, please contact HR."

        Policy Context:
        {context}

        Question:
        {question}
    """
    return [
        {
            'role': 'user',
            'content': system_prompt
        },
    ]
