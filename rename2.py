import os

def replace_in_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    # Replace remaining jarvis with temuur
    new_content = new_content.replace('jarvis', 'temuur')
    new_content = new_content.replace('Jarvis', 'Temuur')
    new_content = new_content.replace('JARVIS', 'TEMUUR')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('./actions'):
    if '__pycache__' in root:
        continue
    for file in files:
        if file.endswith('.py'):
            replace_in_file(os.path.join(root, file))
