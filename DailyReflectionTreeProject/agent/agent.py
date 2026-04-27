import sys
import os

try:
    import yaml
except ImportError:
    print("Please install PyYAML to run this agent: pip install pyyaml")
    sys.exit(1)

class DotDict(dict):
    def __getattr__(self, item):
        val = self.get(item)
        if isinstance(val, dict):
            return DotDict(val)
        return val

class ReflectionAgent:
    def __init__(self, tree_path):
        with open(tree_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        self.nodes = {node['id']: node for node in data['nodes']}
        self.state = {
            'answers': {},
            'signals': {
                'axis1': {'internal': 0, 'external': 0},
                'axis2': {'contribution': 0, 'entitlement': 0},
                'axis3': {'altro': 0, 'self': 0}
            }
        }
    
    def get_dominant(self, axis):
        signals = self.state['signals'][axis]
        if axis == 'axis1':
            return "internal" if signals['internal'] >= signals['external'] else "external"
        elif axis == 'axis2':
            return "contribution" if signals['contribution'] >= signals['entitlement'] else "entitlement"
        elif axis == 'axis3':
            return "altrocentric" if signals['altro'] >= signals['self'] else "self-centric"

    def interpolate(self, text):
        # Very simple interpolation for {NODE.answer} and {axis.dominant}
        for node_id, answer_val in self.state['answers'].items():
            text = text.replace(f"{{{node_id}.answer}}", answer_val)
        
        text = text.replace("{axis1.dominant}", self.get_dominant('axis1'))
        text = text.replace("{axis2.dominant}", self.get_dominant('axis2'))
        text = text.replace("{axis3.dominant}", self.get_dominant('axis3'))
        return text

    def run(self):
        current_node_id = 'START'
        print("\n--- Daily Reflection Tree ---")
        
        while current_node_id:
            if current_node_id not in self.nodes:
                print(f"Error: Node {current_node_id} not found.")
                break
                
            node = self.nodes[current_node_id]
            node_type = node.get('type')
            
            if node_type in ['start', 'reflection', 'bridge', 'summary']:
                if 'text' in node:
                    print("\n" + self.interpolate(node['text']))
                if node_type in ['reflection', 'summary']:
                    input("\n[Press Enter to continue...]")
                current_node_id = node.get('target')
                
            elif node_type == 'question':
                print("\n" + self.interpolate(node['text']))
                options = node.get('options', [])
                for idx, opt in enumerate(options):
                    print(f"  {idx + 1}. {opt['text']}")
                
                choice = -1
                while choice < 1 or choice > len(options):
                    try:
                        choice = int(input("\nSelect an option (1-{}): ".format(len(options))))
                    except ValueError:
                        pass
                
                selected_option = options[choice - 1]
                self.state['answers'][current_node_id] = selected_option['value']
                
                # Apply signal if any
                signal = selected_option.get('signal')
                if signal:
                    axis, trait = signal.split(':')
                    self.state['signals'][axis][trait] += 1
                    
                current_node_id = node.get('target')
                
            elif node_type == 'decision':
                # Evaluate rules
                rules = node.get('rules', [])
                last_answer = list(self.state['answers'].values())[-1] if self.state['answers'] else ""
                
                routed = False
                for rule in rules:
                    condition = rule['condition']
                    
                    # Safe basic eval environment
                    env = {
                        'answer': last_answer,
                        'signals': DotDict(self.state['signals'])
                    }
                    
                    if eval(condition, {"__builtins__": {}}, env):
                        current_node_id = rule['target']
                        routed = True
                        break
                        
                if not routed:
                    print("Error: No decision rules matched.")
                    break
                    
            elif node_type == 'end':
                print("\n" + self.interpolate(node['text']))
                break
                
            else:
                print(f"Unknown node type: {node_type}")
                break

if __name__ == "__main__":
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tree_path = os.path.join(script_dir, "..", "tree", "reflection-tree.yaml")
    
    if not os.path.exists(tree_path):
        print(f"Error: Tree file not found at {tree_path}")
        sys.exit(1)
        
    agent = ReflectionAgent(tree_path)
    agent.run()
