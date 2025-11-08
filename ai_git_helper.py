
# Filename: ai_git_helper.py
# Description: A helper module to integrate Manus AI (anget) for code generation.
#
# Prerequisites:
# 1. pip install openai
# 2. Ensure OPENAI_API_KEY environment variable is set.
#    (In Manus sandbox, this is pre-configured to point to the internal API endpoint)

import os
from openai import OpenAI

def generate_code_from_prompt(prompt: str) -> str:
    """
    Calls the Manus AI model to generate code based on a prompt.
    
    Args:
        prompt: The instruction for the AI (e.g., "Write a Python function to calculate factorial").
        
    Returns:
        The generated code as a string.
    """
    try:
        # The client automatically uses the pre-configured API key and base URL
        client = OpenAI()

        # Use a capable model for code generation
        model_name = "gpt-4.1-mini" 

        print(f"AI Helper: Calling model: {model_name} with prompt: '{prompt[:50]}...'")
        
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are an expert programmer. Respond only with the code requested, without any explanations or markdown formatting."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1024,
            temperature=0.1
        )
        
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"# An error occurred during AI API call: {e}"

if __name__ == "__main__":
    # Example usage:
    test_prompt = "Write a Python function 'def hello_world():' that prints 'Hello, World!'."
    generated_code = generate_code_from_prompt(test_prompt)
    
    print("\n--- Generated Code ---")
    print(generated_code)
    print("----------------------")
    
    # You can now integrate this function into your Git workflow to modify files.
