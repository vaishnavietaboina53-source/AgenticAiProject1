#!/usr/bin/env python
import os
import sys
import warnings
import logging

# 1. Mute the noise but don't block the logic
logging.getLogger("litellm").setLevel(logging.CRITICAL)

# 2. Set the essential Environment Variables
os.environ['OTEL_SDK_DISABLED'] = 'true'
os.environ['CREWAI_DISABLE_TELEMETRY'] = 'true'

from myproject1.crew import Myproject1

def run():
    inputs = {
        'topic': 'Fractions',
        'class_level': '6'
    }
    try:
        # Start the crew logic
        print("--- AI Agent is thinking... Please wait ---")
        result = Myproject1().crew().kickoff(inputs=inputs)
        
        print("\n" + "="*30)
        print("SUCCESS: Lesson Plan Created")
        print("="*30 + "\n")
        print(result)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # 3. Use a 'try-finally' block. 
    # This runs the project, and IF the 'atexit' error happens at the end, 
    # it just lets the program close anyway.
    try:
        run()
    finally:
        # Force a clean exit to stop LiteLLM from panicking
        os._exit(0)
























