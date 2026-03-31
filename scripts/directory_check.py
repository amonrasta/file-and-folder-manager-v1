from pathlib import Path
import sys

def print_structure(startpath):
    root = Path(startpath)
    print(f"\nProject Structure for: {root.absolute()}")
    print("=" * 50)
    
    for path in sorted(root.rglob('*')):
        if '.git' in str(path) or '__pycache__' in str(path):
            continue
            
        depth = len(path.relative_to(root).parts)
        indent = '  ' * depth
        marker = '└── ' if depth > 0 else ''
        print(f"{indent}{marker}{path.name}")
        
        if path.is_file() and path.suffix == '.py':
            # Check if it's a package directory
            if path.name == '__init__.py':
                print(f"{indent}    (package marker)")

print_structure('.')

# Also print sys.path to verify project root is included
print("\nPython Path:")
print("=" * 50)
for p in sys.path:
    print(p)