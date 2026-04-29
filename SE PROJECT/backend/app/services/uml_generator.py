import json

class UMLGenerator:
    """
    UML Diagram Generator using Mermaid syntax
    Supports: Use-Case, Class, Sequence, Activity diagrams
    """
    
    @staticmethod
    def generate_usecase_diagram(title, actors, use_cases):
        """
        Generate Use-Case diagram in Mermaid format
        
        Args:
            title (str): Diagram title
            actors (list): List of actor names
            use_cases (list): List of use-case dicts with name and actors
        
        Returns:
            str: Mermaid diagram code
        """
        
        lines = [
            "graph LR",
            f"    classDef actor fill:#e1f5ff",
            f"    classDef usecase fill:#fff9c4"
        ]
        
        # Add actors
        for actor in actors:
            actor_id = actor.replace(" ", "_").lower()
            lines.append(f"    {actor_id}[[\"{actor}\"]]")
            lines.append(f"    class {actor_id} actor")
        
        # Add use cases and connections
        for uc in use_cases:
            uc_name = uc['name']
            uc_id = uc_name.replace(" ", "_").lower()
            lines.append(f"    {uc_id}([\"{uc_name}\"])")
            lines.append(f"    class {uc_id} usecase")
            
            # Connect to actors
            for actor in uc.get('actors', []):
                actor_id = actor.replace(" ", "_").lower()
                lines.append(f"    {actor_id} --> {uc_id}")
        
        mermaid_code = "\n".join(lines)
        return mermaid_code
    
    @staticmethod
    def generate_class_diagram(title, classes):
        """
        Generate Class diagram in Mermaid format
        
        Args:
            title (str): Diagram title
            classes (list): List of class dicts with name, attributes, methods
        
        Returns:
            str: Mermaid diagram code
        """
        
        lines = [
            "classDiagram",
            f"    %% {title}"
        ]
        
        # Add classes with attributes and methods
        for cls in classes:
            class_name = cls['name']
            lines.append(f"    class {class_name} {{")
            
            # Add attributes
            for attr in cls.get('attributes', []):
                lines.append(f"        {attr['type']} {attr['name']}")
            
            # Add methods
            for method in cls.get('methods', []):
                params = ", ".join(method.get('parameters', []))
                return_type = method.get('return_type', 'void')
                lines.append(f"        {return_type} {method['name']}({params})")
            
            lines.append("    }")
        
        mermaid_code = "\n".join(lines)
        return mermaid_code
    
    @staticmethod
    def generate_sequence_diagram(title, actors, messages):
        """
        Generate Sequence diagram in Mermaid format
        
        Args:
            title (str): Diagram title
            actors (list): List of actor names
            messages (list): List of message dicts with from, to, message
        
        Returns:
            str: Mermaid diagram code
        """
        
        lines = [
            "sequenceDiagram",
            f"    %% {title}"
        ]
        
        # Add participants
        for actor in actors:
            lines.append(f"    participant {actor}")
        
        # Add messages
        for msg in messages:
            from_actor = msg['from']
            to_actor = msg['to']
            message = msg['message']
            msg_type = msg.get('type', '->')
            
            lines.append(f"    {from_actor} {msg_type} {to_actor}: {message}")
        
        mermaid_code = "\n".join(lines)
        return mermaid_code
    
    @staticmethod
    def generate_activity_diagram(title, activities, transitions):
        """
        Generate Activity diagram in Mermaid format
        
        Args:
            title (str): Diagram title
            activities (list): List of activity names
            transitions (list): List of transition dicts with from, to
        
        Returns:
            str: Mermaid diagram code
        """
        
        lines = [
            "graph TD",
            f"    Start([\"{title}\"])"
        ]
        
        # Add activities
        for i, activity in enumerate(activities):
            activity_id = f"A{i}"
            lines.append(f"    {activity_id}[\"{activity}\"]")
        
        # Add transitions
        lines.append("    Start --> A0")
        for trans in transitions:
            from_idx = trans['from']
            to_idx = trans['to']
            label = trans.get('label', '')
            if label:
                lines.append(f"    A{from_idx} -->|{label}| A{to_idx}")
            else:
                lines.append(f"    A{from_idx} --> A{to_idx}")
        
        # Add end
        lines.append(f"    A{len(activities)-1} --> End([ \"End\" ])")
        
        mermaid_code = "\n".join(lines)
        return mermaid_code
    
    @staticmethod
    def validate_diagram_input(diagram_type, data):
        """Validate diagram input data"""
        
        if diagram_type == 'usecase':
            required = ['title', 'actors', 'use_cases']
        elif diagram_type == 'class':
            required = ['title', 'classes']
        elif diagram_type == 'sequence':
            required = ['title', 'actors', 'messages']
        elif diagram_type == 'activity':
            required = ['title', 'activities', 'transitions']
        else:
            return False, "Invalid diagram type"
        
        for field in required:
            if field not in data or not data[field]:
                return False, f"Missing required field: {field}"
        
        return True, "Valid"
