import re

def replacer(match):
    # match.group(1) is the string content
    lines = match.group(1).split('\n')
    # strip leading ws from every line
    stripped_lines = [l.lstrip() for l in lines]
    return 'st.markdown(\"\"\"' + '\n'.join(stripped_lines) + '\"\"\", unsafe_allow_html=True)'

with open('e:/food_why/main.py', 'r', encoding='utf-8') as f:
    text = f.read()

# First replace the ones that were textwrap.dedent
new_text = re.sub(r'st\.markdown\(textwrap\.dedent\(\s*\"\"\"([\s\S]*?)\"\"\"\s*\),\s*unsafe_allow_html=True\)', replacer, text)
# Then replace the others
new_text = re.sub(r'st\.markdown\(\s*\"\"\"([\s\S]*?)\"\"\"\s*,\s*unsafe_allow_html=True\)', replacer, new_text)

with open('e:/food_why/main.py', 'w', encoding='utf-8') as f:
    f.write(new_text)

print('File updated!')
