from crewai import Crew, Process
from tasks import create_tasks
from agents import controller, code_generator, code_reviewer
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    print("="*50)
    print("   Frontend Development Assistant")
    print("   Powered by Multi-Agent AI System")
    print("="*50)
    print()
    
    user_request = input("What would you like to create? ")
    print(f"\n🚀 Creating: {user_request}")
    print("📋 Initializing agents and tasks...\n")
    
    # Create tasks
    tasks = create_tasks(user_request)
    
    # Create crew with all 3 agents
    crew = Crew(
        agents=[controller, code_generator, code_reviewer],
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
    
    # Execute
    print("⚙️  Starting workflow...\n")
    result = crew.kickoff()
    
    # Save output
    print("\n" + "="*50)
    print("   RESULT")
    print("="*50)
    print(result)
    
    # Extract and save HTML
    result_str = str(result)
    
    # Try to extract just the HTML code
    if '<!DOCTYPE' in result_str:
        html_start = result_str.find('<!DOCTYPE')
        html_end = result_str.rfind('</html>') + 7
        html_code = result_str[html_start:html_end]
    else:
        html_code = result_str
    
    with open('output.html', 'w') as f:
        f.write(html_code)
    
    print("\n✅ Success! Code saved to output.html")
    print("📂 Open output.html in your browser to see the result")

if __name__ == "__main__":
    main()
