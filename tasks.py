from crewai import Task
from agents import controller, code_generator, code_reviewer

def create_tasks(user_request):
    """Create tasks for frontend development workflow"""
    
    # Task 1: Planning (Controller)
    planning_task = Task(
        description=f"""
        Analyze this frontend request: "{user_request}"
        
        Create a clear implementation plan that includes:
        1. Required HTML elements (tags, structure)
        2. CSS styling approach (colors, layout, typography)
        3. Any interactive elements needed
        
        Be specific and concise. This plan will guide the code generator.
        """,
        agent=controller,
        expected_output="Clear implementation plan with HTML elements and CSS requirements"
    )
    
    # Task 2: Code Generation
    coding_task = Task(
        description=f"""
        Based on the implementation plan, generate complete HTML code for: {user_request}
        
        Requirements:
        - Start with <!DOCTYPE html>
        - Use semantic HTML5 tags
        - Include inline CSS in <style> tags
        - Make it visually appealing and modern
        - Ensure all tags are properly closed
        
        Output ONLY the complete HTML code, nothing else.
        """,
        agent=code_generator,
        expected_output="Complete, functional HTML code with inline CSS",
        context=[planning_task]
    )
    
    # Task 3: Validation (Use custom tool once)
    review_task = Task(
        description="""
        Validate the generated HTML code using the HTML Validator tool.
        
        Steps:
        1. Take the HTML code from the previous task
        2. Use the HTML Validator tool ONCE to check it
        3. Report the validation results
        
        If valid, confirm it. If issues found, list them clearly.
        Do NOT use the tool multiple times.
        """,
        agent=code_reviewer,
        expected_output="Validation report with results from HTML Validator tool",
        context=[coding_task]
    )
    
    return [planning_task, coding_task, review_task]