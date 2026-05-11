import os

def replace_in_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    # Specific variables/tools
    new_content = new_content.replace('shutdown_temuur', 'shutdown_temuur')
    new_content = new_content.replace('TemuurLive', 'TemuurLive')
    new_content = new_content.replace('TemuurUI', 'TemuurUI')
    new_content = new_content.replace('temuur_speaking', 'temuur_speaking')
    
    # General words
    new_content = new_content.replace('TEMUUR', 'TEMUUR')
    new_content = new_content.replace('Temuur', 'Temuur')
    # "temuur:" is used in ui.py
    new_content = new_content.replace('temuur:', 'temuur:')
    new_content = new_content.replace('com.temuur.', 'com.temuur.')
    
    # Only replace standalone jarvis in small case if needed, but it might break variables.
    # We already caught 'shutdown_temuur' and 'temuur_speaking' and 'temuur = TemuurLive()'
    new_content = new_content.replace('temuur =', 'temuur =')
    new_content = new_content.replace('temuur.', 'temuur.')
    new_content = new_content.replace('temuur(', 'temuur(')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('.'):
    if 'venv' in root or '.git' in root or '__pycache__' in root:
        continue
    for file in files:
        if file.endswith('.py') or file == 'prompt.txt' or file.endswith('.md'):
            replace_in_file(os.path.join(root, file))

jarvis_dir = os.path.expanduser('~/.jarvis_profiles')
temuur_dir = os.path.expanduser('~/.temuur_profiles')
if os.path.exists(jarvis_dir) and not os.path.exists(temuur_dir):
    os.rename(jarvis_dir, temuur_dir)
    print("Renamed profile directory")
