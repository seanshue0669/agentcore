# agentcore/scaffold.py
"""
Agent scaffold generator for creating new agent templates.
"""

import os
import sys
from pathlib import Path


TEMPLATES = {
    "__init__.py": """# agents/{agent_name}/__init__.py""",
    
    "schema.py": """# agents/{agent_name}/schema.py
from typing import TypedDict, List
from agentcore import BaseSchema 

# ========================================================
# State definition
# ========================================================
class {AgentClass}State(TypedDict):
    info : str

# ========================================================
# Node definition
# ========================================================
def passthrough(state: {AgentClass}State) -> dict:
    \"\"\"Placeholder node\"\"\"
    return state

# ========================================================
# Edge definition
# ========================================================

def conditional(state: {AgentClass}State) -> str:
    return state

# ========================================================
# Schema Definition
# ========================================================
class {AgentClass}Schema(BaseSchema):
    state_type = {AgentClass}State

    state_mapping = {{

    }}

    nodes = [

    ]
    
    conditional_edges = []
    
    direct_edges = [

    ]""",

    "controller.py": """# agents/{agent_name}/controller.py
import json

from agentcore import LLMClient, BaseGraph

from agents.{agent_name}.schema import {AgentClass}Schema
from agents.{agent_name}.tool import {AgentClass}Tool


class {AgentClass}(BaseGraph):
    \"\"\"Agent for {agent_description}.\"\"\"

    def __init__(self, llm_client: LLMClient):
        super().__init__({AgentClass}Schema.state_type)

        # --- import schema definitions ---
        self.nodes = {AgentClass}Schema.nodes
        self.conditional_edges = {AgentClass}Schema.conditional_edges
        self.direct_edges = {AgentClass}Schema.direct_edges

        # --- load dependent graphs ---
        DEPENDENT_GRAPHS = {{}}
        self.subgraphs = {{k: v() for k, v in DEPENDENT_GRAPHS.items()}}
        self.state_mapping = {AgentClass}Schema.state_mapping
        
        # --- load tools ---
        self.tools = {AgentClass}Tool(llm_client)
    
    def passthrough(self, state: dict) -> dict:
        \"\"\"Implement the node here\"\"\"
        return state
    
    def compile(self):
        \"\"\"Compile the {AgentClass} graph using BaseGraph logic.\"\"\"
        return super().compile()""",

    "tool.py": """# agents/{agent_name}/tool.py
import json
import os

from agentcore import LLMClient, BaseTool, auto_wrap_error

class {AgentClass}Tool(BaseTool):
    def __init__(self, client: LLMClient):
        super().__init__()
        self.client = client

    def _readjson(self, path: str) -> dict:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)      
    
    def _invoke_and_parse(self, user_prompt: str, system_prompt: str, cfg: dict) -> dict:
        response = self.client.invoke(user_prompt, system_prompt, cfg)
        raw = (response.get("content") or "").strip()
        if not raw:
            raise Exception("LLM returned empty content")
        return json.loads(raw)

    @auto_wrap_error
    def do_something(self, text: str) -> dict:
        return text"""
}


def to_pascal_case(snake_str: str) -> str:
    """Convert snake_case to PascalCase."""
    return ''.join(word.capitalize() for word in snake_str.split('_'))


def create_agent_scaffold(agent_name: str, base_path: str = "agents"):
    """
    Create a new agent scaffold with template files.
    
    Args:
        agent_name: Snake_case name for the agent (e.g., 'diagnostic_agent')
        base_path: Base directory where agents folder is located
    """
    # Convert to PascalCase for class names
    agent_class = to_pascal_case(agent_name)
    
    # Create agent directory
    agent_dir = Path(base_path) / agent_name
    agent_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Creating agent scaffold: {agent_name}")
    print(f"Agent class name: {agent_class}")
    print(f"Directory: {agent_dir}\n")
    
    # Generate each file from template
    for filename, template in TEMPLATES.items():
        file_path = agent_dir / filename
        
        # Replace placeholders
        content = template.format(
            agent_name=agent_name,
            AgentClass=agent_class,
            agent_description=agent_name.replace('_', ' ')
        )
        
        # Write file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ Created: {file_path}")
    
    print(f"\n✓ Agent scaffold '{agent_name}' created successfully!")


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m agentcore.scaffold <agent_name>")
        print("Example: python -m agentcore.scaffold diagnostic_agent")
        sys.exit(1)
    
    agent_name = sys.argv[1]
    
    # Validate agent name
    if not agent_name.replace('_', '').isalnum():
        print("Error: Agent name must be snake_case (lowercase with underscores)")
        sys.exit(1)
    
    create_agent_scaffold(agent_name)


if __name__ == "__main__":
    main()