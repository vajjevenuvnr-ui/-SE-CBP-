class SDLCAdvisor:
    """
    SDLC Model Advisor using rule-based reasoning
    Recommends appropriate SDLC models: Agile, Waterfall, Spiral, V-Model
    """
    
    MODELS = {
        'Agile': {
            'description': 'Iterative and incremental development with frequent releases',
            'best_for': 'Evolving requirements, adaptive teams, frequent feedback'
        },
        'Waterfall': {
            'description': 'Sequential phases with comprehensive documentation',
            'best_for': 'Fixed requirements, well-defined scope, regulatory compliance'
        },
        'Spiral': {
            'description': 'Risk-driven with prototyping and multiple iterations',
            'best_for': 'High-risk projects, R&D, innovative solutions'
        },
        'V-Model': {
            'description': 'Testing-focused with verification and validation at each phase',
            'best_for': 'High-quality requirements, critical systems, strict testing'
        }
    }
    
    @staticmethod
    def recommend_model(team_size, risk_level, project_type, delivery_time, 
                       budget, complexity):
        """
        Recommend SDLC model based on project parameters
        
        Args:
            team_size (int): Number of team members
            risk_level (str): Low, Medium, High
            project_type (str): Web, Mobile, Desktop, R&D
            delivery_time (str): Short, Medium, Long
            budget (str): Low, Medium, High
            complexity (str): Simple, Medium, Complex
        
        Returns:
            tuple: (recommended_model, reason, score_details)
        """
        
        scores = {
            'Agile': 0,
            'Waterfall': 0,
            'Spiral': 0,
            'V-Model': 0
        }
        
        reasons = []
        
        # Rule 1: High risk -> Spiral or Agile
        if risk_level == 'High':
            scores['Spiral'] += 3
            scores['Agile'] += 2
            reasons.append("High-risk project suitable for Spiral or Agile models")
        elif risk_level == 'Medium':
            scores['V-Model'] += 2
            scores['Agile'] += 1
        else:  # Low
            scores['Waterfall'] += 2
            scores['Agile'] += 1
        
        # Rule 2: Delivery time
        if delivery_time == 'Short':
            scores['Agile'] += 3
            reasons.append("Short delivery timeline requires Agile")
        elif delivery_time == 'Medium':
            scores['Agile'] += 2
            scores['V-Model'] += 1
        else:  # Long
            scores['Waterfall'] += 2
            scores['Spiral'] += 1
        
        # Rule 3: Team size
        if team_size <= 5:
            scores['Agile'] += 2
            scores['Waterfall'] -= 1
            reasons.append("Small team suitable for Agile methodology")
        elif team_size <= 15:
            scores['V-Model'] += 1
            scores['Agile'] += 1
        else:
            scores['Waterfall'] += 2
            scores['V-Model'] += 1
            reasons.append("Large team requires structured approach like Waterfall")
        
        # Rule 4: Project complexity
        if complexity == 'Complex':
            scores['Spiral'] += 2
            scores['V-Model'] += 1
            reasons.append("Complex project benefits from Spiral's iterative approach")
        elif complexity == 'Medium':
            scores['Agile'] += 1
            scores['V-Model'] += 1
        else:  # Simple
            scores['Waterfall'] += 1
        
        # Rule 5: Project type
        if project_type == 'R&D':
            scores['Spiral'] += 3
            reasons.append("R&D projects require Spiral for innovation")
        elif project_type == 'Web':
            scores['Agile'] += 2
        elif project_type == 'Mobile':
            scores['Agile'] += 2
        elif project_type == 'Desktop':
            scores['V-Model'] += 1
            scores['Waterfall'] += 1
        
        # Rule 6: Budget constraints
        if budget == 'Low':
            scores['Waterfall'] += 1
            reasons.append("Low budget favors Waterfall's predictability")
        elif budget == 'High':
            scores['Spiral'] += 1
            scores['Agile'] += 1
        
        # Find recommended model
        recommended = max(scores, key=scores.get)
        score = scores[recommended]
        
        # Build final reason
        if not reasons:
            reasons.append(f"{recommended} is optimal for your project parameters")
        
        reason = " | ".join(reasons)
        
        return {
            'model': recommended,
            'reason': reason,
            'description': SDLCAdvisor.MODELS[recommended]['description'],
            'scores': scores
        }
