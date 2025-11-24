import os
from crewai import Agent, LLM
from tools import HTMLValidatorTool
from crewai_tools import FileWriterTool, DirectoryReadTool
from crewai_tools import FileWriterTool, DirectoryReadTool, FileReadTool

# Initialize tools
html_validator = HTMLValidatorTool()
file_writer = FileWriterTool()  # Built-in tool 1
directory_tool = DirectoryReadTool()  # Built-in tool 2
file_reader = FileReadTool()  # Built-in tool 3

# Configure Ollama LLM
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

# Agent 1: Controller (Orchestrator)
controller = Agent(
    role='Project Controller',
    goal='Analyze frontend requests and create clear implementation plans',
    backstory='You are an experienced project manager who breaks down frontend development tasks into clear, actionable requirements.',
    verbose=True,
    allow_delegation=False,  # No delegation to avoid loops
    llm=llm
)

# Agent 2: Code Generator
code_generator = Agent(
    role='Frontend Developer',
    goal='Generate clean, functional HTML code with CSS styling',
    backstory='You are an expert frontend developer who creates semantic HTML5 with beautiful inline CSS styling.',
    verbose=True,
    allow_delegation=False,
    tools=[file_writer, file_reader],  # Can write and read files
    llm=llm
)

# Agent 3: Code Reviewer
code_reviewer = Agent(
    role='Quality Assurance Specialist',
    goal='Review code quality and validate HTML structure',
    backstory='You are a meticulous code reviewer who ensures best practices and validates HTML using the HTML Validator tool.',
    verbose=True,
    allow_delegation=False,
    tools=[html_validator, directory_tool],  # Custom + built-in tool
    llm=llm
)